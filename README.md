# Democratic Lingual

Open evaluations of open-weight language models for two jobs:

- **Translation** — Indonesian ⇄ English (`id ⇄ en`) models, gateways, prompts, token-survival tests, and measurements. Start with [translation/README.md](translation/README.md) and [translation/docs/model-survey.md](translation/docs/model-survey.md).
- **Speech synthesis** — open-weight text-to-speech auditions for [Sumba Bisa](https://github.com/bevry-vibes/sumba-bisa), including the phoneme library and the Higgs Audio v3 word set. Start with [speech/README.md](speech/README.md) and [speech/FINDINGS.md](speech/FINDINGS.md).

The [Democratic AI](https://democratic-ai.bevry.me) catalogue holds model records and coverage tables. This project holds the comparison evidence and verdicts. Evaluations are downstream overlay reports in the catalogue design.

## Provenance

The project merges two archived repositories and preserves their full Git histories in subdirectories:

| Directory | Former repository | Contents |
| --- | --- | --- |
| [`translation/`](translation/) | [`bevry-vibes/translation-comparison-en-id`](https://github.com/bevry-vibes/translation-comparison-en-id) | Survey, Deno harness, results, results-site source, decision log |
| [`speech/`](speech/) | [`bevry-vibes/tts-comparison`](https://github.com/bevry-vibes/tts-comparison) | Audition player, findings, Sumba Bisa coverage, archived toolchain scripts |

## Status

Shelved on 2026-12-29. The source repositories are archived. The coverage tables remain aligned with the Democratic AI catalogue. Read [STATUS.md](STATUS.md) for the track status, hosted-evaluation findings, hardware notes, and resumption steps.
