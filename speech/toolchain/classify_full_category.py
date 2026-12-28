#!/usr/bin/env python3
"""Classify ALL Commons phonetic-sample files into our 35 phonemes.

Multilingual descriptor matching: English + Spanish + French + German + Italian
naming of the same IPA sounds (each language's wiki uploaded its own IPA chart).
"""
import json
import re

members = json.load(open('/tmp/phonetic-samples-members.json'))
AUDIO = ('.ogg', '.oga', '.wav', '.mp3', '.flac', '.opus')


def norm(s):
	return re.sub(r'\s+', ' ', s.lower().replace('–', '-').replace('—', '-').replace('-', ' ')).strip()


REJECT = ['labiali', 'labiali[sz]ed', 'ejective', 'implosif', 'implosive', 'aspirated', 'aspirada',
          'non sibilant',
          'unaspirated', 'click', 'clic ', 'breathy', 'creaky', 'lisp', 'coarticulated', 'spectrogram',
          'trill', 'vibrante', 'flap', 'tap', 'retroflex', 'uvular', 'pharyngeal', 'faríngea', 'pharyngé',
          'epiglottal', 'glottal stop', 'linguolabial', 'webm', 'voice sample', 'cs)', 'pone', 'darija',
          'alveolo-palatal', 'alveolo palatal', 'palatalizada', 'palatalized', 'velarized', 'velarised',
          'nasalized', 'nasalised', 'sibilant affricate', 'demonstration', 'hiatus', 'múltiple',
          'non-sibilant', 'lateral fricative', 'lateral click', 'lateral ejective', 'lateral affricate',
          'lateral lisp', 'lateral flap']

# per pid: list of descriptor fragments (normalized, hyphens→spaces); ALL must appear in title
# voiced/voiceless handled separately
POS = {
	'p': ['bilabial'] + ['occlusiva bilabial', 'oclusiva bilabial'] + ['occlusive bilabiale'],
	'b': ['bilabial'],
	't': ['alveolar'],
	'd': ['alveolar'],
	'k': ['velar'],
	'g': ['velar'],
	'f': ['labiodental', 'labio dental', 'labio dentale'],
	'v': ['labiodental', 'labio dental'],
	'θ': ['dental', 'interdental'],
	'ð': ['dental', 'interdental'],
	's': ['alveolar sibilant', 'alveolar fricativa', 'alveolar fricative'],
	'z': ['alveolar sibilant', 'alveolar fricativa', 'alveolar fricative', 'alveolar sonorizada'],
	'ʃ': ['postalveolar', 'palato alveolar', 'palatoalveolar', 'post alveolar', 'palato alvéolaire'],
	'ʒ': ['postalveolar', 'palato alveolar', 'post alveolar'],
	'tʃ': ['postalveolar', 'palato alveolar', 'post alveolar', 'africada postalveolar', 'affriquée post'],
	'dʒ': ['postalveolar', 'palato alveolar', 'post alveolar', 'africada postalveolar', 'africada postal'],
	'h': ['glottal'],
	'm': ['bilabial nasal', 'nasal bilabial', 'nasale bilabiale'],
	'n': ['alveolar nasal', 'nasal alveolar', 'nasale alvéolaire', 'nasal alveolar'],
	'ŋ': ['velar nasal', 'nasal velar', 'nasale velaire', 'nasal velar sorda'],
	'l': ['lateral approximant', 'aproximante lateral', 'aproximante lateral', 'latérale approximante', 'aproximante lateral alveolar', 'lateral dental', 'lateral palatal'],
	'r': ['alveolar approximant', 'postalveolar approximant', 'aproximante alveolar', 'aproximante postalveolar'],
	'w': ['labial velar approximant', 'labio velar approximant', 'labio velar', 'labio vélaire'],
	'j': ['palatal approximant', 'aproximante palatal', 'aproximante palatal', 'approximante palatale', 'aproximante palatal'],
	'iː': ['close front unrounded', 'cerrada anterior', 'fermée antérieure'],
	'ɪ': ['near close near front unrounded', 'near close front unrounded', 'prequasi close front'],
	'e': ['close mid front unrounded', 'media anterior', 'moyenne antérieure', 'cerrada media anterior'],
	'æ': ['near open front unrounded', 'semiabierta anterior', 'quasi ouverte antérieure'],
	'ɑ': ['open back unrounded', 'abierta posterior', 'abierta posterior', 'ouverte postérieure'],
	'ʌ': ['open mid back unrounded', 'media posterior', 'media posterior no redondeada', 'moyenne postérieure'],
	'ɔː': ['open mid back rounded', 'media posterior redondeada', 'media posterior redondeada', 'moyenne postérieure arrondie'],
	'ʊ': ['near close near back rounded', 'near close back rounded'],
	'uː': ['close back rounded', 'cerrada posterior redondeada', 'fermée postérieure arrondie'],
	'ə': ['mid central vowel', 'schwa', 'media central', 'moyenne centrale', 'central unrounded'],
	'ɝ': ['r colored', 'r colored', 'rhotacized'],
}
MANNER_EN = {
	'plosive': ['plosive', 'stop', 'oclusiva', 'oclusive', 'oclusiv'],
	'fricative': ['fricative', 'fricativa', 'fricativ'],
	'affricate': ['affricate', 'africada', 'affriquée', 'affricata'],
	'nasal': ['nasal', 'nasale'],
	'approximant': ['approximant', 'aproximante', 'approximante', 'aproximante'],
	'lateral': ['lateral'],
}
VOICED_PIDS = {'b', 'd', 'dʒ', 'v', 'ð', 'z', 'ʒ', 'g', 'm', 'n', 'ŋ', 'l', 'r', 'w', 'j'}
VOICELESS_WORDS = ['voiceless', 'sorda', 'sourde', 'sourd', 'stimmlos', 'surda']
VOICED_WORDS = ['voiced', 'sonora', 'sonoro', 'sonorizada', 'sonore', 'stimmhaft']


