# Expected outputs

These files are generated from `samples/genesis-reading-720p.m4v` by the local sidecar on the M1 Mac mini.

| File | What it is | How it was made |
| --- | --- | --- |
| `genesis-captions.json` | 13 Whisper segments with OPUS-MT English-to-Indonesian translations | `cd sidecar && uv run isocast-sidecar captions ../samples/genesis-reading-720p.m4v --work <SCRATCH_VOLUME>/Projects/isocast/genesis-run --out ../samples/expected/genesis-captions.json --target-lang id` |
| `genesis-verses.json` | Five clean verse lines with start times and Indonesian translations | Derived from the Vatican Genesis 1:1-5 text and the translated segments |
| `genesis-1-1-id.wav` | First Indonesian verse rendered by Chatterbox-TTS-Indonesian | `sidecar/scripts/render_chatterbox.py`, 4.08 s at 24 kHz mono, 31.1 s generation |
| `genesis-id-dub.wav` | Full five-verse Indonesian dub track, 63.40 s at 24 kHz mono | Same script; 219.9 s total CPU time including 48.2 s model load |

The caption sidecar's full Whisper + OPUS-MT run took 28.16 s for 73.5 s of source audio on the M1. The TTS run is too slow for live dubbing and is useful for offline/post-production tests.
