import time,resource,json,torch,cv2
T='/Users/balupton/Projects/vibes/democratic-analysis/trials'; V='/Users/balupton/Projects/vibes/democratic-analysis/trials/samples/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
t=time.perf_counter(); model=torch.hub.load('PeterL1n/RobustVideoMatting','mobilenetv3',trust_repo=True)
device='mps' if torch.backends.mps.is_available() else 'cpu'; model=model.eval().to(device)
print(json.dumps({'load_s':round(time.perf_counter()-t,2),'device':device,'rss_mb':rss()}),flush=True)
cap=cv2.VideoCapture(V+'genesis-reading-720p.m4v'); fps=cap.get(cv2.CAP_PROP_FPS); cap.set(cv2.CAP_PROP_POS_FRAMES,int(26.0*fps))
rec=[]; times=[]
for i in range(6):
 ok,fr=cap.read(); rgb=cv2.cvtColor(fr,cv2.COLOR_BGR2RGB)
 src=torch.from_numpy(rgb).permute(2,0,1).float().unsqueeze(0).div(255).to(device)
 if i==0: _=model(src,*rec,downsample_ratio=0.5)  # warm
 if device=='mps': torch.mps.synchronize()
 t=time.perf_counter()
 with torch.no_grad(): fgr,pha,*rec=model(src,*rec,downsample_ratio=0.5)
 if device=='mps': torch.mps.synchronize()
 dt=time.perf_counter()-t; times.append(dt)
 if i==5:
  p=pha[0,0].cpu().numpy(); cv2.imwrite(T+'/background-removal/out/rvm-genesis-mask.png',(p*255).clip(0,255).astype('uint8'))
  print(json.dumps({'warm_times_s':[round(x,3) for x in times],'fps_median':round(1/sorted(times)[len(times)//2],1),'rss_mb':rss(),'alpha_mean':round(float(p.mean()),3)}),flush=True)
cap.release()
