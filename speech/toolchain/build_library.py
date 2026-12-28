#!/usr/bin/env python3
"""Rebuild phoneme library: recover failed vetted downloads + discover alternates for thin phonemes.

Phase A: fix manifest file fields to include .mp3
Phase B: re-download missing vetted alternates (index-based naming {pid}-alt{i}.mp3)
Phase C: descriptor search + seed-category co-members for phonemes with <6 alternates
Phase D: final per-phoneme report
"""
import json
import os
import re
import subprocess
import time
from urllib.parse import quote

UA = 'SumbaBisaPhonemeAudit/1.0 (local educational audition; contact: balupton@bevry.me) python-urllib'

LIB = '/Users/balupton/Projects/vibes/tts-comparison/auditions/phoneme-library'
MANIFEST = LIB + '/manifest.json'
VETTED = '/tmp/commons-vetted.json'
LOG = open('/tmp/library-rebuild.log', 'w')


def log(msg):
	LOG.write(msg + '\n')
	LOG.flush()


def api(params, tries=4):
	qs = '&'.join(f'{k}={quote(str(v))}' for k, v in params.items())
	url = f'https://commons.wikimedia.org/w/api.php?{qs}&format=json'
	for attempt in range(tries):
		out = subprocess.run(['curl', '-s', '--max-time', '30', '-A', UA, url], capture_output=True).stdout
		if out:
			try:
				return json.loads(out)
			except json.JSONDecodeError:
				pass
		time.sleep(2 * (attempt + 1))
	return {}


def imageinfo(title):
	j = api({'action': 'query', 'titles': title, 'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata'})
	for p in j.get('query', {}).get('pages', {}).values():
		ii = p.get('imageinfo')
		if not ii:
			return None
		ii = ii[0]
		md = ii.get('extmetadata', {})
		lic = (md.get('LicenseShortName', {}) or {}).get('value', 'unknown')
		artist = re.sub(r'<[^>]+>', '', (md.get('Artist', {}) or {}).get('value', '')).strip() or 'unknown'
		return {'url': ii['url'], 'size': ii.get('size', 0), 'license': lic, 'artist': artist}
	return None


def download(title, dest, max_bytes=6_000_000):
	info = imageinfo(title)
	if not info or info['size'] > max_bytes or not info['url']:
		log(f'  SKIP {title} (info={info is not None} size={info and info["size"]})')
		return None
	tmp = '/tmp/pl-dl.bin'
	ok = False
	for attempt in range(6):
		r = subprocess.run(
			['curl', '-sL', '--max-time', '120', '-A', UA, '-w', '%{http_code}', '-o', tmp, info['url']],
			capture_output=True)
		code = (r.stdout or b'').decode()[-3:]
		if code == '429':
			wait = 60 * (attempt + 1)
			log(f'  429 rate-limited — sleeping {wait}s ({title})')
			time.sleep(wait)
			continue
		if r.returncode == 0 and os.path.exists(tmp) and os.path.getsize(tmp) > 2000 and magic_ok(tmp):
			ok = True
			break
		time.sleep(30 * (attempt + 1))
	if not ok:
		log(f'  DL FAIL {title}')
		return None
	r = subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-codec:a', 'libmp3lame', '-qscale:a', '4', dest], capture_output=True)
	if r.returncode != 0 or not os.path.exists(dest) or os.path.getsize(dest) < 1000:
		log(f'  CONV FAIL {title}')
		return None
	os.remove(tmp)
	return {'file': os.path.basename(dest), 'title': title, 'license': info['license'], 'artist': info['artist']}


def magic_ok(path):
	"""The download must be audio, not a Wikimedia error page."""
	with open(path, 'rb') as f:
		head = f.read(16)
	return head[:4] in (b'OggS', b'RIFF', b'fLaC', b'ID3\x03') or head[:2] in (b'\xff\xfb', b'\xff\xf3') or head[:4] == b'\x1aE\xdf\xa3'


def norm(s):
	return re.sub(r'\s+', ' ', s.lower().replace('–', '-').replace('—', '-').replace('-', ' ')).strip()


AUDIO = ('.ogg', '.oga', '.wav', '.mp3', '.flac', '.opus')
UNIVERSAL_REJECT = ['labiali', 'ejective', 'implosive', 'aspirated', 'unaspirated', 'click',
                    'breathy', 'creaky', 'lisp', 'coarticulated', 'spectrogram', 'lateral', 'tap', 'trill']
