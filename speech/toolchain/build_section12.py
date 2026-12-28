#!/usr/bin/env python3
"""Generate player section 12 (word render A/B: Higgs default vs current Piper)."""
import json
import os
import re
import shutil

WORDS_DIR = '/Users/balupton/Projects/vibes/sumba-bisa/public/audio/words'
HIGGS = os.path.expanduser('~/.cache/sumba-tts/higgs-words')
AUD = '/Users/balupton/Projects/vibes/tts-comparison/auditions'
INDEX = f'{AUD}/index.html'

words = sorted(os.path.splitext(f)[0] for f in os.listdir(WORDS_DIR) if f.endswith('.mp3'))
higgs_ready = [w for w in words if os.path.exists(f'{HIGGS}/{w}.mp3')]
print(f'{len(words)} words, higgs ready: {len(higgs_ready)}')
if len(higgs_ready) < len(words):
	print('higgs render incomplete — run again when it finishes')
	raise SystemExit(1)

os.makedirs(f'{AUD}/higgs-words', exist_ok=True)
os.makedirs(f'{AUD}/piper-words', exist_ok=True)
copied = 0
for w in words:
	shutil.copyfile(f'{HIGGS}/{w}.mp3', f'{AUD}/higgs-words/{w}.mp3')
	shutil.copyfile(f'{WORDS_DIR}/{w}.mp3', f'{AUD}/piper-words/{w}.mp3')
	copied += 1

rows = []
for w in words:
	rows.append(
		f'<tr><td class="engine">{w}</td>'
		f'<td><button class="play" data-src="higgs-words/{w}.mp3">▶</button></td>'
		f'<td><button class="play" data-src="piper-words/{w}.mp3">▶</button></td></tr>')

section = (
	'<h2>12 · Word render — Higgs v3 vs the current Piper (all 194 dictionary words)</h2>\n'
	'<p class="note">Higgs default voice, untrimmed (your verdict), capitalize+period form ("Bird." — the '
	'known-good fix for single words). Pick winners per word if you like — or all-Higgs. The app swap is one '
	'copy step once you\'ve heard this.</p>\n'
	'<table>\n<tr><th>Word</th><th>Higgs v3</th><th>Piper alan-low (current)</th></tr>\n'
	+ '\n'.join(rows) + '\n</table>'
)

html = open(INDEX).read()
if '<h2>12 ·' in html:
	html = re.sub(r'<h2>12 ·.*?</table>', section, html, flags=re.S)
else:
	html = html.replace('</body>\n</html>', section + '\n</body>\n</html>')
open(INDEX, 'w').write(html)
print(f'section 12 written: {copied} words × 2')

missing = []
for m in re.finditer(r'data-src="([^"]+)"', html):
	if not os.path.exists(os.path.join(AUD, m.group(1))):
		missing.append(m.group(1))
print(f'data-src check: {len(missing)} missing')
for f in missing[:10]:
	print('  MISSING', f)