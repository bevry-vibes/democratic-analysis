# Isocast model trials

Model trial evidence for [Bevry's Isocast fork](https://github.com/bevry-vibes/isocast-bevry), moved here from isocast-bevry on 2026-12-31. isocast-bevry keeps the implementations and links here for trial evidence.

- [`model-trials.md`](model-trials.md) — measured trials, decisions, and integration outcomes, through 2026-12-31.
- [`research/`](research/) — OBS real-time effects research and the Isocast-first proposal (2026-12-15 and 2026-12-22; licence correction 2026-12-29).
- [`commons-licensed-audit.json`](commons-licensed-audit.json) — 2026-12-30 commons-licensed audit of the Democratic AI catalogue and prior ruled-out models.
- [`samples/`](samples/) — trial samples split out of the companion fixture repository: `dodo-matte-comparison.jpg`, `trelis-tts-sample.wav`, and `trelis-tts2-sample.wav`.
- [`trials/`](trials/) — the 2026-12-30/31 trial workspace: scripts, fixtures, outputs, model cards, licence texts, HF metadata, and the script-generated audit.

Heavy working caches are not committed: `trials/{caches,hf,models,repos,uv-cache,venv}` are ignored symlinks to `/Volumes/Scratchpad/democratic-analysis-trials`. The scripts use `/Users/balupton/Projects/vibes/democratic-analysis/isocast/trials` as their trial root.

Provenance: the trial record, research, and audit came from isocast-bevry's history (18 filtered commits merged with `--allow-unrelated-histories`); the trial workspace and samples were imported in a separate commit.
