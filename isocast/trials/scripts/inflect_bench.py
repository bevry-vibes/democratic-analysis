import time,resource,json,sys,io,wave
from pathlib import Path
T='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/'
text='Hello everyone, welcome to the show. Thank you for joining us today.'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
def dur(b):
    w=wave.open(io.BytesIO(b)); return round(w.getnframes()/w.getframerate(),2), w.getframerate(), w.getsampwidth()*8*w.getnchannels()
# Mini
sys.path.insert(0, T+'inflect-mini-v3/core')
import synthesize as S
root=Path(T+'inflect-mini-v3/core')
t=time.perf_counter(); cli,rt,enh=S.load_selected('mini','cpu','base','canonical',root); load=time.perf_counter()-t
prep=cli.prepare_text(text, cli.load_numeric(root/'baseline'), 'conservative')
t=time.perf_counter(); b1,meta1=S.render(prep,'cassidy',rt,enh,42,'PCM_16'); s1=time.perf_counter()-t
t=time.perf_counter(); b2,meta2=S.render(prep,'cassidy',rt,enh,42,'PCM_16'); s2=time.perf_counter()-t
print(json.dumps({'model':'inflect-mini','load_s':round(load,2),'synth_first_s':round(s1,2),'synth_warm_s':round(s2,2),'audio':dur(b2),'rss_mb':rss()}))
# Micro
sys.path.pop(0); sys.modules.pop('synthesize',None)
mroot=Path(T+'inflect-micro-v3')
sys.path.insert(0,str(mroot))
import synthesize as M
M.verify_candidate(mroot)
t=time.perf_counter(); mr=M.load_runtime(mroot,'micro','cpu'); mload=time.perf_counter()-t
mp=M.prepare_text(text, M.load_numeric(mroot), 'conservative')
t=time.perf_counter(); mb1,mt1=M.render_prepared(mp,'cassidy',mr); ms1=time.perf_counter()-t
t=time.perf_counter(); mb2,mt2=M.render_prepared(mp,'cassidy',mr); ms2=time.perf_counter()-t
print(json.dumps({'model':'inflect-micro','load_s':round(mload,2),'synth_first_s':round(ms1,2),'synth_warm_s':round(ms2,2),'audio':dur(mb2),'rss_mb':rss()}))
