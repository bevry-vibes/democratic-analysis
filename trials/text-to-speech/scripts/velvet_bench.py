import time,resource,json,os,soundfile as sf
from velvet_tts import VelvetVoice
T='/Users/balupton/Projects/vibes/democratic-analysis/trials'; O=T+'/text-to-speech/out/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
t=time.perf_counter(); v=VelvetVoice(bundle='small',device='cpu',flow_gain=1.0); load=time.perf_counter()-t
print(json.dumps({'load_s':round(load,2),'rss_mb':rss()}),flush=True)
text='Hello everyone, welcome to the show. Thank you for joining us today.'
for i in range(2):
 path=O+f'velvet-{i}.wav'
 if os.path.exists(path): os.unlink(path)
 t=time.perf_counter(); audio=v.gen(text,voice='anna',output_path=path); dt=time.perf_counter()-t
 info=sf.info(path); dur=info.duration; sr=info.samplerate
 print(json.dumps({'run':i,'sec':round(dt,2),'audio_s':round(dur,2),'rtf':round(dur/dt,2),'sr':sr,'rss_mb':rss()}),flush=True)
