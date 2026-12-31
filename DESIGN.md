# Democratic Analysis — design record

## Purpose

Democratic Analysis holds open evaluations, trials, and analysis of open-weight models for practical jobs. It has three tracks:

- `translation/` holds the Indonesian ⇄ English comparison. It covers local NMT, local LLMs, and hosted gateways, and records quality, latency, cost, token survival, licences, and deployability.
- `speech/` holds the open-weight text-to-speech comparison for [Sumba Bisa](https://github.com/bevry-vibes/sumba-bisa). It records audition clips, per-engine findings, the phoneme library, and the Higgs Audio v3 word decision.
- `trials/` holds generic model trials, measurements, research, licence audit, workspace, and sample fixtures, organised by what is tested: `speech-recognition/`, `text-to-speech/`, `speech-enhancement/`, `speech-to-speech/`, `translation/`, `background-removal/`, `person-tracking/`, and `talking-head/`. The full dated evidence log is `trials/model-trials.md`.

The tracks keep their own constraints and methods. The shared purpose is evidence for model selection in the open.

## Relation to Democratic AI

[Democratic AI](https://democratic-ai.bevry.me) holds the model catalogue and the reciprocal tiers. It is discovery and index, not the benchmark. Democratic Analysis is the trials, testing, and analysis layer. Consuming repositories keep only their specific implementations and refer here for trial evidence.

[Democratic AI DESIGN.md](https://github.com/bevry-vibes/democratic-ai/blob/main/DESIGN.md) defines evaluations as optional overlay reports. A report references model ids, records setup and measurements, and states a verdict. Reports can live downstream and link from the catalogue. The planned first report is `translation-id-en` from `translation/`; a speech report from `speech/` is planned in Phase 3 of the catalogue plan. No report implementation exists yet.

This repository does not hold catalogue records, tiers, or model pages. [STATUS.md](STATUS.md) records the shelved state and the resumption notes.

## Relation to Sumba Bisa

The speech track started as the voice-selection side of Sumba Bisa. Sumba Bisa keeps the app-side audio pipeline: dictionary word rendering, promotion into app assets, phoneme recording fetches, and credit files. The comparison detects quality; the app keeps its shipped artifacts.

The heavy speech toolchain lived outside both repositories in `~/.cache/sumba-tts/`. Small generation and player scripts from that toolchain are archived under `speech/toolchain/` so the comparisons remain reproducible after the source repository is archived. They keep their historical paths and need path changes before reuse. Model weights, virtual environments, and generated caches stay outside Git. The trial workspace follows the same rule: `trials/` tracks subject scripts, cards, outputs, shared fixtures, licensing data, research, and samples, while its heavy caches (`trials/{caches,hf,models,repos,uv-cache,venv}`) are ignored symlinks to `/Volumes/Kingstons/Cache/democratic-analysis-trials`.

## Relation to consuming repositories

isocast-bevry and sumba-bisa hold their specific implementations, product documentation, and notices. This repository holds trial and analysis evidence they refer to. Trial documents and sample fixtures moved here on 2026-12-31 and are organised generically under `trials/`; consuming projects link here (isocast-bevry's ignored local `samples` symlink points at `trials/samples/`).

## Decisions (2026-12-29)

- Merge `translation-comparison-en-id` and `tts-comparison` into one project, `democratic-lingual`.
- Preserve the full Git history of both projects under `translation/` and `speech/`.
- Archive both former GitHub repositories after the merge lands.
- Keep the free/local production constraints. Hosted routes remain measurement options and do not become deployment candidates.
- Keep unmeasured models as unmeasured. Do not run new evaluations while the project is shelved.
- Shelve the translation and speech tracks after the merge. Resume only at the owner's request.

## Decisions (2026-12-31)

- Expand the project into `democratic-analysis` and rename the GitHub repository accordingly; it is the single home for democratic AI analysis, research, and trials.
- Merge `translation-comparison-en-id`, `tts-comparison`, `isocast-trials-2026-12-30`, and the trial-related docs, research, plans, and samples from `isocast-bevry` into this repository.
- Keep consuming repositories to their specific implementations; they refer to democratic-analysis for trial evidence.
- Preserve the translation and speech histories and merge the 18 isocast trial-document commits from isocast-bevry history; the trial workspace is imported under `trials/`.
- Keep heavy trial caches and virtual environments outside Git at `/Volumes/Kingstons/Cache/democratic-analysis-trials` (ignored symlinks under `trials/`); remove the old local paths.
- Merge the former `isocast-bevry-samples` companion repository (with its full Git history) into `trials/samples/`; nothing in the samples is private (images have metadata stripped), and size is handled by keeping every file below the GitHub 100 MB file limit with full-resolution originals external in `/Volumes/Kingstons/Cache/isocast-bevry/samples/originals` via ignored symlinks.
- Remove local `translation-comparison-en-id`, `tts-comparison`, `isocast-bevry-samples`, and `isocast-trials-2026-12-30`; keep the former GitHub repositories archived (bevry-archive for the comparison repos, archived private for isocast-bevry-samples).
- Reorganise the trial track from the consumer-named `isocast/` directory into `trials/`, with subject directories named after what is tested (speech recognition, text-to-speech, speech enhancement, speech-to-speech, translation, background removal, person tracking, talking-head).
- Translation and speech remain shelved; model trials continue under the Democratic AI sweep brief.
