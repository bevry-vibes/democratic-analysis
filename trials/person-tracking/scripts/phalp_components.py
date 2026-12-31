import time,resource,json,sys,os
import cv2, numpy as np, torch
from phalppp import paths
from phalppp.tracker.detectors import YOLOSeg
from phalppp.tracker.face_guard import StrictFaceExtractor
from phalppp.tracker.reid_encoders import CLIPReIDAppearance
from phalppp.phalp.configs.base import FaceConfig
V='/Users/balupton/Projects/vibes/democratic-analysis/trials/samples/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
def frames(path, n=3):
    cap=cv2.VideoCapture(path); fps=cap.get(cv2.CAP_PROP_FPS) or 30.0; total=int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); out=[]
    for i in range(n):
        idx=min(total-1, int((i+0.5)*min(2.0,total/fps)/n*fps))
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx); ok, fr=cap.read()
        if ok: out.append((idx, fr))
    cap.release(); return out
res={}
for vid in ['speaker-sample-720p.m4v','genesis-reading-720p.m4v']:
    t=time.perf_counter(); det=YOLOSeg(weights='yolo11x-seg.pt', imgsz=1024, score_th=0.3, weights_dir=str(paths.YOLO_DIR), device='cpu', contain_nms=0.8); det_load=time.perf_counter()-t
    t=time.perf_counter(); fcfg=FaceConfig(enabled=True, model_name='antelopev2', lazy_init=True, detect_mode='crop', use_masks=True, mask_min_coverage=0.3); face=StrictFaceExtractor(fcfg, device='cpu', head_zone=0.45, recognizer='adaface'); face_load=time.perf_counter()-t
    t=time.perf_counter(); appear=CLIPReIDAppearance('clipreid_msmt17_sie', device='cpu'); app_load=time.perf_counter()-t
    row={'video':vid,'det_load_s':round(det_load,2),'face_init_s':round(face_load,2),'appear_load_s':round(app_load,2),'frames':[]}
    for idx,fr in frames(V+vid, 2):
        t=time.perf_counter(); boxes,scores,masks=det(fr); det_s=time.perf_counter()-t
        t=time.perf_counter(); faces=face.extract(fr, boxes, masks); face_s=time.perf_counter()-t
        t=time.perf_counter(); embs=appear(fr, boxes); appear_s=time.perf_counter()-t
        found=[{'q':round(float(f.get('face_quality',0)),2),'emb_dim':int(np.asarray(f.get('face_emb',np.zeros(0))).shape[0]),'bbox':None if f.get('face_bbox') is None else [round(float(x),1) for x in f['face_bbox']]} for f in faces]
        row['frames'].append({'frame':idx,'persons':int(len(boxes)),'det_s':round(det_s,2),'face_s':round(face_s,2),'appear_s':round(appear_s,2),'faces':found,'appear_shape':list(embs.shape),'rss_mb':rss()})
    res[vid]=row
print(json.dumps(res,indent=1))
