#!/usr/bin/env python3
"""Generate player section 11 (phoneme library) into auditions/index.html.

Reads manifest.json + /tmp/sandwich-results.json, copies bundled originals in,
emits static HTML (one option per row, grouped per phoneme), idempotent.
"""
import json
import shutil
import re

LIB = '/Users/balupton/Projects/vibes/tts-comparison/auditions/phoneme-library'
SRC = '/Users/balupton/Projects/vibes/sumba-bisa/public/audio'
INDEX = '/Users/balupton/Projects/vibes/tts-comparison/auditions/index.html'

man = json.load(open(f'{LIB}/manifest.json'))
sand = {r['pid']: r for r in json.load(open('/tmp/sandwich-results.json'))}

# copy bundled originals in as {pid}-current.mp3
copied = 0
for pid in man:
	try:
		shutil.copyfile(f'{SRC}/{pid}.mp3', f'{LIB}/{pid}-current.mp3')
		copied += 1
	except OSError:
		print(f'  no bundled source for {pid}')
print(f'copied {copied} originals')

ORDER = ['p', 'b', 't', 'd', 'k', 'g', 'f', 'v', 'θ', 'ð', 's', 'z', 'ʃ', 'ʒ',
         'tʃ', 'dʒ', 'h', 'm', 'n', 'ŋ', 'l', 'r', 'w', 'j',
         'iː', 'ɪ', 'e', 'æ', 'ɑ', 'ʌ', 'ɔː', 'ʊ', 'uː', 'ə', 'ɝ']
pids = [p for p in ORDER if p in man] + sorted(p for p in man if p not in ORDER)

rows = []
for pid in pids:
	entry = man[pid]
	opts = []
	opts.append(('current — the app\'s bundled recording', f'{pid}-current.mp3',
	             (entry.get('current') or 'Commons recording') + ''))
	if sand.get(pid, {}).get('ok'):
		opts.append(('extracted — first consonant cut from the sandwich', f'{pid}-extracted.mp3',
		             f'cut {sand[pid]["dur"]}s'))
	for i, a in enumerate(entry['alternates'], 1):
		label = a['title'].replace('File:', '')
		opts.append((f'alternate {i} — {label}',
		             f"{a['file']}", f"{a['license']} · {a['artist']}"))
	rows.append(f'<tr><th colspan="3">{pid} — {len(opts)} options</th></tr>')
	for label, file, meta in opts:
		rows.append(
			f'<tr><td class="engine">{label}</td><td class="text">{meta}</td>'
			f'<td><button class="play" data-src="phoneme-library/{file}">▶</button></td></tr>')

section = (
	'<h2>D · Phoneme library — every option per phoneme</h2>\n'
	'<p class="note">For each of the 35 bundled phonemes: the current recording, the extracted isolated take '
	'(cut from the "ʃ-a-ʃ" sandwich — plosives keep closure+release; sonorants keep their murmur), and every '
	'vetted Commons alternate (license · artist). Judge by ear; winners get wired into the app with attribution.</p>\n'
	'<table>\n' + '\n'.join(rows) + '\n</table>'
)

html = open(INDEX).read()
if '<h2>11 ·' in html or '<h2>D ·' in html:
	html = re.sub(r'<h2>(11 ·|D ·).*?</table>\n?', '', html, flags=re.S)
	html = html.replace('<script>', section + '\n\n<script>', 1)
else:
	html = html.replace('</body>\n</html>', section + '\n</body>\n</html>')
open(INDEX, 'w').write(html)
print(f'section 11 written: {sum(1 for r in rows if r.startswith("<tr><td"))} option rows')

# verify every data-src in the page resolves to an existing file
import os
base = os.path.dirname(INDEX)
missing = []
for m in re.finditer(r'data-src="([^"]+)"', html):
	p = os.path.join(base, m.group(1))
	if not os.path.exists(p):
		missing.append(m.group(1))
print(f'data-src check: {len(missing)} missing')
for f in missing[:20]:
	print('  MISSING', f)