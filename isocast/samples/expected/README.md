# Expected outputs

> **Historical sidecar-era evidence.** These files were produced before the native speech migration; the `sidecar/` tree, `uv`, `isocast-sidecar` and toggle JSON files were removed on 2026-12-24. Commands below are kept as provenance and baselines, not current run instructions.

These files are generated from `samples/genesis-reading-720p.m4v` by the local sidecar on the M1 Mac mini.

| File | What it is | How it was made |
| --- | --- | --- |
| `genesis-captions.json` | 13 Whisper segments with OPUS-MT English-to-Indonesian translations | `cd sidecar && uv run isocast-sidecar captions ../samples/genesis-reading-720p.m4v --work <SCRATCH_VOLUME>/Projects/isocast/genesis-run --out ../samples/expected/genesis-captions.json --target-lang id` |
| `genesis-verses.json` | Five clean verse lines with start times and Indonesian translations | Derived from the Vatican Genesis 1:1-5 text and the translated segments |
| `genesis-1-1-id.wav` | First Indonesian verse rendered by Chatterbox-TTS-Indonesian | `sidecar/scripts/render_chatterbox.py`, 4.08 s at 24 kHz mono, 31.1 s generation |
| `genesis-id-dub.wav` | Full five-verse Indonesian dub track, 63.40 s at 24 kHz mono | Same script; 219.9 s total CPU time including 48.2 s model load |
| `genesis-id-dub-48k.wav` | 48 kHz playback copy of the full dub track used by `floating.toml` and `multi.toml` | `afconvert -f WAVE -d LEI16@48000 samples/expected/genesis-id-dub.wav samples/expected/genesis-id-dub-48k.wav` |
| `genesis-1-1-id-48k.wav` | 48 kHz playback copy of the first verse dub clip | Same conversion from `genesis-1-1-id.wav` |
| `live-pipeline.md` | Measured live captions, translation, live dubbing, additional-track, and multi-speaker live evidence | Runs with `isocast-sidecar stage ... --live` and `isocast listen`; see the file |
| `genesis-foundation-captions.json` | Same 13 segments translated by on-device Apple Foundation Models | `cd sidecar && uv run isocast-sidecar translate ../samples/expected/genesis-captions.json --out ../samples/expected/genesis-foundation-captions.json --backend foundation --work <SCRATCH_VOLUME>/Projects/isocast/experiments/apple/work`; 19.48 s total |
| `floating-face.jpg` | Release frame of the single floating face circle with original background and spectrum ring | `examples/speaker-stage/floating.toml`, `isocast frame --width 1280` |
| `floating-avatar.jpg` | Avatar fallback covering the floating circle when the face is lost | Same scene with a 0.95 face threshold |
| `floating-full-matte.jpg` | `full` scene combining MODNet background removal with aspect-preserving face crop/zoom | `floating.toml` `full` scene, release engine, both toggles on |
| `floating-full-matte-wide.jpg` | `full` scene with MODNet background removal only (face crop toggled off) | Same setup, `face_crop` toggled off |
| `floating-partial.jpg` | Interim caption visible while the speaker is still talking (`Read the first chapter.` / `Baca bab pertama.`) | Release engine, live sidecar with default 0.9 s partial interval, captured 2.6 s into a 12 s recording |
| `multi.jpg` | Two-speaker floating circle stage with two rings and four caption items | `examples/speaker-stage/multi.toml`, release engine, `isocast frame --width 1280` |
| `multi-avatar-b.jpg` | Speaker B showing its avatar fallback while speaker A keeps its face circle | Same setup with only speaker B's face threshold raised to 0.95 |
| `multi-active-b.jpg` | Active-speaker emphasis: Speaker B speaking at full color while Speaker A is dimmed | Live sidecar run on stock `multi.toml` (Speaker B reading, A silent), release engine |
| `multi-full.jpg` | Two-speaker `multi-full` scene: both speakers as frame-aligned MODNet cutouts in 16:9 cells with both caption pairs | Final fork app engine, `multi.toml` `scene multi-full --cut`, `isocast frame --width 1280` (9 s run, 270 frames/file, 0 drops) |
| `multi-full-off.jpg` | Same `multi-full` scene after toggling `background_removal` off: full rectangular frames over the background, no distortion | Live sidecar toggle while recording the 9 s run (270 frames/file, 0 drops) |
| `shared-mic-a.jpg` | Shared-microphone live stage: frame-slot A caption and speaker active while B is dimmed (`Each caption should match its speaker.`) | Release engine, `shared-mic.toml` + `shared-mic-toggles.json` live sidecar with ECAPA diarization |
| `shared-mic-b.jpg` | Shared-microphone live stage one turn later: slot B active with `Hello everyone, welcome to the show.` while A is cleared | Same 15 s run; see `samples/expected/live-pipeline.md` |
| `multi-active-a.jpg` | Active-speaker emphasis mirrored: Speaker A speaking at full color, Speaker B dimmed | Temp `multi.toml` copy with Speaker A on the reading fixture, live sidecar, release engine |
| `app-edit-transform-effects.jpg` | Edit Transform with the Effects section: Spectrum selected with its schema-built settings, Face crop listed, Add effect, and Effect order | Offscreen `isocast-ui --snapshot` against an isolated debug daemon: `--state scene:main --state select:camera-inset --state effect:add:spectrum --state effect:add:face_crop --state wait:500 --state transform-filter:spectrum --state transform --state wait:300` |
| `app-edit-transform-subtitles.jpg` | Edit Transform with the Subtitles section: English and Indonesian subtitle items shown on the scene, caption text fields populated from the data keys, and size, text color, and background controls | Offscreen `isocast-ui --snapshot` against an isolated debug daemon with `caption:en:on`, `caption:id:on`, and `caption-set` states |
| `app-cam-live-captions.jpg` | Live English and Indonesian captions on a `cam-on-screen` scene with the scene's own `caption.en` and `caption.id` items | Isolated debug daemon, `floating.toml` plus a `cam-on-screen` scene, `isocast-sidecar stage floating-toggles.json --live --audio-target reading`; see `live-pipeline.md` |

