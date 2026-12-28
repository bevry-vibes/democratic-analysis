# Archived speech toolchain

These scripts generated the audition clips, phoneme library, and player sections in `../auditions/`. They lived outside the repositories in `~/.cache/sumba-tts/` during the project. They are copied here on 2026-12-29 so the evidence stays with the comparison.

| Script | Purpose |
| --- | --- |
| `guarded.sh` | Memory guard for 16 GB Mac jobs: wait until enough memory is free. |
| `render_higgs_words.py` | Render the 194 Sumba Bisa words with Higgs Audio v3 default voice. |
| `render_higgs_clones.py` | Render Higgs accent clones from macOS Samantha and Daniel references. |
| `extract_sandwich.py` | Extract isolated consonant takes from bundled recordings. |
| `build_library.py` | Rebuild and extend the phoneme library manifest. |
| `classify_full_category.py` | Classify Wikimedia Commons phonetic samples by descriptor. |
| `download_classified.py` | Download the classified Commons alternates. |
| `vet_alternates.py` | Find and vet Commons alternates for each phoneme. |
| `build_section11.py` | Generate the phoneme library section of the audition player. |
| `build_section12.py` | Generate the Higgs word A/B section of the audition player. |
| `restructure_player.py` | Restructure the audition player into the A–E sections. |
| `serve-auditions.ts` | Serve the audition player on local port 2476. |
| `curl-download.sh` | Curl download helper for Piper voice files. |

The scripts keep their original absolute paths. Several refer to an earlier checkout root or to `/tmp` intermediate files. Change those paths before reuse.

The clean-breath script `../scripts/trim_breaths.py` is already part of the speech track. Virtual environments, model weights, downloaded Commons files, and the external Breeze C++ checkout stay in `~/.cache/sumba-tts/` and are not part of this repository. Sumba Bisa keeps its app-side scripts: `scripts/generate-word-audio.ts`, `scripts/promote-word-audio.ts`, and `scripts/fetch-phoneme-audio.ts`.
