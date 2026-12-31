import time,resource,json
import torch, cv2, numpy as np
from PIL import Image
from torchvision import transforms
from transformers import AutoModelForImageSegmentation
T='/Users/balupton/Projects/vibes/democratic-analysis/trials'; V='/Users/balupton/Projects/vibes/democratic-analysis/trials/samples/'; O=T+'/background-removal/out/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
def get_frame(video,tsec):
 cap=cv2.VideoCapture(V+video); fps=cap.get(cv2.CAP_PROP_FPS); cap.set(cv2.CAP_PROP_POS_FRAMES,int(tsec*fps)); ok,fr=cap.read(); cap.release()
 return cv2.cvtColor(fr,cv2.COLOR_BGR2RGB)
t=time.perf_counter()
model=AutoModelForImageSegmentation.from_pretrained('briaai/RMBG-1.4',trust_remote_code=True).float().eval()
device='mps' if torch.backends.mps.is_available() else 'cpu'; model=model.to(device)
print(json.dumps({'load_s':round(time.perf_counter()-t,2),'device':device,'rss_mb':rss()}),flush=True)
tf=transforms.Compose([transforms.Resize((1024,1024)),transforms.ToTensor(),transforms.Normalize([0.5,0.5,0.5],[1.0,1.0,1.0])])
for name,sec,vid in [('genesis',26.0,'genesis-reading-720p.m4v'),('speaker',1.0,'speaker-sample-720p.m4v')]:
 rgb=get_frame(vid,sec); img=Image.fromarray(rgb)
 inp=tf(img).unsqueeze(0).to(device)
 with torch.no_grad():
  if device=='mps': torch.mps.synchronize()
  t=time.perf_counter(); o=model(inp);
  if device=='mps': torch.mps.synchronize()
  dt=time.perf_counter()-t
 while isinstance(o,(list,tuple)): o=o[0]
 while o.ndim>2: o=o[0]
 mn,mx=o.min(),o.max(); alpha=((o-mn)/(mx-mn+1e-8)).detach().cpu().numpy()
 mask=torch.nn.functional.interpolate(torch.from_numpy(alpha)[None,None],size=(rgb.shape[0],rgb.shape[1]),mode='bilinear',align_corners=False)[0,0].numpy()
 mask8=(mask*255).clip(0,255).astype('uint8'); cv2.imwrite(O+f'rmbg14-{name}-mask.png',mask8)
 rgba=np.dstack([rgb,mask8]); Image.fromarray(rgba).save(O+f'rmbg14-{name}.png')
 print(json.dumps({'frame':name,'sec':round(dt,2),'rss_mb':rss(),'mean_alpha':round(float(mask.mean()),3),'above_half':round(float((mask>0.5).mean()),3)}),flush=True)
