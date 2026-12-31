import time,resource,json,sys,os
import torch, soundfile as sf
from transformers import AutoProcessor, AutoModelForMultimodalLM
M='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/rumble-2-flash'
F='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
device='mps' if torch.backends.mps.is_available() else 'cpu'
dtype=torch.bfloat16 if device!='cpu' else torch.float32
t=time.perf_counter()
proc=AutoProcessor.from_pretrained(M)
model=AutoModelForMultimodalLM.from_pretrained(M, dtype=dtype).to(device).eval()
print(json.dumps({'load_s':round(time.perf_counter()-t,2),'device':device,'rss_mb':rss()}),flush=True)
for spec in sys.argv[1:]:
 name,lang=spec.split('|')
 audio,sr=sf.read(F+name,dtype='float32')
 inputs=proc.apply_transcription_request(audio=[audio],language=lang,sampling_rate=sr,return_tensors='pt')
 inputs={k:(v.to(device=device,dtype=dtype) if v.is_floating_point() else v.to(device)) for k,v in inputs.items()}
 t=time.perf_counter()
 with torch.inference_mode(): out=model.generate(**inputs,max_new_tokens=512)
 dt=time.perf_counter()-t
 text=proc.decode(out[:,inputs['input_ids'].shape[-1]:],return_format='transcription_only')[0]
 dur=len(audio)/sr
 print(json.dumps({'clip':name,'lang':lang,'dur_s':round(dur,2),'sec':round(dt,2),'rtf':round(dur/dt,2),'rss_mb':rss(),'text':text}),flush=True)
