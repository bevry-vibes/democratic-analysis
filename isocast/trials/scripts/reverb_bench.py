import time,resource,json,soundfile as sf
from reverb_tts import TTS
F='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/fixtures/'
O='/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials/out/'
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1)
t0=time.perf_counter(); tts=TTS.from_pretrained('software-mansion/Reverb-TTS'); load=time.perf_counter()-t0
print(json.dumps({'load_s':round(load,2),'sample_rate':tts.sample_rate,'rss_mb':rss()}),flush=True)
text='Hello everyone, welcome to the show. Thank you for joining us today.'
voice=tts.preset_voice('en_male_narrator_1')
t0=time.perf_counter(); audio=tts.generate(text, voice, language='en'); dt1=time.perf_counter()-t0
sf.write(O+'reverb-preset.wav', audio, tts.sample_rate)
print(json.dumps({'preset_first_s':round(dt1,2),'audio_s':round(len(audio)/tts.sample_rate,2),'rtf':round(len(audio)/tts.sample_rate/dt1,2),'rss_mb':rss()}),flush=True)
t0=time.perf_counter(); audio2=tts.generate(text, voice, language='en'); dt2=time.perf_counter()-t0
sf.write(O+'reverb-preset-warm.wav', audio2, tts.sample_rate)
print(json.dumps({'preset_warm_s':round(dt2,2),'audio_s':round(len(audio2)/tts.sample_rate,2),'rtf':round(len(audio2)/tts.sample_rate/dt2,2)}),flush=True)
# clone from genesis 8s clip (trim to 6s ref)
import wave, numpy as np
w=wave.open(F+'genesis-en-8s.wav'); sr=w.getframerate(); pcm=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768.0
ref=pcm[:sr*5]
t0=time.perf_counter(); cv=tts.voice(ref, 'Alright, and this is me moving around while I read the first chapter.', 'en', sample_rate=sr); vdt=time.perf_counter()-t0
t0=time.perf_counter(); audio3=tts.generate(text, cv, language='en'); dt3=time.perf_counter()-t0
sf.write(O+'reverb-clone.wav', audio3, tts.sample_rate)
print(json.dumps({'voice_encode_s':round(vdt,2),'clone_s':round(dt3,2),'audio_s':round(len(audio3)/tts.sample_rate,2),'rtf':round(len(audio3)/tts.sample_rate/dt3,2),'rss_mb':rss()}),flush=True)
