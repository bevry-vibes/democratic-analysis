import time,resource,json,torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
M='facebook/nllb-200-distilled-600M'
F='/Users/balupton/Projects/vibes/democratic-analysis/trials/fixtures/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
device='mps' if torch.backends.mps.is_available() else 'cpu'
dtype=torch.bfloat16 if device!='cpu' else torch.float32
t=time.perf_counter()
tok=AutoTokenizer.from_pretrained(M, src_lang='eng_Latn')
model=AutoModelForSeq2SeqLM.from_pretrained(M, dtype=dtype).to(device).eval()
load=time.perf_counter()-t
print(json.dumps({'load_s':round(load,2),'device':device,'dtype':str(dtype),'rss_mb':rss()}),flush=True)
import json as J
verses=J.load(open('/Users/balupton/Projects/vibes/democratic-analysis/trials/samples/expected/genesis-verses.json'))['lines']
texts=[v['text'] for v in verses]
refs=[v['translation'] for v in verses]
def run(texts, src, tgt):
 tok.src_lang=src; forced=tok.convert_tokens_to_ids(tgt)
 out=[]; times=[]
 for text in texts:
  ins=tok(text, return_tensors='pt', truncation=True).to(device)
  t=time.perf_counter()
  with torch.inference_mode():
   gen=model.generate(**ins, forced_bos_token_id=forced, max_new_tokens=256, num_beams=1, do_sample=False)
  times.append(round(time.perf_counter()-t,2))
  out.append(tok.batch_decode(gen, skip_special_tokens=True)[0])
 return out,times
out,times=run(texts,'eng_Latn','ind_Latn')
for text,ref,got,sec in zip(texts,refs,out,times):
 print(json.dumps({'src_en':text,'ref_id':ref,'nllb_id':got,'sec':sec}))
payload=' '.join(texts[:2])
back,btimes=run([refs[0],refs[2]],'ind_Latn','eng_Latn')
for ref,got,sec in zip([refs[0],refs[2]],back,btimes): print(json.dumps({'src_id':ref,'nllb_en':got,'sec':sec}))
print(json.dumps({'cold_load_s':round(load,2),'warm_total_id_s':round(sum(times),2),'rss_mb':rss()}))
