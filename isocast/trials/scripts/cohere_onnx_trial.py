import json, os, sys, time, wave
import numpy as np
import onnxruntime as ort

D = '/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/cohere-onnx-nano-q4'
F = '/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'

def read_wav(path):
    with wave.open(path, 'rb') as w:
        assert w.getsampwidth() == 2 and w.getnchannels() == 1
        sr = w.getframerate()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    assert sr == 16000, sr
    return data

with open(os.path.join(D, 'tokenizer.json')) as fh:
    tok = json.load(fh)
vocab = tok['vocab']; special = set(tok['special']); ids = tok['ids']

def decode(tokens):
    out = bytearray()
    for t in tokens:
        if t in special: continue
        piece = vocab[t]
        if len(piece) == 6 and piece.startswith('<0x') and piece.endswith('>'):
            out.append(int(piece[3:5], 16))
        else:
            out.extend(piece.replace('▁', ' ').encode('utf-8'))
    text = out.decode('utf-8', errors='replace')
    return text[1:] if text.startswith(' ') else text

mel_filters = np.fromfile(os.path.join(D, 'mel_filters.bin'), dtype=np.float32)
assert mel_filters.size == 128 * 257, mel_filters.size
mel_filters = mel_filters.reshape(128, 257)
N_FFT=512; WIN=400; HOP=160; N_MELS=128; N_BINS=257; PREEMPH=0.97; LOG_GUARD=2.0**-24; EPS=1e-5
WIN_OFF = (N_FFT - WIN)//2
window = np.zeros(N_FFT, dtype=np.float64)
for i in range(WIN):
    window[WIN_OFF+i] = 0.5 - 0.5*np.cos(2*np.pi*i/(WIN-1))

def log_mel(audio):
    T = len(audio)
    frames = T // HOP
    x = np.empty(T, dtype=np.float32)
    x[0] = audio[0]
    x[1:] = audio[1:] - PREEMPH * audio[:-1]
    out = np.empty((frames, N_MELS), dtype=np.float32)
    frame = np.zeros(N_FFT, dtype=np.float64)
    for f in range(frames):
        start = f*HOP - N_FFT//2 + WIN_OFF
        frame[:] = 0.0
        for k in range(WIN):
            idx = start + k
            if 0 <= idx < T:
                frame[WIN_OFF+k] = x[idx] * window[WIN_OFF+k]
        spec = np.fft.rfft(frame)
        power = (spec.real*spec.real + spec.imag*spec.imag).astype(np.float32)
        out[f] = np.log(mel_filters @ power + LOG_GUARD)
    mean = out.mean(axis=0)
    std = out.std(axis=0, ddof=1)
    out = (out - mean) / (std + EPS)
    return out.astype(np.float32), frames

def make_prompt(language='en', mode='verbatim'):
    p = [13764, ids['<|startofcontext|>'], ids['<|startoftranscript|>'], ids['<|pnc|>'], ids['<|verbatim|>']]
    if language: p.append(ids['<|'+language+'|>'])
    return p

def transcribe(audio, language='en'):
    t0=time.perf_counter()
    feats, frames = log_mel(audio)
    tf=time.perf_counter()
    so = ort.SessionOptions()
    so.log_severity_level = 3
    enc = ort.InferenceSession(os.path.join(D,'encoder.onnx'), sess_options=so, providers=['CPUExecutionProvider'])
    te0=time.perf_counter()
    outs = enc.run(['cross_k','cross_v'], {'features': feats[None,:,:]})
    cross_k, cross_v = outs
    te=time.perf_counter()
    dec = ort.InferenceSession(os.path.join(D,'decoder.onnx'), sess_options=so, providers=['CPUExecutionProvider'])
    td0=time.perf_counter()
    prompt=make_prompt(language)
    LAYERS, KVH, _, HD = (4,4,0,128)
    cache = {f'past_{kv}_{i}': np.zeros((1,KVH,0,HD), dtype=np.float32) for i in range(4) for kv in ('k','v')}
    ids_in = prompt
    past = 0
    out=[]
    while len(prompt)+len(out) < 512:
        feed = {'input_ids': np.array([ids_in], dtype=np.int64), 'cross_k': cross_k, 'cross_v': cross_v,
                'seqlens_k': np.array([past+len(ids_in)-1], dtype=np.int32),
                'total_seq_len': np.array(past+len(ids_in), dtype=np.int32)}
        feed.update(cache)
        r = dec.run(None, feed)
        logits = r[0][0]
        best = int(np.argmax(logits))
        names = [o.name for o in dec.get_outputs()]
        for k in cache:
            present = 'present_'+k[5:]
            idx = names.index(present)
            cache[k] = r[idx]
        past += len(ids_in)
        if best == 3: break
        out.append(best)
        ids_in=[best]
    td=time.perf_counter()
    text = decode(out)
    return dict(features_ms=round((tf-t0)*1000,1), encoder_ms=round((te-tf)*1000,1), decoder_ms=round((td-te)*1000,1), total_ms=round((td-t0)*1000,1), tokens=len(out), text=text)

ort.set_default_logger_severity(3)
# warm load sessions once
enc = ort.InferenceSession(os.path.join(D,'encoder.onnx'), providers=['CPUExecutionProvider'])
dec = ort.InferenceSession(os.path.join(D,'decoder.onnx'), providers=['CPUExecutionProvider'])
for name in sys.argv[1:] or ['shared-mic-16k.wav']:
    audio = read_wav(os.path.join(F, name))
    dur = len(audio)/16000
    t=time.time()
    res = transcribe(audio, 'en')
    res['clip']=name; res['dur_s']=round(dur,2); res['wall_s']=round(time.time()-t,2)
    print(json.dumps(res), flush=True)
