# Democratic Lingual — design record

## Purpose

Democratic Lingual holds open evaluations of open-weight language models for practical jobs. It has two tracks:

- `translation/` holds the Indonesian ⇄ English comparison. It covers local NMT, local LLMs, and hosted gateways, and records quality, latency, cost, token survival, licences, and deployability.
- `speech/` holds the open-weight text-to-speech comparison for [Sumba Bisa](https://github.com/bevry-vibes/sumba-bisa). It records audition clips, per-engine findings, the phoneme library, and the Higgs Audio v3 word decision.

The tracks keep their own constraints and methods. The shared purpose is evidence for model selection in the open.

## Relation to Democratic AI

[Democratic AI](https://democratic-ai.bevry.me) holds the model catalogue and the reciprocal tiers. It is the index, not the benchmark.

[Democratic AI DESIGN.md](https://github.com/bevry-vibes/democratic-ai/blob/main/DESIGN.md) defines evaluations as optional overlay reports. A report references model ids, records setup and measurements, and states a verdict. Reports can live downstream and link from the catalogue. The planned first report is `translation-id-en` from `translation/`; a speech report from `speech/` is planned in Phase 3 of the catalogue plan. No report implementation exists yet.

This repository does not hold catalogue records, tiers, or model pages. [STATUS.md](STATUS.md) records the shelved state and the resumption notes.

## Relation to Sumba Bisa

The speech track started as the voice-selection side of Sumba Bisa. Sumba Bisa keeps the app-side audio pipeline: dictionary word rendering, promotion into app assets, phoneme recording fetches, and credit files. The comparison detects quality; the app keeps its shipped artifacts.

The heavy speech toolchain lived outside both repositories in `~/.cache/sumba-tts/`. Small generation and player scripts from that toolchain are archived under `speech/toolchain/` so the comparisons remain reproducible after the source repository is archived. They keep their historical paths and need path changes before reuse. Model weights, virtual environments, and generated caches stay outside Git.

## Decisions (2026-12-29)

- Merge `translation-comparison-en-id` and `tts-comparison` into one project, `democratic-lingual`.
- Preserve the full Git history of both projects under `translation/` and `speech/`.
- Archive both former GitHub repositories after the merge lands.
- Keep the free/local production constraints. Hosted routes remain measurement options and do not become deployment candidates.
- Keep unmeasured models as unmeasured. Do not run new evaluations while the project is shelved.
- Shelve the project after the merge. Resume only at the owner's request.
