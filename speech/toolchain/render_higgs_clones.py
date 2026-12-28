#!/usr/bin/env python3
"""Higgs accent clones from macOS Samantha (US F) and Daniel (GB M) references.

Runs AFTER the 194-word render (never two model jobs at once). One model load,
all texts. Output: ~/.cache/sumba-tts/higgs-clones/.
"""
import os
import subprocess
import sys
import wave

import numpy as np

OUT = os.path.expanduser('~/.cache/sumba-tts/higgs-clones')
MODEL_ID = os.path.expanduser(
	'~/.cache/huggingface/hub/models--bosonai--higgs-audio-v3-tts-4b/snapshots/239f63fb7b02b1aa085f98d9efae5e35cc5523e8')
os.makedirs(OUT, exist_ok=True)

REFS = [
	('samantha-us-f', 'Samantha'),
	('daniel-gb-m', 'Daniel'),
]
TEXTS = [
	('matrix', 'Bird. Stop. The best sand in the land. Sumba bisa!'),
	('sentence', 'The best sand in the land.'),
	('sumba', 'Sumba bisa!'),
]

# 1. capture macOS reference audio (skip refs that already exist)
refs = {}
for slug, voice in REFS:
	aiff = f'{OUT}/{slug}-ref.aiff'
	wav = f'{OUT}/{slug}-ref.wav'
	if not os.path.exists(wav):
		if not os.path.exists(aiff):
			r = subprocess.run(['say', '-v', voice, '--data-format=alaw', '-o', aiff, 'The best sand in the land. Bird. Stop.'],
			                   capture_output=True)
			if r.returncode != 0 or not os.path.exists(aiff):
				print(f'{voice}: say failed {r.stderr[:200]}', flush=True)
				continue
		r = subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', aiff, '-ac', '1', '-ar', '24000', wav], capture_output=True)
		if r.returncode != 0 or not os.path.exists(wav):
			print(f'{voice}: aiff→wav failed', flush=True)
			continue
	os.remove(aiff) if os.path.exists(aiff) else None
	# reference transcript = exactly what was said
	refs[slug] = (wav, 'The best sand in the land. Bird. Stop.')
print(f'refs ready: {list(refs)}', flush=True)
if not refs:
	sys.exit(1)

from mlx_audio.tts.utils import load_model

model = load_model(__import__('pathlib').Path(MODEL_ID))
print('model loaded', flush=True)

for slug, (audio_path, ref_text) in refs.items():
	for key, text in TEXTS:
		dest = f'{OUT}/{slug}-{key}.mp3'
		if os.path.exists(dest):
			continue
		try:
			audio, sr = None, None
			for res in model.generate(text, ref_audio=audio_path, ref_text=ref_text):
				audio, sr = res.audio, res.sample_rate
			if audio is None or len(audio) == 0:
				print(f'{slug}-{key}: EMPTY', flush=True)
				continue
			samples = np.asarray(audio, dtype=np.float32)
			peak = float(np.abs(samples).max())
			if peak <= 0.01:
				print(f'{slug}-{key}: SILENCE', flush=True)
				continue
			wav = '/tmp/higgs-clone.wav'
			with wave.open(wav, 'w') as w:
				w.setnchannels(1)
				w.setsampwidth(2)
				w.setframerate(sr)
				w.writeframes((np.clip(samples / max(1e-9, max(1.0, peak)), -1, 1) * 32767).astype('<i2').tobytes())
			subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', wav,
			                '-codec:a', 'libmp3lame', '-qscale:a', '4', dest], capture_output=True)
			print(f'{slug}-{key}: ok', flush=True)
		except Exception as e:
			print(f'{slug}-{key}: ERROR {e}', flush=True)
print('clones done', flush=True)