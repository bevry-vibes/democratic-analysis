import time,resource,json,sys
import torch, soundfile as sf
from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor
M='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/cohere-nano'
F='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
device='mps' if torch.backends.mps.is_available() else 'cpu'
dtype=torch.bfloat16 if device!='cpu' else torch.float32
t=time.perf_counter()
proc=AutoProcessor.from_pretrained(M)
model=AutoModelForSpeechSeq2Seq.from_pretrained(M,dtype=dtype).to(device).eval()
print(json.dumps({'load_s':round(time.perf_counter()-t,2),'device':device,'dtype':str(dtype),'rss_mb':rss()}),flush=True)
for name in sys.argv[1:]:
 audio,sr=sf.read(F+name,dtype='float32')
 ins=proc.apply_transcription_request(audio=audio,language='en')
 ins=ins.to(device=device,dtype=dtype)
 t=time.perf_counter()
 with torch.inference_mode(): out=model.generate(**ins)
 dt=time.perf_counter()-t
 text=proc.decode(out,skip_special_tokens=True) if hasattr(proc,'decode') else proc.batch_decode(out,skip_special_tokens=True)
 print(json.dumps({'clip':name,'dur_s':round(len(audio)/sr,2),'sec':round(dt,2),'rtf':round((len(audio)/sr)/dt,2),'rss_mb':rss(),'text':str(text)[:500]}),flush=True)
