import time,resource,json,os,sys
from ampixa_talkinghead import Avatar
F='/Users/balupton/Projects/vibes/democratic-analysis/trials/fixtures/'
O='/Users/balupton/Projects/vibes/democratic-analysis/trials/talking-head/out/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
t0=time.perf_counter(); av=Avatar('/Users/balupton/Projects/vibes/democratic-analysis/trials/samples/avatar.jpeg'); print('init_s',round(time.perf_counter()-t0,2),'renderer',getattr(av,'renderer',None))
for name in sys.argv[1:]:
    t=time.perf_counter(); out=O+'talkinghead-'+name.replace('.wav','.mp4')
    av.speak(F+name, out)
    dt=time.perf_counter()-t
    print(json.dumps({'clip':name,'sec':round(dt,2),'rss_mb':rss(),'out':out,'size':os.path.getsize(out)}))
