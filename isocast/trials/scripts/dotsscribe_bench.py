import time,resource,json,sys
from dots_scribe.mini import transcribe
F='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
M='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/dots-scribe-mini'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
for name in sys.argv[1:]:
    t=time.perf_counter()
    res=transcribe(F+name, model=M, device='cpu')
    dt=time.perf_counter()-t
    print(json.dumps({'clip':name,'sec':round(dt,2),'rss_mb':rss(),'result':res.to_json(compact=True)}))
