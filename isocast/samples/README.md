# Samples

These files are owner-provided test media for the Speaker Stage effects. The repository stores 720p H.264/AAC proxies for the two long videos so they stay below GitHub's 100 MB file limit. The full-resolution originals are copied locally into `samples/originals/` (ignored by Git) because public forks cannot upload new Git LFS objects.

| File | Kind | Duration | Picture | Audio | Size | SHA-256 |
| --- | --- | ---: | --- | --- | ---: | --- |
| `speaker-sample-720p.m4v` | Committed proxy of `speaker-sample.mp4` | 35.368 s | 1280×720 H.264 | AAC mono, 48 kHz, 128 kb/s | 33,163,313 B | `200db71ae9751f68f9112f2a065b4035be04e19258c9637f0deb143a8cb91766` |
| `genesis-reading-720p.m4v` | Committed proxy of `genesis-reading.mp4` | ~73.5 s | 1280×720 H.264 | AAC mono, 48 kHz | 68,741,289 B | `29aaa033b5d0a7f3bfa84ac0a16b9f019df72a3b8ed399f91ef4083d853024b4` |
| `avatar.jpeg` | Committed avatar | — | 581×581 JPEG | — | 399,301 B | `4075cd85606e349933241652230cd096237ae25853e4c14b687d3d05df007c65` |

## Original sources

| Original | Source path | Duration | Picture | Audio | Size | SHA-256 |
| --- | --- | ---: | --- | --- | ---: | --- |
| `samples/originals/speaker-sample.mp4` | `<SCRATCH_VOLUME>/2026-12-23 01-24-48.mp4` | 35.383 s | 2560×1440 HEVC, 30 Mbps | AAC mono | 134,951,936 B | `53a8bbe2e2fb0a6018741a8645963ab44439e011e63a846626bdce3bcfe9b106` |
| `samples/originals/genesis-reading.mp4` | `<SCRATCH_VOLUME>/2026-12-23 01-29-38.mp4` | 73.533 s | 2560×1440 HEVC, 30 Mbps | AAC mono | 278,235,524 B | `9ac1518fcfd43b5eee9530373c6b69b904ac3e634307b2c6aa37688d913e7cc5` |

The proxy transcode used `avconvert --preset PresetAppleM4V720pHD`. It keeps the timing and mono audio for speech tests.

## Use

- Use `speaker-sample-720p.m4v` for face auto-crop, human matting, circular audio spectrum, and multi-canvas layout tests.
- Use `genesis-reading-720p.m4v` with `genesis-1-1-to-5.txt` for transcription, translation, caption, and dubbing tests. The transcript comes from the Vatican website: https://www.vatican.va/archive/bible/genesis/documents/bible_genesis_en.html
- Use `avatar.jpeg` as the fallback avatar and as the avatar image inside the circular spectrum.

## Expected outputs

See [`expected/README.md`](expected/README.md) for the measured caption, translation, and Indonesian dubbing outputs made from the Genesis reading.

Do not edit the originals or the proxies. Copy a sample to a scratch path before any transformation.
