import time,resource,json,sys
import torch, soundfile as sf
from inworld import voice_isolation
F='/Users/balupton/Projects/vibes/democratic-analysis/trials/fixtures/'
O='/Users/balupton/Projects/vibes/democratic-analysis/trials/speech-enhancement/out/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
t0=time.perf_counter(); iso=voice_isolation.VoiceIsolator(); load=time.perf_counter()-t0
print(json.dumps({'load_s':round(load,2),'rss_mb':rss(),'device':str(getattr(iso,'device','?'))}))
for name in ['genesis-en-8s.wav','genesis-en-20s.wav','genesis-en-16k.wav','shared-mic-16k.wav']:
    wav, rate = voice_isolation.load_audio(F+name)
    t=time.perf_counter(); voice, background = iso.separate(wav, rate); dt=time.perf_counter()-t
    dur=len(wav)/rate
    voice_isolation.save_audio(O+'iso-'+name, voice, rate, subtype='PCM_16')
    print(json.dumps({'clip':name,'dur_s':round(dur,2),'sec':round(dt,3),'rtf':round(dur/dt,1),'rss_mb':rss()}))
# streaming realtime on 8s
live = voice_isolation.VoiceIsolator(mode='streaming', lookahead_frames=2)
wav, rate = voice_isolation.load_audio(F+'genesis-en-8s.wav')
session = live.stream()
chunks=[]; t=time.perf_counter(); n=0
for chunk in wav.split(960):
    chunks.append(session.push(chunk)); n+=1
chunks.append(session.flush())
dt=time.perf_counter()-t
out=torch.cat(chunks)
voice_isolation.save_audio(O+'iso-stream-genesis-en-8s.wav', out, rate, subtype='PCM_16')
print(json.dumps({'stream_clip':'genesis-en-8s.wav','chunks':n,'sec':round(dt,3),'rtf':round(8.0/dt,1),'rss_mb':rss()}))
