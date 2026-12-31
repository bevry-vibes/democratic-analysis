# Democratic Analysis

Open analysis, comparisons, and model trials for open-weight models for democratic AI. The [Democratic AI](https://democratic-ai.bevry.me) catalogue holds model records, coverage tables, and discovery. This repository holds the comparison evidence, trialled measurements, research, and verdicts.

## Tracks

- **Translation** — Indonesian ⇄ English (id ⇄ en) models, gateways, prompts, token-survival tests, and measurements. Start with [translation/README.md](translation/README.md) and [translation/docs/model-survey.md](translation/docs/model-survey.md).
- **Speech synthesis** — open-weight text-to-speech auditions for [Sumba Bisa](https://github.com/bevry-vibes/sumba-bisa), including the phoneme library and the Higgs Audio v3 word set. Start with [speech/README.md](speech/README.md) and [speech/FINDINGS.md](speech/FINDINGS.md).
- **Model trials** — generic model trials organised by what is tested: speech recognition, text-to-speech, speech enhancement, speech-to-speech, translation, background removal, person tracking, and talking-head. Start with [trials/README.md](trials/README.md) and [trials/model-trials.md](trials/model-trials.md).

## Roles

- **democratic-ai** is discovery and index: the model catalogue, reciprocal tiers, and journal.
- **democratic-analysis** (this repository) is trials, testing, and analysis: comparison evidence, measured trials, research, plans, and verdicts.
- **Consuming repositories** — such as isocast-bevry and sumba-bisa — hold their specific implementations and refer here for trial evidence.

## Provenance

The tracks preserve the history of the projects merged into this repository:

| Directory | Former project | Contents |
| --- | --- | --- |
| [`translation/`](translation/) | [bevry-archive/translation-comparison-en-id](https://github.com/bevry-archive/translation-comparison-en-id) | Survey, Deno harness, results, results-site source, decision log; full Git history preserved |
| [`speech/`](speech/) | [bevry-archive/tts-comparison](https://github.com/bevry-archive/tts-comparison) | Audition player, findings, Sumba Bisa coverage, archived toolchain scripts; full Git history preserved |
| [`trials/`](trials/) | trial docs, research, and samples from isocast-bevry, the former `bevry-vibes/isocast-bevry-samples` repository, and the 2026-12-30/31 trial workspace | Model trial record, subject directories (speech recognition, text-to-speech, speech enhancement, speech-to-speech, translation, background removal, person tracking, talking-head), shared fixtures, commons-licensing audit, research, and sample fixtures; trial-document and samples histories preserved |

The repository was renamed from `democratic-lingual` to `democratic-analysis` on 2026-12-31 when the model trials, workspace, and sample fixtures merged in. The trials track is generic and organised by what is tested (`trials/`, formerly the consumer-named `isocast/` directory). The former translation and TTS comparison and samples repositories are archived or removed. Earlier local duplicates (translation-comparison-en-id, tts-comparison, isocast-bevry-samples, isocast-trials-2026-12-30) were removed.

## Status

Read [STATUS.md](STATUS.md) for track status, measured findings, hardware notes, and resumption steps.
