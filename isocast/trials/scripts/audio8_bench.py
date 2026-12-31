import time,resource,json,sys
import torch, soundfile as sf
from transformers import AutoModel, AutoProcessor
M='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/audio8-realistic'
F='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
O='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/out/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
device='mps' if torch.backends.mps.is_available() else 'cpu'
dtype=torch.bfloat16 if device!='cpu' else torch.float32
t=time.perf_counter()
proc=AutoProcessor.from_pretrained(M, trust_remote_code=True)
model=AutoModel.from_pretrained(M, trust_remote_code=True, dtype=dtype).eval().to(device)
print(json.dumps({'load_s':round(time.perf_counter()-t,2),'device':device,'dtype':str(dtype),'rss_mb':rss()}),flush=True)
cases=[('en','Welcome to Audio8 TTS. It is wonderful to hear from you.'),('id','Selamat datang di Audio8 TTS. Senang sekali bisa berbicara dengan Anda.')]
for lang,text in cases:
 t=time.perf_counter(); inputs=proc(text=[text],return_tensors='pt'); inputs={k:v.to(device) for k,v in inputs.items()}
 t=time.perf_counter()
 with torch.inference_mode():
  out=model.generate(**inputs,max_new_tokens=512,temperature=0.8,top_p=0.95,top_k=50,do_sample=True,return_dict_in_generate=True)
  wavs,lens=model.decode_audio(out.codes)
 dt=time.perf_counter()-t
 audio=wavs[0,:int(lens[0])].float().cpu().numpy()
 path=O+f'audio8-{lang}.wav'; sf.write(path,audio,model.config.codec_sample_rate)
 dur=len(audio)/model.config.codec_sample_rate
 print(json.dumps({'lang':lang,'sec':round(dt,2),'audio_s':round(dur,2),'rtf':round(dur/dt,2),'sr':model.config.codec_sample_rate,'rss_mb':rss(),'out':path}),flush=True)
