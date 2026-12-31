import time,resource,json,sys
import torch
from dots_scribe.mini import mini_prompt, checked_result, STOP_IDS
from dots_scribe.mini_decoding import processors
from dots_scribe.audio import load_audio_mono_16k
from qwen_asr.core.transformers_backend.modeling_qwen3_asr import Qwen3ASRForConditionalGeneration
from transformers import AutoTokenizer, WhisperFeatureExtractor
F='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
M='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/models/dots-scribe-mini'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
device='mps' if torch.backends.mps.is_available() else 'cpu'
dtype=torch.bfloat16 if device!='cpu' else torch.float32
print('device',device,'dtype',dtype,flush=True)
t0=time.perf_counter()
tokenizer=AutoTokenizer.from_pretrained(M)
extractor=WhisperFeatureExtractor.from_pretrained(M)
checkpoint=Qwen3ASRForConditionalGeneration.config_class.from_pretrained(M)
tc=checkpoint.thinker_config.text_config
if tc.rope_scaling is None: tc.rope_scaling=tc.rope_parameters
print('tokenizer/config',round(time.perf_counter()-t0,2),flush=True)
t0=time.perf_counter()
network=Qwen3ASRForConditionalGeneration.from_pretrained(M, config=checkpoint, dtype=dtype, attn_implementation='sdpa', use_safetensors=True).eval().to(device=device,dtype=dtype)
print('load',round(time.perf_counter()-t0,2),flush=True)
config=network.config.thinker_config
for name in sys.argv[1:]:
    wave,rate,duration=load_audio_mono_16k(F+name)
    features=extractor(wave,sampling_rate=rate,padding='longest',truncation=False,return_attention_mask=True,return_tensors='pt')
    prompt,slots=mini_prompt(int(features.attention_mask.sum()))
    inputs=tokenizer(prompt,add_special_tokens=False,return_tensors='pt')
    length=inputs.input_ids.shape[1]
    t0=time.perf_counter()
    with torch.inference_mode():
        output=network.generate(input_ids=inputs.input_ids.to(device), attention_mask=inputs.attention_mask.to(device), input_features=features.input_features.to(device=device,dtype=dtype), feature_attention_mask=features.attention_mask.to(device), max_new_tokens=1200, do_sample=False, pad_token_id=STOP_IDS[0], eos_token_id=STOP_IDS, logits_processor=processors(tokenizer, config.text_config.vocab_size, STOP_IDS))
    dt=time.perf_counter()-t0
    ids=output.sequences[0,length:].tolist()
    raw=tokenizer.decode(ids[:-1])
    print(json.dumps({'clip':name,'dur_s':round(duration,2),'sec':round(dt,2),'rtf':round(duration/dt,2),'rss_mb':rss(),'raw':raw[:1200]}),flush=True)
