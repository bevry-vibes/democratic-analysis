import time,resource,json,os
import cv2, numpy as np
from PIL import Image
from withoutbg import WithoutBG
T='/Users/balupton/Projects/vibes/democratic-analysis/trials'
V='/Users/balupton/Projects/vibes/democratic-analysis/trials/samples/'; O=T+'/background-removal/out/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
def get_frame(video,tsec):
 cap=cv2.VideoCapture(V+video); fps=cap.get(cv2.CAP_PROP_FPS); cap.set(cv2.CAP_PROP_POS_FRAMES,int(tsec*fps)); ok,fr=cap.read(); cap.release()
 return Image.fromarray(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB))
t=time.perf_counter(); model=WithoutBG.open_weights(); load=time.perf_counter()-t
print(json.dumps({'load_s':round(load,2),'rss_mb':rss()}),flush=True)
for name,sec,vid in [('genesis',26.0,'genesis-reading-720p.m4v'),('speaker',1.0,'speaker-sample-720p.m4v')]:
 img=get_frame(vid,sec)
 t=time.perf_counter(); out=model.remove_background(img); dt=time.perf_counter()-t
 out.save(O+f'withoutbg-{name}.png')
 arr=np.array(out); alpha=arr[...,3] if arr.shape[-1]==4 else None
 print(json.dumps({'frame':name,'sec':round(dt,2),'rss_mb':rss(),'size':out.size,'mean_alpha':None if alpha is None else round(float(alpha.mean()/255),3)}),flush=True)
