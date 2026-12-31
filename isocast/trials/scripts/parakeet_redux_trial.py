import json, os, sys, time, wave
import numpy as np
import onnxruntime as ort

D = '/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/parakeet-redux-w2a8'
MEL = '/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/cohere-onnx-nano-q4/mel_filters.bin'
F = '/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
BLANK = 8192
MAX_TOKENS_PER_STEP = 10

def read_wav(path):
    with wave.open(path, 'rb') as w:
        assert w.getsampwidth() == 2 and w.getnchannels() == 1
        sr = w.getframerate()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    assert sr == 16000, sr
    return data

mel_filters = np.fromfile(MEL, dtype=np.float32).reshape(128, 257)
N_FFT=512; WIN=400; HOP=160; N_MELS=128; PREEMPH=0.97; LOG_GUARD=2.0**-24; EPS=1e-5
WIN_OFF=56
window = np.zeros(N_FFT, dtype=np.float64)
for i in range(WIN):
    window[WIN_OFF+i] = 0.5 - 0.5*np.cos(2*np.pi*i/(WIN-1))

def features(audio):
    N = len(audio)
    pad = N_FFT//2
    padded = np.zeros(N + 2*pad, dtype=np.float32)
    padded[pad] = audio[0]
    padded[pad+1:pad+N] = audio[1:] - PREEMPH * audio[:-1]
    nFrames = (len(padded) - N_FFT)//HOP + 1
    featuresLen = N // HOP
    raw = np.zeros((N_MELS, nFrames), dtype=np.float32)
    for t in range(nFrames):
        off = t*HOP
        frame = (padded[off:off+N_FFT] * window).astype(np.float64)
        spec = np.fft.rfft(frame)
        power = (spec.real*spec.real + spec.imag*spec.imag).astype(np.float32)
        raw[:, t] = np.log(mel_filters @ power + LOG_GUARD)
    raw = raw[:, :featuresLen]
    mean = raw.mean(axis=1, keepdims=True)
    std = raw.std(axis=1, ddof=1, keepdims=True) if featuresLen > 1 else np.zeros((N_MELS,1), dtype=np.float32)
    feats = ((raw - mean) / (std + EPS)).astype(np.float32)
    return feats, featuresLen

def load_vocab():
    tokens = {}
    with open(os.path.join(D, 'vocab.txt')) as fh:
        for line in fh:
            parts = line.split()
            if len(parts) >= 2:
                tokens[int(parts[1])] = parts[0]
    vocab = [tokens.get(i, '') for i in range(max(tokens)+1)]
    return vocab

def decode_text(ids, vocab):
    parts = []
    for i in ids:
        if i == BLANK: continue
        tok = vocab[i].replace('▁', ' ')
        parts.append(tok)
    text = ''.join(parts)
    text = text.replace('  ', ' ')
    import re
    text = re.sub(r'^\s+', '', text)
    text = re.sub(r'\s+(?=[^\w\s])', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

ort.set_default_logger_severity(3)
so = ort.SessionOptions(); so.log_severity_level = 3
enc = ort.InferenceSession(os.path.join(D,'encoder-model.onnx'), sess_options=so, providers=['CPUExecutionProvider'])
dec = ort.InferenceSession(os.path.join(D,'decoder_joint-model.int8.onnx'), sess_options=so, providers=['CPUExecutionProvider'])
vocab = load_vocab()
print('vocab', len(vocab), 'blank idx', [i for i,t in enumerate(vocab) if t == '<blk>'], file=sys.stderr)

def transcribe(audio):
    t0=time.perf_counter()
    feats, T = features(audio)
    tf=time.perf_counter()
    enc_out = enc.run(['outputs','encoded_lengths'], {'audio_signal': feats[None,:,:], 'length': np.array([T], dtype=np.int64)})
    out, lens = enc_out
    # out [1,1024,Tenc]
    Tenc = out.shape[2]
    tenc = time.perf_counter()
    state1 = np.zeros((2,1,640), dtype=np.float32)
    state2 = np.zeros((2,1,640), dtype=np.float32)
    ids=[]
    t=0
    emitted=0
    prev=BLANK
    while t < Tenc:
        frame = out[:, :, t:t+1]
        feed = {
            'encoder_outputs': frame,
            'targets': np.array([[prev]], dtype=np.int32),
            'target_length': np.array([1], dtype=np.int32),
            'input_states_1': state1,
            'input_states_2': state2,
        }
        r = dec.run(['outputs','output_states_1','output_states_2','duration_logits'], feed)
        logits = r[0].reshape(-1)
        tok_logits = logits[:len(vocab)]
        best = int(np.argmax(tok_logits))
        dur = r[3].reshape(-1)
        step = int(np.argmax(dur))
        if best != BLANK:
            state1 = r[1]
            state2 = r[2]
            ids.append(best)
            prev = best
            emitted += 1
        if step > 0:
            t += step
            emitted = 0
        elif best == BLANK or emitted >= MAX_TOKENS_PER_STEP:
            t += 1
            emitted = 0
    td=time.perf_counter()
    text = decode_text(ids, vocab)
    return dict(features_ms=round((tf-t0)*1000,1), encoder_ms=round((tenc-tf)*1000,1), decoder_ms=round((td-tenc)*1000,1), total_ms=round((td-t0)*1000,1), tokens=len(ids), frames=Tenc, text=text)

for name in sys.argv[1:] or ['shared-mic-16k.wav']:
    audio = read_wav(os.path.join(F, name))
    dur = len(audio)/16000
    t=time.time()
    res = transcribe(audio)
    res['clip']=name; res['dur_s']=round(dur,2); res['wall_s']=round(time.time()-t,2)
    print(json.dumps(res), flush=True)
