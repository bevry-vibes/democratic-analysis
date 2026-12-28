#!/usr/bin/env python3
"""Render all 194 dictionary words with Higgs Audio v3 default voice.

Capitalize + period form ("Bird.") — the known-good fix for single words.
One model load, all words, no trimming (user verdict: Higgs is fine untrimmed).
Output: ~/.cache/sumba-tts/higgs-words/{word}.mp3 (idempotent resume).
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

WORDS_DIR = '/Users/balupton/Projects/vibes/sumba-bisa/public/audio/words'
OUT = os.path.expanduser('~/.cache/sumba-tts/higgs-words')
MODEL_ID = os.path.expanduser(
	'~/.cache/huggingface/hub/models--bosonai--higgs-audio-v3-tts-4b/snapshots/239f63fb7b02b1aa085f98d9efae5e35cc5523e8')

os.makedirs(OUT, exist_ok=True)
words = sorted(os.path.splitext(f)[0] for f in os.listdir(WORDS_DIR) if f.endswith('.mp3'))
todo = [w for w in words if not os.path.exists(f'{OUT}/{w}.mp3')]
print(f'{len(words)} words, {len(todo)} to render', flush=True)
if not todo:
	print('all done')
	sys.exit(0)

from mlx_audio.tts.utils import load_model

model = load_model(__import__('pathlib').Path(MODEL_ID))
print('model loaded', flush=True)

done = 0
for i, word in enumerate(todo):
	text = word.capitalize() + '.'
	try:
		audio = None
		sr = None
		for res in model.generate(text):
			audio = res.audio
			sr = res.sample_rate
		if audio is None or len(audio) == 0:
			print(f'{word}: EMPTY', flush=True)
			continue
		samples = np.asarray(audio, dtype=np.float32)
		peak = float(np.abs(samples).max())
		if peak <= 0.01:
			print(f'{word}: SILENCE (peak {peak:.4f})', flush=True)
			continue
		wav = '/tmp/higgs-word.wav'
		with wave.open(wav, 'w') as w:
			w.setnchannels(1)
			w.setsampwidth(2)
			w.setframerate(sr)
			w.writeframes((np.clip(samples / max(1e-9, max(1.0, peak)), -1, 1) * 32767).astype('<i2').tobytes())
		subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', wav,
		                '-codec:a', 'libmp3lame', '-qscale:a', '4', f'{OUT}/{word}.mp3'],
		               capture_output=True)
		if os.path.exists(f'{OUT}/{word}.mp3'):
			done += 1
		print(f'[{i + 1}/{len(todo)}] {word} ok ({len(samples) / sr:.2f}s)', flush=True)
	except Exception as e:
		print(f'{word}: ERROR {e}', flush=True)
print(f'rendered {done}/{len(todo)}', flush=True)