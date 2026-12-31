# Democratic Analysis

Open analysis, comparisons, and model trials for open-weight models for democratic AI. The [Democratic AI](https://democratic-ai.bevry.me) catalogue holds model records, coverage tables, and discovery. This repository holds the comparison evidence, trialled measurements, research, and verdicts.

## Tracks

- **Translation** — Indonesian ⇄ English (id ⇄ en) models, gateways, prompts, token-survival tests, and measurements. Start with [translation/README.md](translation/README.md) and [translation/docs/model-survey.md](translation/docs/model-survey.md).
- **Speech synthesis** — open-weight text-to-speech auditions for [Sumba Bisa](https://github.com/bevry-vibes/sumba-bisa), including the phoneme library and the Higgs Audio v3 word set. Start with [speech/README.md](speech/README.md) and [speech/FINDINGS.md](speech/FINDINGS.md).
- **Isocast model trials** — trials of speech recognition, speech synthesis, enhancement, talking-head, matting, tracking, and runtime candidates for [Isocast Bevry](https://github.com/bevry-vibes/isocast-bevry). Start with [isocast/README.md](isocast/README.md) and [isocast/model-trials.md](isocast/model-trials.md).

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
| [`isocast/`](isocast/) | isocast-bevry trial docs and research, [bevry-vibes/isocast-bevry-samples](https://github.com/bevry-vibes/isocast-bevry-samples), and the 2026-12-30/31 trial workspace | Model trial record, research, commons-licensed audit, trial scripts, fixtures, outputs, and Isocast sample fixtures; trial-document and samples histories preserved |

The repository was renamed from `democratic-lingual` to `democratic-analysis` on 2026-12-31 when the isocast trials, workspace, and sample fixtures merged in. The former translation and TTS comparison and samples repositories are archived or removed. Earlier local duplicates (translation-comparison-en-id, tts-comparison, isocast-bevry-samples, isocast-trials-2026-12-30) were removed.

## Status

Read [STATUS.md](STATUS.md) for track status, measured findings, hardware notes, and resumption steps.
