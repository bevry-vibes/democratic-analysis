#!/usr/bin/env python3
"""Discover + vet Commons alternates per phoneme via shared specific categories."""
import json
import subprocess
import time
from urllib.parse import quote

data = json.load(open('/tmp/commons-alternates.json'))
# only truly cross-cutting categories are "generic"; everything else is a matching key
GENERIC = {'Category:Audio files of phonetic samples', 'Category:Pulmonic consonants',
           'Category:Oral consonants', 'Category:Obstruent consonants', 'Category:Central consonants',
           'Category:Peripheral consonants', 'Category:Vowel sounds', 'Category:Labial consonants',
           'Category:Coronal consonants', 'Category:Dorsal consonants'}
MANNER = {'Category:Fricative consonants', 'Category:Plosive consonants', 'Category:Affricate consonants',
          'Category:Nasal consonants', 'Category:Approximant consonants', 'Category:Sibilant consonants'}
VOICING = {'Category:Unvoiced consonants', 'Category:Voiced consonants'}


def api(params, tries=4):
	qs = '&'.join(f'{k}={quote(str(v))}' for k, v in params.items())
	url = f'https://commons.wikimedia.org/w/api.php?{qs}&format=json'
	for attempt in range(tries):
		out = subprocess.run(['curl', '-s', '--max-time', '25', url], capture_output=True).stdout
		if out:
			try:
				return json.loads(out)
			except json.JSONDecodeError:
				pass
		time.sleep(2 * (attempt + 1))
	return {}


our_titles = [entry['title'] for entry in data.values()]
alt_titles = sorted({m for v in data.values() for m in v['alternates']})
print(f'categories: {len(our_titles)} ours + {len(alt_titles)} alternates', flush=True)
cats = {}
for i in range(0, len(our_titles + alt_titles), 25):
	batch = (our_titles + alt_titles)[i:i + 25]
	j = api({'action': 'query', 'titles': '|'.join(batch), 'prop': 'categories', 'cllimit': '200'})
	for p in j.get('query', {}).get('pages', {}).values():
		if 'title' not in p:
			continue
		raw = {c['title'] for c in p.get('categories', []) if not any(x in c['title'] for x in ['License', 'GFDL', 'migration', 'CC-BY', 'Attribution', 'Self', 'Uploaded', 'With', 'Photographs', 'PD-'])}
		cats[p['title']] = raw - GENERIC
	time.sleep(0.5)

# discover alternates by category membership, not name
vetted = {}
for pid, entry in data.items():
	our_cats = cats.get(entry['title'], set())
	our_manner = our_cats & MANNER
	our_voicing = our_cats & VOICING
	keep = []
	for m in alt_titles:
		if m == entry['title']:
			continue
		mcats = cats.get(m, set())
		if not (our_cats & mcats):
			continue
		if our_manner and not (our_manner & mcats):
			continue
		m_voicing = mcats & VOICING
		if our_voicing and m_voicing and our_voicing != m_voicing:
			continue
		keep.append(m)
	vetted[pid] = {'ipa': entry['ipa'], 'title': entry['title'], 'alternates': keep}
	print(f'{pid} ({entry["ipa"]}): {len(keep)} vetted', flush=True)

json.dump(vetted, open('/tmp/commons-vetted.json', 'w'), ensure_ascii=False)
total = sum(len(v['alternates']) for v in vetted.values())
print(f'saved /tmp/commons-vetted.json — {total} vetted alternates', flush=True)