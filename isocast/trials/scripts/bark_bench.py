import time,resource,json,sys,os
os.chdir('/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/bark-clean')
sys.path.insert(0,'.')
import soundfile as sf
from bark_loader import load_model, transcribe
F='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
t=time.perf_counter(); model=load_model('model.bark', device='mps'); load=time.perf_counter()-t
print(json.dumps({'load_s':round(load,2),'rss_mb':rss()}),flush=True)
for name in sys.argv[1:]:
 wave,sr=sf.read(F+name,dtype='float32',always_2d=True)
 t=time.perf_counter(); out=transcribe(model,wave.mean(1),sr); dt=time.perf_counter()-t
 print(json.dumps({'clip':name,'sec':round(dt,2),'rss_mb':rss(),'text':out if isinstance(out,str) else str(out)[:500]}),flush=True)