def classify(title):
	n = norm(re.sub(r'^File:', '', title))
	if not n.lower().endswith(AUDIO):
		return None
	for bad in [norm(b) for b in REJECT]:
		if bad in n:
			return None
	cands = []
	tokens = set(n.replace('.ogg', '').replace('.oga', '').replace('.wav', '').replace('.mp3', '').split())
	for pid, poss in POS.items():
		for pos in poss:
			if not all(w in tokens for w in pos.split()):
				continue
			# manner agreement
			manners = []
			if pid in {'p', 'b', 't', 'd', 'k', 'g'}:
				manners = MANNER_EN['plosive']
			elif pid in {'f', 'v', 'θ', 'ð', 's', 'z', 'ʃ', 'ʒ', 'h'}:
				manners = MANNER_EN['fricative']
			elif pid in {'tʃ', 'dʒ'}:
				manners = MANNER_EN['affricate']
			elif pid in {'m', 'n', 'ŋ'}:
				manners = MANNER_EN['nasal']
			elif pid in {'l'}:
				manners = MANNER_EN['lateral'] + MANNER_EN['approximant']
			elif pid in {'r', 'w', 'j'}:
				manners = MANNER_EN['approximant']
			elif pid in {'iː', 'ɪ', 'e', 'æ', 'ɑ', 'ʌ', 'ɔː', 'ʊ', 'uː', 'ə', 'ɝ'}:
				manners = None
			if manners is not None and not any(m in n for m in manners):
				break
			# voicing agreement
			if pid in VOICED_PIDS and any(w in n for w in VOICELESS_WORDS):
				break
			if pid not in VOICED_PIDS and any(w in n for w in VOICED_WORDS):
				break
			cands.append(pid)
			break
	return cands[0] if len(cands) == 1 else None


from collections import defaultdict
by_pid = defaultdict(list)
for t in members:
	pid = classify(t)
	if pid:
		by_pid[pid].append(t)

print('total matched:', sum(len(v) for v in by_pid.values()))
for pid in sorted(by_pid, key=lambda p: -len(by_pid[p])):
	print(f'{pid}: {len(by_pid[pid])}  e.g. {by_pid[pid][0]}')
json.dump(by_pid, open('/tmp/full-category-classified.json', 'w'), ensure_ascii=False)