import time,resource,json,os
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
F='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
t0=time.perf_counter()
import cactus
print('import_s',round(time.perf_counter()-t0,2))
for name in ['genesis-en-8s.wav','genesis-en-20s.wav','genesis-en-16k.wav','shared-mic-16k.wav']:
    t=time.perf_counter()
    r=cactus.transcribe(F+name)
    dt=time.perf_counter()-t
    print(json.dumps({'clip':name,'sec':round(dt,3),'rss_mb':rss(),'text':r.get('text') if isinstance(r,dict) else str(r)[:400]}))