The caption sidecar's full Whisper + OPUS-MT run took 28.16 s for 73.5 s of source audio on the M1. Live dubbing now defaults to open-weight ArboTTS (Nina/Omar): warm synthesis 29–405 ms per clip in the 15 s live run, versus 0.9–1.8 s for macOS `say`. The optional Foundation translator took 19.48 s for the same 13 segments and gave cleaner verse text; see `sidecar/apple/README.md`. The TTS run is too slow for live dubbing and is useful for offline/post-production tests.

Default full-scene MODNet release run on 2026-12-23 (final fork build, 320×192 capture, threshold 0.60, frame-aligned matte): 9.0 s, 270 frames per file, 0 dropped frames, 0 audio dropouts; daemon ~26% CPU / 203 MB RSS, ONNX Runtime helper ~366% CPU / 142 MB RSS. Multi-full 9 s run: 270 frames/file, 0 drops, 0 audio dropouts, daemon ~63% CPU / 258 MB RSS, each helper ~210–228% CPU / 139–142 MB RSS. The rejected Apple Vision matte backend, helper, benchmark, and comparison frames were removed; only open-weight MODNet (default) and legacy PP-HumanSeg remain.

`samples/expected/trelis-tts-sample.wav` is the 2.40 s 48 kHz Trelis streaming-text-to-speech-1 English sample (`Hello everyone, welcome to the show.`, voice `en-us-female`). `samples/expected/dodo-matte-comparison.jpg` shows dodo MicroMatte-v3 raw alpha plus RGB Fast Guided Filter on the three Genesis frames; soft wall/hair halo remained (see `docs/model-trials.md`).

`samples/shared-mic-conversation.wav` is the 48 kHz mono synthetic two-speaker fixture (ArboTTS Nina/Omar voices, ~14.5 s) used by `examples/speaker-stage/shared-mic.toml` and the Trelis Tiron diarization check.

The live dubbing default is open-weight ArboTTS (`--dub-engine arbo`, Apache-2.0 Nina v3.0.0 female and Omar v3.1.0 male ONNX weights): a 15 s release run produced five full clips matched at 0.829–1.000 correlation with 450 frames/file and 0 drops, and a 16 s multi-speaker run captioned and dubbed both speakers in Nina/Omar voices with 480 frames/file and 0 drops. macOS `say` (`--dub-engine say`) and the optional Siri path (`--dub-engine siri`, verified with English `catherine`, 5.0 s cold / 1.6 s warm) remain comparisons; no Indonesian Siri voice is installed. See `samples/expected/live-pipeline.md` and `sidecar/tts/README.md`.

A clean release run of `multi.toml` on 2026-12-23 recorded 12.0 s: 360 frames per file for both ISO files and the program, 0 dropped frames, 0 audio dropouts, about 39–43% of one CPU core, and about 208–218 MB resident memory on the final release build.