VOICED = set('bd dv ð z ʒ g m n ŋ l r w j'.split()) - {' '}
VOICED = {'b', 'd', 'dʒ', 'v', 'ð', 'z', 'ʒ', 'g', 'm', 'n', 'ŋ', 'l', 'r', 'w', 'j'}
VOWELS = {'iː', 'ɪ', 'e', 'æ', 'ɑ', 'ʌ', 'ɔː', 'ʊ', 'uː', 'ə', 'ɝ'}

# per-pid descriptor(s) + extra reject tokens
DESC = {
	'p': (['voiceless bilabial plosive'], []),
	'b': (['voiced bilabial plosive'], []),
	't': (['voiceless alveolar plosive'], []),
	'd': (['voiced alveolar plosive'], []),
	'k': (['voiceless velar plosive'], []),
	'g': (['voiced velar plosive'], []),
	'tʃ': (['voiceless palato-alveolar affricate'], ['sibilant', 'fricative']),
	'dʒ': (['voiced palato-alveolar affricate'], ['sibilant', 'fricative']),
	'f': (['voiceless labiodental fricative'], []),
	'v': (['voiced labiodental fricative'], []),
	'θ': (['voiceless dental fricative', 'voiceless interdental fricative'], ['sibilant']),
	'ð': (['voiced dental fricative', 'voiced interdental fricative'], ['sibilant']),
	's': (['voiceless alveolar sibilant'], ['affricate']),
	'z': (['voiced alveolar sibilant'], ['affricate']),
	'ʃ': (['voiceless palato-alveolar sibilant'], ['affricate']),
	'ʒ': (['voiced palato-alveolar sibilant'], ['affricate']),
	'h': (['voiceless glottal fricative', 'voiceless glottal transition'], []),
	'm': (['bilabial nasal'], []),
	'n': (['alveolar nasal'], []),
	'ŋ': (['velar nasal'], []),
	'l': (['alveolar lateral approximant'], []),
	'r': (['voiced alveolar approximant', 'voiced postalveolar approximant', 'retroflex approximant'], []),
	'w': (['voiced labial-velar approximant', 'voiced labio-velar approximant'], []),
	'j': (['voiced palatal approximant'], []),
	'iː': (['close front unrounded vowel'], []),
	'ɪ': (['near-close near-front unrounded vowel'], []),
	'e': (['close-mid front unrounded vowel'], []),
	'æ': (['near-open front unrounded vowel'], []),
	'ɑ': (['open back unrounded vowel'], []),
	'ʌ': (['open-mid back unrounded vowel'], []),
	'ɔː': (['open-mid back rounded vowel'], []),
	'ʊ': (['near-close near-back rounded vowel'], []),
	'uː': (['close back rounded vowel'], []),
	'ə': (['mid central vowel', 'schwa'], []),
	'ɝ': (['r-colored vowel', 'r-coloured vowel', 'rhotacized mid central vowel'], []),
}


def title_ok(pid, title):
	n = norm(title)
	if not title.lower().endswith(AUDIO):
		return False
	descriptors, extra = DESC[pid]
	for bad in UNIVERSAL_REJECT:
		if bad in n:
			return False
	if pid in {'ʃ', 'ʒ', 'tʃ', 'dʒ', 's', 'z'} and 'alveolo-palatal' in n:
		return False
	for tok in extra:
		if tok in n:
			return False
	if pid in VOICED and 'voiceless' in n:
		return False
	if pid not in VOICED and pid not in VOWELS and 'voiced' in n:
		return False
	if pid in VOWELS and pid != 'ɝ' and ('rhotacized' in n or 'r colored' in n or 'nasalized' in n):
		return False
	return any(norm(d) in n for d in descriptors)


def seed_categories(seed_title):
	j = api({'action': 'query', 'titles': seed_title, 'prop': 'categories', 'cllimit': '200'})
	for p in j.get('query', {}).get('pages', {}).values():
		return [c['title'] for c in p.get('categories', []) if not any(
			x in c['title'] for x in ['License', 'GFDL', 'migration', 'CC-', 'Attribution', 'Self', 'Uploaded',
			                          'With ', 'Photographs', 'PD-', 'author', 'source', 'infobox', 'missing'])]
	return []


def category_members(cat, limit=100):
	j = api({'action': 'query', 'list': 'categorymembers', 'cmtitle': cat, 'cmtype': 'file', 'cmlimit': str(limit)})
	return [m['title'] for m in j.get('query', {}).get('categorymembers', [])]


