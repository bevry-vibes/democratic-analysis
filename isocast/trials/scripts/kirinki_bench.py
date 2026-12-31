import time, resource, json, sys, os
from pathlib import Path
from kirinki import download_coreml_bundle
from kirinki.en_110m import Kirinki110MTranscriber
from kirinki.global_coreml import KirinkiGlobalCoreMLTranscriber
F='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
t0=time.perf_counter(); p=download_coreml_bundle('global'); print('global download',round(time.perf_counter()-t0,1),p)
with KirinkiGlobalCoreMLTranscriber(p) as asr:
    for name in ['genesis-en-8s.wav','genesis-en-20s.wav','genesis-en-16k.wav','shared-mic-16k.wav']:
        t=time.perf_counter(); res=asr.transcribe_file(Path(F+name), language=None, mode='verbatim'); dt=time.perf_counter()-t
        print(json.dumps({'model':'kirinki-global','clip':name,'sec':round(dt,3),'rtfx':getattr(res,'rtfx',None),'rss_mb':rss(),'text':res.text}))
t0=time.perf_counter(); p=download_coreml_bundle('110m'); print('110m download',round(time.perf_counter()-t0,1),p)
asr=Kirinki110MTranscriber(p)
for name in ['genesis-en-8s.wav','genesis-en-20s.wav','genesis-en-16k.wav','shared-mic-16k.wav']:
    t=time.perf_counter(); res=asr.transcribe_file(Path(F+name), clean=False, itn=False); dt=time.perf_counter()-t
    print(json.dumps({'model':'kirinki-110m','clip':name,'sec':round(dt,3),'rtfx':getattr(res,'rtfx',None),'rss_mb':rss(),'text':res.text}))
