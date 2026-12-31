import time,resource,json,sys,os
os.chdir('/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/earlybird')
sys.path.insert(0,'.')
import torch
from earlybird import Earlybird
F='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
t=time.perf_counter(); eb=Earlybird.from_pretrained('/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/earlybird'); load=time.perf_counter()-t
print(json.dumps({'load_s':round(load,2),'rss_mb':rss()}),flush=True)
for name in sys.argv[1:]:
 t=time.perf_counter(); out=eb.transcribe(F+name); dt=time.perf_counter()-t
 print(json.dumps({'clip':name,'sec':round(dt,2),'rss_mb':rss(),'text':out if isinstance(out,str) else str(out)[:500]}),flush=True)