def search_files(query, limit=20):
	j = api({'action': 'query', 'list': 'search', 'srsearch': query, 'srnamespace': '6', 'srlimit': str(limit)})
	return [r['title'] for r in j.get('query', {}).get('search', [])]


vetted = json.load(open(VETTED))
man = json.load(open(MANIFEST))
existing_titles = set()
for pid, entry in man.items():
	for a in entry['alternates']:
		existing_titles.add(a['title'])
	if entry.get('current'):
		existing_titles.add(entry['current'])

# ---- Phase A: fix .mp3 extensions
fixed = 0
for pid, entry in man.items():
	for a in entry['alternates']:
		if not a['file'].endswith('.mp3'):
			a['file'] += '.mp3'
			fixed += 1
log(f'phase A: fixed {fixed} manifest file fields')

# ---- Phase B: recover missing vetted downloads
recovered = 0
for pid, entry in vetted.items():
	m = man.setdefault(pid, {'ipa': pid, 'current': entry.get('title', ''), 'alternates': []})
	m.setdefault('alternates', [])
	have_idx = set()
	for a in m['alternates']:
		base = a['file'].rsplit('-alt', 1)[0]
		try:
			have_idx.add(int(a['file'].rsplit('alt', 1)[1].split('.mp3')[0]))
		except (ValueError, IndexError):
			pass
	for i, title in enumerate(entry['alternates']):
		if i in have_idx or title in existing_titles:
			continue
		dest = f'{LIB}/{pid}-alt{i}.mp3'
		res = download(title, dest)
		if res:
			m['alternates'].append(res)
			existing_titles.add(title)
			recovered += 1
		time.sleep(15)
	log(f'phase B: recovered {recovered}')

# ---- Phase C: discover new alternates for thin phonemes
discovered = 0
for pid, entry in vetted.items():
	m = man.setdefault(pid, {'ipa': pid, 'current': entry.get('title', ''), 'alternates': []})
	have = {a['title'] for a in m['alternates']}
	want = 8 - len(m['alternates'])
	if want <= 0:
		continue
	if want <= 0:
		continue
	seed_title = entry.get('title', '')
	descriptors, _extra = DESC[pid]
	candidates = []
	# 1. descriptor search
	for d in descriptors[:2]:
		candidates += search_files(d, 20)
	# 2. co-members of seed's specific categories
	seed_title_var = seed_title
	cats = seed_categories(seed_title_var) if seed_title_var else []
	for cat in cats:
		if norm(pid) and (norm(pid) in norm(cat) or 'IPA' in cat or any(norm(d) in norm(cat) for d in descriptors)):
			candidates += category_members(cat, 100)
	time.sleep(15)
	got = 0
	seen = set()
	# pass 1: descriptor-matching candidates
	# pass 2 (thin pids only): word exemplars — any audio co-member, labeled as such
	thin = len(m['alternates']) < 3
	for allow_words in (False, True):
		if allow_words and not thin:
			break
		for title in candidates:
			if got >= want:
				break
			if title in have or title in existing_titles or title == seed_title or title in seen:
				continue
			seen.add(title)
			if not title_ok(pid, title):
				if not allow_words or not title.lower().endswith(AUDIO):
					continue
				norm_t = norm(title)
				if any(bad in norm_t for bad in ['spectrogram', 'svg', 'pdf', 'gif', 'jpg', 'png']):
					continue
			dest = f'{LIB}/{pid}-new{got}.mp3'
			res = download(title, dest)
			if res:
				if allow_words:
					res['title'] += ' (word exemplar)'
				m['alternates'].append(res)
				have.add(title)
				existing_titles.add(title)
				got += 1
				discovered += 1
			time.sleep(15)
	log(f'{pid}: {len(m["alternates"])} alternates total')

# ---- Phase D: save + report
man_out = {p: man[p] for p in sorted(man)}
for pid, entry in man_out.items():
	entry['alternates'] = [a for a in entry['alternates'] if os.path.exists(os.path.join(LIB, a['file']))]
json.dump(man_out, open(MANIFEST, 'w'), ensure_ascii=False, indent=1)
log('=== FINAL ===')
for pid, entry in sorted(man_out.items()):
	log(f'{pid}: {len(entry["alternates"])}')
log(f'recovered={recovered} discovered={discovered}')
log('library rebuild complete')
LOG.close()