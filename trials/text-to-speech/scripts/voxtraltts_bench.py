import time,resource,json,soundfile as sf
from mlx_audio.tts.utils import load
T='/Users/balupton/Projects/vibes/democratic-analysis/trials'; O=T+'/text-to-speech/out/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
t=time.perf_counter(); model=load(T+'/models/voxtral-tts'); load=time.perf_counter()-t
print(json.dumps({'load_s':round(load,2),'rss_mb':rss()}),flush=True)
text='Hello everyone, welcome to the show. Thank you for joining us today.'
for i in range(2):
 t=time.perf_counter(); chunks=list(model.generate(text=text,voice='casual_male')); dt=time.perf_counter()-t
 audio=chunks[0].audio if len(chunks)==1 else __import__('mlx.core').concatenate([c.audio for c in chunks])
 sr=chunks[0].sample_rate
 import numpy as np
 sf.write(O+f'voxtral-tts-{i}.wav', np.array(audio), sr)
 print(json.dumps({'run':i,'sec':round(dt,2),'chunks':len(chunks),'audio_s':round(len(audio)/sr,2),'rtf':round((len(audio)/sr)/dt,2),'sr':sr,'rss_mb':rss()}),flush=True)
