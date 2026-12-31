# AGENTS.md

This project conforms to Bevry's skills.
Reference their remote URLs only — do not pull their contents into this file.
When a referenced skill applies with this project's tweaks, the local `<name>.md` file at this repo root references the remote URL and lists the tweaks underneath;
this process is documented in the upstream repo's [local tweaks pattern](https://github.com/bevry-vibes/skills#local-tweaks-pattern).

- https://github.com/bevry-vibes/skills/blob/main/policy.md — **applies.** Reciprocal agents only. The CI research agent must pass `agent-detect check-reciprocal` before it runs.
- https://github.com/bevry-vibes/skills/blob/main/secrets.md — **applies.** Secrets come only from their documented locations; never probe for them, print them, or commit them.
- https://github.com/bevry-vibes/skills/blob/main/author.md — **applies.** System git identity for author and committer; the co-author trailer comes from `agent-detect trailer co-author`; agent commits are never signed.
- https://github.com/bevry-vibes/skills/blob/main/commits.md — **applies.** Conventional Commits, one logical change per commit, 50-character target.
- https://github.com/bevry-vibes/skills/blob/main/plans.md — **applies when a plan is warranted.** Plans live in `.plans/` with a provenance companion.
- https://github.com/bevry-vibes/skills/blob/main/license.md — **applied at scaffold time.** RPL-1.5; `LICENSE.md` and the README licence segment come from bevry/base.
- https://github.com/bevry-vibes/skills/blob/main/conventions.md — **applied at scaffold time.** bevry/base configuration files; ASD-STE100 prose; International English; no width-driven wrapping.
- https://github.com/bevry-vibes/skills/blob/main/python.md — **applies to the archived Python toolchain scripts.**
- https://github.com/bevry-vibes/skills/blob/main/build.md — **not applied:** no desktop app.
- https://github.com/bevry-vibes/skills/blob/main/emdash.md — **not applied:** no CMS.
- https://github.com/bevry-vibes/skills/blob/main/powershell.md — **not applied:** macOS and Linux automation only.
- https://github.com/bevry-vibes/skills/blob/main/zig.md — **not applied:** no Zig code in this repository.
- https://github.com/bevry-vibes/skills/blob/main/zcode.md — **applies when the running agent is ZCode.**
- https://github.com/bevry-vibes/skills/blob/main/minimax.md — **applies when the running agent is a MiniMax model.**

## Project notes for agents

- This repository holds comparison evidence, trials, research, and verdicts in three tracks: `translation/`, `speech/`, and `trials/` (generic model trials organised by what is tested).
- `democratic-ai` holds the catalogue records and coverage tables. Evaluations are optional overlay reports, not catalogue records. Do not add model pages here. Consuming repositories (isocast-bevry, sumba-bisa) hold their specific implementations and refer here for trials.
- The translation track keeps its free/local production constraint. The speech track keeps its free, offline, Apple Silicon constraint. Hosted routes are measurement options only.
- Heavy toolchains stay outside the repository. The speech generation scripts are archived under `speech/toolchain/`; Python virtual environments and model weights stay in `~/.cache/sumba-tts/`. The trial workspace is under `trials/` with subject directories (speech recognition, text-to-speech, speech enhancement, speech-to-speech, translation, background removal, person tracking, talking-head); its heavy caches are ignored symlinks to `/Volumes/Kingstons/Cache/democratic-analysis-trials`.
- The translation and speech tracks are shelved as of 2026-12-29. Model trials continue under the Democratic AI sweep brief. Do not start evaluation work outside those requests.
- The former repositories `translation-comparison-en-id` and `tts-comparison` are archived. Their full history is in this repository, and `trials/` carries the filtered trial-document history and sample history.
