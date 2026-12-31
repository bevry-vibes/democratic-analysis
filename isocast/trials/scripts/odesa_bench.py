import time,resource,json,sys,os
import torch, soundfile as sf
from transformers import Qwen3ASRForConditionalGeneration, Qwen3ASRProcessor
M='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/odesa-1-mini'
F='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
device='mps' if torch.backends.mps.is_available() else 'cpu'
dtype=torch.bfloat16 if device!='cpu' else torch.float32
t0=time.perf_counter()
proc=Qwen3ASRProcessor.from_pretrained(M)
model=Qwen3ASRForConditionalGeneration.from_pretrained(M, dtype=dtype).to(device).eval()
print(json.dumps({'load_s':round(time.perf_counter()-t0,2),'device':device,'dtype':str(dtype),'rss_mb':rss()}))
for name in sys.argv[1:]:
    audio,sr=sf.read(F+name, dtype='float32')
    inputs=proc.apply_transcription_request(audio=[audio], language='en', sampling_rate=sr, return_tensors='pt')
    inputs={k:(v.to(device=device,dtype=dtype) if v.is_floating_point() else v.to(device)) for k,v in inputs.items()}
    t0=time.perf_counter()
    with torch.inference_mode():
        ids=model.generate(**inputs, max_new_tokens=512, do_sample=False)
    dt=time.perf_counter()-t0
    text=proc.decode(ids, skip_special_tokens=True)[0]
    dur=len(audio)/sr
    print(json.dumps({'clip':name,'dur_s':round(dur,2),'sec':round(dt,2),'rtf':round(dur/dt,2),'rss_mb':rss(),'text':text}))
