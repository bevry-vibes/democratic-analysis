#!/usr/bin/env python3
"""Sandwich extraction v3: isolate the first consonant from bundled C-a-C recordings.

Cut = first energy region (≥100ms). For plosives/affricates the burst merges into
the vowel, so additionally cut at the first sustained voiced onset.
"""
import json
import math
import os
import subprocess
import wave

import numpy as np

SRC = '/Users/balupton/Projects/vibes/sumba-bisa/public/audio'
DST = '/Users/balupton/Projects/vibes/tts-comparison/auditions/phoneme-library'
SR = 16000
CONSONANTS = ['b', 'd', 'dʒ', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p', 'r', 's', 't',
              'tʃ', 'v', 'w', 'z', 'ð', 'ŋ', 'ʃ', 'ʒ', 'θ']
PLOS = {'p', 'b', 't', 'd', 'k', 'g', 'tʃ', 'dʒ'}


def load(path):
	proc = subprocess.run(
		['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
		capture_output=True)
	return np.frombuffer(proc.stdout, dtype=np.float32).copy()


def envelope(x, frame_ms=20, hop_ms=5):
	frame = int(SR * frame_ms / 1000)
	hop = int(SR * hop_ms / 1000)
	n = max(1, (len(x) - frame) // hop)
	return np.array([math.sqrt(float(np.mean(x[i * hop:i * hop + frame] ** 2)) + 1e-12) for i in range(n)])


def voicing(x, frame_ms=30, hop_ms=10):
	frame = int(SR * frame_ms / 1000)
	hop = int(SR * hop_ms / 1000)
	n = max(0, (len(x) - frame) // hop)
	out = np.zeros(n)
	lag_min, lag_max = int(SR / 400), int(SR / 100)  # F0 100–400 Hz
	for i in range(n):
		seg = x[i * hop:i * hop + frame].astype(np.float64)
		if np.sqrt(np.mean(seg * seg)) < 0.005:
			out[i] = 0
			continue
		seg = seg - seg.mean()
		ac = np.correlate(seg, seg, mode='full')[len(seg) - 1:]
		window = ac[lag_min:lag_max]
		out[i] = float(window.max() / ac[0]) if len(window) and ac[0] > 0 else 0
	return out


def extract(pid):
	src = f'{SRC}/{pid}.mp3'
	x = load(src)
	env = envelope(x)
	if len(env) < 10:
		return {'pid': pid, 'ok': False, 'reason': 'too short'}
	thresh = float(env.max()) * 0.06
	above = env > thresh
	regions = []
	start = None
	for i, a in enumerate(above):
		if a and start is None:
			start = i
		elif not a and start is not None:
			regions.append((start, i))
			start = None
	if start is not None:
		regions.append((start, len(env)))
	# merge regions separated by <80ms (frication amplitude dips split sounds)
	merged = []
	for s, e in regions:
		if merged and (s - merged[-1][1]) * 0.005 < 0.08:
			merged[-1] = (merged[-1][0], e)
		else:
			merged.append((s, e))
	regions = merged
	# first region at least 100ms (20 frames)
	r = next(((s, e) for s, e in regions if e - s >= 20), None)
	if not r:
		return {'pid': pid, 'ok': False, 'reason': 'no region ≥100ms'}
	r0, r1 = r
	a0 = max(0, int(r0 * (SR * 0.005)) - int(SR * 0.02))
	a1 = min(len(x), int(r1 * (SR * 0.005)) + int(SR * 0.03))
	if pid in PLOS:
		a0 = max(0, int(r0 * (SR * 0.005)) - int(SR * 0.15))
	cut = x[a0:a1].copy()
	trimmed = False
	if pid in PLOS:
		v = voicing(cut)
		run = 0
		onset = None
		for i, vv in enumerate(v):
			run = run + 1 if vv > 0.35 else 0
			if run >= 5:
				onset = i - run + 1
				break
		if onset is not None and onset >= 2:
			cut = cut[:int(onset * (SR * 0.01)) + int(SR * 0.06)]
			trimmed = True
	dur = len(cut) / SR
	if dur < 0.06 or dur > 1.2:
		return {'pid': pid, 'ok': False, 'reason': f'duration {dur:.2f}s'}
	fi, fo = int(SR * 0.015), int(SR * 0.03)
	if len(cut) > fi + fo:
		cut[:fi] *= np.linspace(0, 1, fi)
		cut[-fo:] *= np.linspace(1, 0, fo)
	peak = float(np.abs(cut).max())
	if peak > 0:
		cut *= min(4.0, 0.7 / peak)
	cut = np.clip(cut, -1, 1)
	tmp = '/tmp/sandwich.wav'
	with wave.open(tmp, 'w') as w:
		w.setnchannels(1)
		w.setsampwidth(2)
		w.setframerate(SR)
		w.writeframes((cut * 32767).astype('<i2').tobytes())
	dest = f'{DST}/{pid}-extracted.mp3'
	subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp,
	                '-codec:a', 'libmp3lame', '-qscale:a', '4', dest], capture_output=True)
	return {'pid': pid, 'ok': os.path.exists(dest), 'dur': round(dur, 2), 'plosive_cut': trimmed}


os.makedirs(DST, exist_ok=True)
results = [extract(pid) for pid in CONSONANTS]
for r in results:
	print(json.dumps(r, ensure_ascii=False))
json.dump(results, open('/tmp/sandwich-results.json', 'w'), ensure_ascii=False, indent=1)