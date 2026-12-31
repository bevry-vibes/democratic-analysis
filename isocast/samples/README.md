# Isocast Bevry samples

Sample fixtures and expected outputs for [bevry-vibes/isocast-bevry](https://github.com/bevry-vibes/isocast-bevry). They moved here from the former `bevry-vibes/isocast-bevry-samples` companion repository on 2026-12-31, preserving its full Git history (29 commits). Nothing here is private: sample images already had EXIF, XMP, IPTC, GPS, ICC and embedded metadata stripped, and the split existed only because of repository size.

All committed files stay below GitHub's 100 MB file limit; the largest is the 68.7 MB Genesis proxy. The two long videos are 720p H.264/AAC proxies. Full-resolution originals stay outside Git and are reached through ignored local symlinks under `originals/`.

| File | Kind | Duration | Picture | Audio | Size | SHA-256 |
| --- | --- | ---: | --- | --- | ---: | --- |
| `speaker-sample-720p.m4v` | Committed proxy of `speaker-sample.mp4` | 35.368 s | 1280×720 H.264 | AAC mono, 48 kHz, 128 kb/s | 33,163,313 B | `200db71ae9751f68f9112f2a065b4035be04e19258c9637f0deb143a8cb91766` |
| `genesis-reading-720p.m4v` | Committed proxy of `genesis-reading.mp4` | ~73.5 s | 1280×720 H.264 | AAC mono, 48 kHz | 68,741,289 B | `29aaa033b5d0a7f3bfa84ac0a16b9f019df72a3b8ed399f91ef4083d853024b4` |
| `avatar.jpeg` | Committed avatar | — | 571×571 JPEG (metadata stripped) | — | 359,624 B | `8eb175baef882092b89c4389683e968b76eec2cf404fdade8bc215b363cf54e5` |

## Full-resolution originals

The full-resolution originals are not committed. They live in the external cache and are linked into the ignored `originals/` directory:

```text
originals/
  speaker-sample.mp4 -> /Volumes/Kingstons/Cache/isocast-bevry/samples/originals/speaker-sample.mp4
  genesis-reading.mp4 -> /Volumes/Kingstons/Cache/isocast-bevry/samples/originals/genesis-reading.mp4
```

| Original | Source recording | Duration | Picture | Audio | Size | SHA-256 |
| --- | --- | ---: | --- | --- | ---: | --- |
| `originals/speaker-sample.mp4` | `2026-12-23 01-24-48.mp4` | 35.383 s | 2560×1440 HEVC, 30 Mbps | AAC mono | 134,951,936 B | `53a8bbe2e2fb0a6018741a8645963ab44439e011e63a846626bdce3bcfe9b106` |
| `originals/genesis-reading.mp4` | `2026-12-23 01-29-38.mp4` | 73.533 s | 2560×1440 HEVC, 30 Mbps | AAC mono | 278,235,524 B | `9ac1518fcfd43b5eee9530373c6b69b904ac3e634307b2c6aa37688d913e7cc5` |

The proxy transcode used `avconvert --preset PresetAppleM4V720pHD`. It keeps the timing and mono audio for speech tests.

## Use from isocast-bevry

`isocast-bevry` ignores its local `samples` path and links it to this directory:

```sh
cd ../isocast-bevry
ln -s ../democratic-analysis/isocast/samples samples
```

Local builds, examples, and tests that reference `samples/...` resolve through that symlink; fresh clones of either repository work without the fixtures for building the app and engine. The `originals/` directory here is ignored.

- Use `speaker-sample-720p.m4v` for face auto-crop, human matting, circular audio spectrum, and multi-canvas layout tests.
- Use `genesis-reading-720p.m4v` with `genesis-1-1-to-5.txt` for transcription, translation, caption, and dubbing tests. The transcript comes from the Vatican website: https://www.vatican.va/archive/bible/genesis/documents/bible_genesis_en.html
- Use `avatar.jpeg` as the fallback avatar and as the avatar image inside the circular spectrum.

## Expected outputs

See [`expected/README.md`](expected/README.md) for the measured caption, translation, Indonesian dubbing, effects, and trial outputs made from the Genesis reading.

## Licensing

Fork-provided samples and generated outputs are covered by the main repository's fork-content terms (RPL-1.5); third-party source text and model outputs retain their own terms. See the main repository's `LICENSE.md` and `docs/fork-differences.md`.

Do not edit the originals or the proxies. Copy a sample to a scratch path before any transformation.
