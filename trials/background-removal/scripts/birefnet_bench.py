import time,resource,json,sys,os
import torch, numpy as np, cv2
from PIL import Image
from torchvision import transforms
from transformers import AutoModelForImageSegmentation
T='/Users/balupton/Projects/vibes/democratic-analysis/trials'
F=T+'/fixtures/'; V='/Users/balupton/Projects/vibes/democratic-analysis/trials/samples/'; O=T+'/background-removal/out/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
def get_frame(video, tsec):
 cap=cv2.VideoCapture(V+video); fps=cap.get(cv2.CAP_PROP_FPS); cap.set(cv2.CAP_PROP_POS_FRAMES,int(tsec*fps)); ok,fr=cap.read(); cap.release()
 return cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
frames=[('genesis',get_frame('genesis-reading-720p.m4v',26.0)),('speaker',get_frame('speaker-sample-720p.m4v',1.0))]
device='mps' if torch.backends.mps.is_available() else 'cpu'
for name,path in [('birefnet',T+'/models/birefnet'),('birefnet-lite',T+'/models/birefnet-lite'),('birefnet-matting',T+'/models/birefnet-matting')]:
 t=time.perf_counter(); model=AutoModelForImageSegmentation.from_pretrained(path, trust_remote_code=True).float().to(device).eval(); load=time.perf_counter()-t
 tf=transforms.Compose([transforms.Resize((1024,1024)),transforms.ToTensor(),transforms.Normalize([0.485,0.456,0.406],[0.229,0.224,0.225])])
 for fname,rgb in frames:
  img=Image.fromarray(rgb)
  inp=tf(img).unsqueeze(0).to(device)
  with torch.no_grad():
   t=time.perf_counter(); pred=model(inp)[-1].sigmoid().cpu(); dt=time.perf_counter()-t
  mask=torch.nn.functional.interpolate(pred,size=(rgb.shape[0],rgb.shape[1]),mode='bilinear',align_corners=False)[0,0].numpy()
  mask8=(mask*255).clip(0,255).astype('uint8')
  cv2.imwrite(O+f'{name}-{fname}-mask.png',mask8)
  rgba=np.dstack([rgb,mask8]); Image.fromarray(rgba).save(O+f'{name}-{fname}.png')
  print(json.dumps({'model':name,'frame':fname,'load_s':round(load,2),'sec':round(dt,2),'rss_mb':rss(),'mean_alpha':round(float(mask.mean()),3),'above_half':round(float((mask>0.5).mean()),3)}),flush=True)
