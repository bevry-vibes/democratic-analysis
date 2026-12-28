#!/usr/bin/env python3
"""Restructure the audition player: one Indonesian table, diagnostics moved out, TOC added."""
import re

INDEX = '/Users/balupton/Projects/vibes/tts-comparison/auditions/index.html'
DIAG = '/Users/balupton/Projects/vibes/tts-comparison/auditions/diagnostics.html'

html = open(INDEX).read()

# split into sections by <h2>
parts = re.split(r'(?=<h2>)', html)
head = parts[0]
sections = {}
order = []
for p in parts[1:]:
	num = re.match(r'<h2>(\d+) ·', p)
	if num:
		sections[num.group(1)] = p
		order.append(num.group(1))
tail = '</body>\n</html>'
# the trailing part after last section (contains the script + tail)
last = parts[-1]
if last.startswith('<h2>'):
	# script + tail live at the end of the last section block — split at <script>
	m = re.search(r'<script>', last)
	script_block = last[m.start():] if m else ''
else:
	script_block = last

head = head.split('</body>')[0].rstrip()
assert set(sections) == {str(i) for i in range(1, 14)}, f'sections found: {sorted(sections)}'

# --- merged Indonesian section
ind_rows = []
for sec in (sections['3'], sections['10']):
	for line in re.findall(r'<tr><td class="engine">.*?</tr>', sec):
		ind_rows.append(line)
indonesian = (
	'<h2>C · Bahasa Indonesia — every available voice in one table</h2>\n'
	'<p class="note">Standard Indonesian only — no open engine offers Indonesian "dialects"; Javanese (MMS-tts-jav) '
	'is the closest regional sample. <strong>Sumbanese (MMS-tts-kdb) exists but is gated — needs a Hugging Face '
	'token.</strong> The app currently uses Higgs and macOS Damayanti for its Indonesian speech.</p>\n'
	'<table>\n<tr><th>Voice</th><th>Text</th><th>Play</th></tr>\n'
	+ '\n'.join(ind_rows) + '\n</table>'
)

# --- diagnostics page (sections 4, 5, 6, 7, 8, 9)
diag_sections = [sections[k] for k in ('4', '5', '6', '7', '8', '9')]
diag_page = head.replace(
	'<p class="note">Pick with your ears.',
	'<p class="note">One-time A/B tests behind the decisions in FINDINGS.md (kept for reference — the calls are made). '
	'Voice tables live in <a style="color:#e8b478" href="index.html">index.html</a>. Pick with your ears.'
) + '\n'.join(diag_sections) + '\n' + script_block + '\n</body>\n</html>'
diag_page = diag_page.replace('<title>TTS Showdown — audition tables</title>',
                              '<title>TTS Showdown — engine diagnostics</title>')

# --- main page: A (matrix + full set), B (word render), C (indonesian), D (phoneme library), E (historical)
main_body = (
	sections['1'] + '\n' + sections['2'] + '\n'
	+ sections['12'].replace('<h2>12 ·', '<h2>B ·') + '\n'
	+ indonesian + '\n'
	+ sections['11'].replace('<h2>11 ·', '<h2>D ·') + '\n'
	+ sections['13'].replace('<h2>13 ·', '<h2>E ·')
)

toc = '''<p class="note"><strong>On this page:</strong> A · English voices (accent × gender + full sample set) ·
B · Word render A/B (Higgs v3 vs Piper, all 194 words) · C · Bahasa Indonesia (one table) ·
D · Phoneme library (every option per phoneme) · E · Historical 78rpm records.
One-time engine tests (Kokoro artifact A/B, breath A/B, IPA input, Higgs deep-dive, sandwich sources) moved to
<a style="color:#e8b478" href="diagnostics.html">diagnostics.html</a>.</p>\n'''

main_page = head + toc + main_body + '\n' + script_block + '\n</body>\n</html>'
open(INDEX, 'w').write(main_page)
open(DIAG, 'w').write(diag_page)

# verify every data-src on both pages resolves
import os
base = os.path.dirname(INDEX)
for page in (INDEX, DIAG):
	content = open(page).read()
	missing = [m.group(1) for m in re.finditer(r'data-src="([^"]+)"', content)
	           if not os.path.exists(os.path.join(base, m.group(1)))]
	print(os.path.basename(page), '— sections:', re.findall(r'<h2>([A-Z0-9]+) ·', content), f'— missing data-srcs: {len(missing)}')
	for f in missing[:5]:
		print('  MISSING', f)