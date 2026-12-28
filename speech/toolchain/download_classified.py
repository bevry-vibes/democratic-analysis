#!/usr/bin/env python3
"""Download the newly classified full-category takes as phoneme-library alternates.

Reads /tmp/full-category-classified.json (multilingual descriptor match of the
484-file category), skips titles already in the manifest, downloads the rest at
rate-limit-safe pacing as {pid}-cat{n}.mp3, appends manifest.json.
"""
import json
import os
import re
import subprocess
import time
from urllib.parse import quote

LIB = '/Users/balupton/Projects/vibes/tts-comparison/auditions/phoneme-library'
MANIFEST = LIB + '/manifest.json'
POOL = '/tmp/full-category-classified.json'
LOG = open('/tmp/cat-download.log', 'w')
UA = 'SumbaBisaPhonemeAudit/1.0 (local educational audition; contact: balupton@bevry.me) python-urllib'


def log(msg):
	LOG.write(msg + '\n')
	LOG.flush()


def api(params, tries=4):
	qs = '&'.join(f'{k}={quote(str(v))}' for k, v in params.items())
	url = f'https://commons.wikimedia.org/w/api.php?{qs}&format=json'
	for attempt in range(4):
		out = subprocess.run(['curl', '-s', '--max-time', '30', '-A', UA, url], capture_output=True).stdout
		if out:
			try:
				return json.loads(out)
			except json.JSONDecodeError:
				pass
		time.sleep(2 * (attempt + 1))
	return {}


def magic_ok(path):
	with open(path, 'rb') as f:
		head = f.read(16)
	return head[:4] in (b'OggS', b'RIFF', b'fLaC', b'ID3\x03') or head[:2] in (b'\xff\xfb', b'\xff\xf3') or head[:4] == b'\x1aE\xdf\xa3'


def download(title, dest):
	j = api({'action': 'query', 'titles': title, 'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata'})
	info = None
	for p in j.get('query', {}).get('pages', {}).values():
		ii = p.get('imageinfo')
		if ii:
			ii = ii[0]
			md = ii.get('extmetadata', {})
			lic = (md.get('LicenseShortName', {}) or {}).get('value', 'unknown')
			artist = re.sub(r'<[^>]+>', '', (md.get('Artist', {}) or {}).get('value', '')).strip() or 'unknown'
			info = {'url': ii['url'], 'size': ii.get('size', 0), 'license': lic, 'artist': artist}
	if not info or info['size'] > 6_000_000:
		log(f'  SKIP {title}')
		return None
	tmp = '/tmp/cat-dl.bin'
	ok = False
	for attempt in range(5):
		r = subprocess.run(['curl', '-sL', '--max-time', '120', '-A', UA, '-w', '%{http_code}', '-o', tmp, info['url']],
		                   capture_output=True)
		code = (r.stdout or b'').decode()[-3:]
		if code == '429':
			wait = 60 * (attempt + 1)
			log(f'  429 — sleeping {wait}s ({title})')
			time.sleep(wait)
			continue
		if r.returncode == 0 and os.path.exists(tmp) and os.path.getsize(tmp) > 2000 and magic_ok(tmp):
			ok = True
			break
		time.sleep(15 * (attempt + 1))
	if not ok:
		log(f'  DL FAIL {title}')
		return None
	r = subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-codec:a', 'libmp3lame', '-qscale:a', '4', dest],
	                   capture_output=True)
	if r.returncode != 0 or not os.path.exists(dest) or os.path.getsize(dest) < 1000:
		log(f'  CONV FAIL {title}')
		return None
	os.remove(tmp)
	time.sleep(15)
	return {'file': os.path.basename(dest), 'title': title, 'license': info['license'], 'artist': info['artist']}


pool = json.load(open(POOL))
man = json.load(open(MANIFEST))
existing = set()
for pid, entry in man.items():
	for a in entry['alternates']:
		existing.add(a['title'])
	existing.add(entry.get('current', ''))

made = 0
for pid in sorted(pool):
	m = man.setdefault(pid, {'ipa': pid, 'current': '', 'alternates': []})
	have = {a['title'] for a in m['alternates']}
	got = 0
	for title in pool[pid]:
		if title in have or title in existing:
			continue
		dest = f'{LIB}/{pid}-cat{got}.mp3'
		res = download(title, dest)
		if res:
			m['alternates'].append(res)
			existing.add(title)
			have.add(title)
			got += 1
			made += 1
	log(f'{pid}: +{got}')
json.dump(man, open(MANIFEST, 'w'), ensure_ascii=False, indent=1)
log(f'downloaded {made} new takes')
LOG.close()