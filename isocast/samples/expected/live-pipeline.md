# Live pipeline evidence (M1 Mac mini, 2026-12-23)

> **Historical sidecar-era evidence.** Collected before the native speech migration. The Python sidecar, toggle JSON configs, HTTP stage panel, `isocast-sidecar` commands and `dub` media-file patching were removed on 2026-12-24; current runs use the native `isocast-speech` filters and dub audio bus described in [examples/speaker-stage/README.md](../../examples/speaker-stage/README.md).

These runs used `examples/speaker-stage/floating.toml` and `floating-toggles.json` with the debug engine unless a run says release. The sidecar command was `uv run isocast-sidecar stage ../examples/speaker-stage/floating-toggles.json --port 8789 --live --audio-target reading --work <work>`. The pipeline waited for `[live] ready` before recording started.

## Live captions and translation

From the live run log (Whisper server warm, OPUS-MT loaded once):

| Utterance | Duration | ASR | MT | English | Indonesian |
| --- | --- | --- | --- | --- | --- |
| `utt-00001.wav` | 6.00 s | 811 ms | 418 ms | Alright, and this is me moving around while I read | Baiklah, dan ini adalah saya bergerak sekitar sementara saya membaca |
| `utt-00002.wav` | 3.16 s | 667 ms | 178 ms | read the first chapter of Genesis. | baca pasal pertama Kejadian. |
| `utt-00003.wav` | 3.38 s | 653 ms | 182 ms | as a test of the audio functionality. | sebagai tes fungsionalitas audio. |
| `utt-00004.wav` | 0.94 s | 609 ms | 118 ms | So... | Jadi... |
| `utt-00005.wav` | 2.62 s | 621 ms | 163 ms | Let me just close the door. | Biar kututup pintunya. |
| `utt-00006.wav` | 6.00 s | 580 ms | 462 ms | in the background, so testing me moving far away, and then closer, I was doing. | di latar belakang, sehingga menguji saya bergerak jauh, dan kemudian lebih dekat, saya lakukan. |
| `utt-00007.wav` | 2.88 s | 512 ms | 223 ms | construction work that's why my shirt is dirty. | pekerjaan konstruksi itulah sebabnya bajuku kotor. |

The caption keys changed in the live setup text items within the same run (for example `en='Alright, and this is me moving around while I read'` / `id='Baiklah, dan ini adalah saya bergerak sekitar sementara saya membaca'` at 0.88 s into the poll). With 0.45 s of VAD silence, ASR of 0.5–0.8 s, and MT of 0.1–0.5 s, caption latency is about 1.2–1.8 s after each utterance.

Warm-up: `whisper-server` became healthy in 0.42–1.26 s; loading OPUS-MT took 4.2–7.0 s including PyTorch/Transformers initialization. The live panel is available immediately during warm-up.

## Live dubbing: replaces original dialogue

Toggles set before recording: `dubbing=on`, `dub_replaces_original=on`. The panel patched `reading` to muted and `dub` to unmuted; the live worker used the `reading` source tap before the mix, so captions and translations continued while the original was muted.

Generated dub files (48 kHz mono WAV from `say -v Damayanti`):

- `dub-00001.wav`, 5.40 s, say 1176 ms
- `dub-00002.wav`, 2.33 s, say 911 ms
- `dub-00003.wav`, 2.72 s, say 925 ms
- `dub-00004.wav`, 0.71 s, say 874 ms
- `dub-00005.wav`, 1.72 s, say 892 ms

Recorded program audio (13.0 s, RMS 0.122, peak 0.725) matched the generated Indonesian clips at normalized correlations 0.943 at 1.53 s, 0.928 at 3.90 s, 0.408 at 7.67 s, and 1.000 at 8.77 s. The best original-English correlation in sampled windows was 0.355 or lower (values −0.199, 0.355, −0.253). With this configuration the setup showed `reading muted=True`, `dub muted=False`.

## Live dubbing: additional audio track

With only `dubbing=on` (replace off), the setup showed `reading muted=False`, `dub muted=False`. Recorded program audio (12.0 s, RMS 0.122, peak 1.0) matched the original reading at normalized correlation 0.695 on an early window and matched generated dub clips at 0.915 at 1.67 s, 0.962 at 4.10 s, 0.472 at 7.90 s, and 0.984 at 8.97 s. Both dialogues were present in the program mix.

## Notes and limits

- The stock `speaker-sample-720p.m4v` fixture is near-silent (RMS 0.005; no speech). In a two-speaker live test, speaker B (reading sample) produced captions and dubs normally while speaker A produced no transcript from its silent audio. Patching speaker A's files to the reading sample before starting the live stage made both speaker tracks caption and dub correctly with one shared Whisper server and translator.
- Dubbing synthesis starts after ASR and translation complete, so live dub audio arrives roughly 2.5–3.5 s after the original utterance ends. It is usable for a preview and not lip-sync quality.
- `recording.iso.source_audio` locks its assigned source files during a recording. The floating and multi setups therefore do not map their live dub source into an ISO track; `dub.toml` remains the offline ISO routing example.
- OPUS-MT is the default live translator and loads once. The optional `--live-translator foundation` path calls the Apple Foundation Models helper per utterance; it is slower to wake and is not the default. The offline `translate --backend foundation` run remains the measured Foundation comparison (19.48 s for 13 segments).

## Release engine validation (final source)

With `/Users/balupton/.cargo/target/release/isocast` on 2026-12-23 and `floating.toml`, a 11 s recording ran with `stage --live --audio-target reading`, `dubbing=on`, and `dub_replaces_original=on`. Ready line: `whisper=1035ms translator=9083ms`. Log excerpt:

- `utt-00001.wav` dur=6.00 s, asr=515 ms, mt=455 ms: `Alright, and this is me moving around while I read` → `Baiklah, dan ini adalah saya bergerak sekitar sementara saya membaca`
- `utt-00002.wav` dur=3.16 s, asr=581 ms, mt=205 ms: `read the first chapter of Genesis.` → `baca pasal pertama Kejadian.`
- `utt-00003.wav` dur=3.38 s, asr=601 ms, mt=192 ms: `as a test of the audio functionality.` → `sebagai tes fungsionalitas audio.`
- `utt-00004.wav` dur=0.94 s, asr=536 ms, mt=132 ms: `So...` → `Jadi...`
- `utt-00005.wav` dur=2.62 s, asr=560 ms, mt=171 ms: `Let me just close the door.` → `Biar kututup pintunya.`

Generated clips `dub-00001.wav`–`dub-00005.wav` (48 kHz WAV, 5.4 s / 2.33 s / 2.72 s / 0.71 s / 1.72 s; say 1.41 s / 1.01 s / 1.03 s / 0.95 s / 0.96 s). Recorded program audio (11.0 s, RMS 0.122, peak 0.725) matched generated clips at normalized correlation 0.924 at 2.70 s, 0.453 at 4.93 s, 1.000 at 5.93 s, and 1.000 at 9.03 s (clip 1 overlapped the pre-recording period; original-English best correlation stayed at 0.219 or below). Caption keys changed live in the setup polling loop: first English/Indonesian pair at 0.31 s into recording, then further pairs at 1.15 s, 3.95 s, 5.07 s, and 8.16 s, with clearing in between.

## Persistent Apple Foundation translator (live)

`--live-translator foundation` now keeps one `foundation_translate_service.swift` process and `LanguageModelSession` warm instead of starting Swift per utterance. Debug run: `ready whisper=1478ms translator=3707ms` (includes a warm-up translation); three live utterances translated in 874 ms, 668 ms, and 782 ms with outputs "Baiklah, dan ini saya bergerak sambil membaca.", "Bab pertama Kejadian.", and "Sebagai pengujian fungsi audio.". Final release-engine run: `ready whisper=1245ms translator=3107ms`; utterances translated in 726 ms and 750 ms ("Baik, dan ini saya bergerak sambil membaca.", "Membaca bab pertama Kejadian."). This is cleaner than OPUS-MT but slower than its warm 0.1–0.5 s; OPUS-MT stays the default.

## Matte threshold refinement

`matte` now has a `threshold` field (default 0.5, sample setups 0.60) applied in the shader as `smoothstep(threshold - feather, threshold + feather, raw)`. Raising it from 0.5 removes low-confidence background haze but can cut hair/details; 0.68 caused visible holes on highlights in a live test, so 0.60 is used. A residual hair halo remains and is still an open matte-quality item.

## Optional Siri voice path (verified with English voice)

On this M1 `say-voice --list` showed English Siri voices (Catherine, Riya, Akash, etc.) and `say-voice --list --locale id` was empty, so no Indonesian Siri voice is installed. The new `--dub-engine siri` path was tested end-to-end with English target language and `--dub-voice catherine`: `[dub] dub-00001.wav engine=siri voice=catherine time=5016ms` (cold, including Swift startup and voice load) and `[dub] dub-00002.wav engine=siri voice=catherine time=1613ms`; both 48 kHz WAVs were patched into the live `dub` source while `reading` was muted. After installing an Indonesian Siri voice, `--dub-engine siri --dub-voice "indonesia 1"` (or its identifier) becomes available; otherwise `say -v Damayanti` remains the default.

## Apple Vision matte backend (rejected and removed)

The optional Apple Vision matte helper was rejected for poor quality and removed; see `sidecar/apple/README.md`. Realtime open-weight MODNet is the matte default.

## Open-weight ArboTTS live dubbing (default, 2026-12-23)

The live default changed from macOS `say` to the open-weight `--dub-engine arbo` path (ArboTTS Nina v3.0.0 female default, Omar v3.1.0 male for `--dub-voice omar`). The helper `sidecar/tts/arbotts_tts_service.py` keeps one ONNX Runtime session warm, mirrors the upstream 22.05 kHz synthesis path, resamples to 48 kHz WAV (320/147), and the sidecar pre-warms voices before `[live] ready`. A single dubbing worker queues clips and waits for the previous clip on the same dub source to finish (`clip + 50 ms`) before patching, so later utterances do not cut earlier translations off.

- Helper benchmark (M1): cached env load 255–831 ms, first synthesis 430–668 ms including espeak warm-up, following sentences 31–137 ms with occasional 405–453 ms outliers; fresh model download + SHA-256 check + load + synth about 2.3 s.
- Intelligibility (multilingual Whisper `ggml-small-q5_1` normalized transcript match on the five test sentences): Nina 4/5, Omar 2/5, macOS `say -v Damayanti` 2/5; Nina durations were shorter and closer to the source (4.60 s vs 5.40 s on the long sentence).
- First live run without pre-warm (`floating.toml`, 14 s): `asr=413–482 ms`, `mt=103–350 ms`, dubs 29–636 ms except the first dub at 1951 ms cold (helper load + espeak warm-up). Cold first-dub delay caused a later clip to cut an earlier one off (prefix correlation showed only 1.03 s of the 4.50 s first clip audible).
- Final live run (`floating.toml`, release engine, 15 s, `dubbing=on`, `dub_replaces_original=on`, `--audio-target reading`): ready `whisper=637ms translator=4614ms dub=arbo:nina`, warm `arbo` load 260 ms. Utterances: ASR 413–571 ms, MT 101–395 ms, ArboTTS synthesis 29–405 ms. All five full clips matched the recorded program audio (normalized correlation 0.980 at 0.73 s for the 4.62 s clip, 0.829 at 5.43 s for 1.68 s, 0.935 at 8.03 s for 2.32 s, 0.986 at 10.47 s for 0.75 s, 1.000 at 11.70 s for 1.47 s); original reading prefixes correlated at 0.068 (4 s) and 0.065 (8 s). 450 frames per file, 0 dropped frames, 0 audio dropouts, 0 orphans.
- Multi-speaker live run (`multi.toml`, release engine, 16 s, both sources on the reading fixture, `multi-toggles.json` with `dub_voice nina`/Speaker A and `omar`/Speaker B): ready `whisper=830ms translator=4542ms speakers=2`; warm loads Nina 270 ms, Omar 1712 ms (first download of Omar included). Both speakers published English/Indonesian captions and generated separate dub clips (`speaker-a-*.wav` Nina, `speaker-b-*.wav` Omar; warm synthesis 28–428 ms). Pacing waits of 235–3093 ms were logged while clips queued on the same source; 480 frames per file, 0 dropped frames, 0 audio dropouts, 0 orphans. With both speakers reading the same audio at once the program mix peaked at 1.0.


## Active speaker emphasis (multi-speaker, 2026-12-23)

`multi.toml` adds a disabled `dim` color-correction filter to each speaker and ring source and `multi-toggles.json` adds `active_speaker_focus` plus `active_speakers`. While the live pipeline hears speech on one source's tap, higher RMS with 1.5× lead hysteresis and 0.15 s confirmation promotes that speaker; StageController enables `dim` (brightness −0.18, saturation −0.55, opacity 0.72) on the other speaker's circle and ring and logs `[active] speaker=...`.

- Stock `multi.toml` (Speaker B reading, Speaker A near-silent) with release engine and `multi-toggles.json`: logged `[active] speaker=Speaker B`; `samples/expected/multi-active-b.jpg` shows Speaker B bright with A dimmed. Toggling `active_speaker_focus` off restored both speakers (captured in the test), toggling it back on dimmed A again; 330 frames per file, 0 drops, 0 audio dropouts.
- Swapped temp setup (Speaker A reading, Speaker B near-silent): logged `[active] speaker=Speaker A`; `samples/expected/multi-active-a.jpg` shows the mirror image; 240 frames per file, 0 drops, 0 audio dropouts.
- Two temp audio-only sources with speech on A for 4 s then B for 4 s: one run logged `[active] speaker=Speaker A`, then `[active] speaker=Speaker B`, then `[active] speaker=none` on shutdown.
- No shared-mic diarization: each speaker needs a separate audio source tap.


## Interim (partial) captions (2026-12-23)

While VAD speech is still in progress, `LiveAudioTap` writes a raw 48 kHz mono clip every `--partial-interval` seconds (default 0.9 s, starting after 0.9 s of speech; 0 disables). `LiveCaptioner`/`LiveMultiCaptioner` prioritize finalized utterances, otherwise process only the newest partial clip (48k→16k `afconvert`, warm Whisper, OPUS-MT) and discard late results via a per-track publish sequence number. The caption loop runs non-blocking so partials and clear timers are serviced between utterances.

Release run (`floating.toml`, 12 s, `--audio-target reading`, dubbing off): ready `whisper=1051ms translator=4665ms dub=arbo:nina`. Log excerpt:

- `utt-00001`: ASR 457 ms, MT 306 ms — `Alright, and this is me moving around while I read` → `Baiklah, dan ini adalah saya bergerak sekitar sementara saya membaca`
- `partial dur=1.82s asr=446ms mt=118ms`: `Read the first chapter.` → `Baca bab pertama.`
- `partial dur=2.72s asr=466ms mt=184ms`: `Read the first chapter of Genesis.` → `Bacalah pasal pertama buku Kejadian.`
- `utt-00002`: `read the first chapter of Genesis.` → `baca pasal pertama Kejadian.`
- `partial dur=0.96s` `as a 10.`; `dur=1.86s` `as a test of the order.`; `dur=2.76s` `as a test of the audio function.` → finals `as a test of the audio functionality.` → `sebagai tes fungsionalitas audio.`
- `partial dur=1.00s` `Let me just close.` → `Biar aku tutup dulu.`; `dur=1.98s` `Let me just close the-` → `Biar aku tutup...`; final `Let me just close the door.` → `Biar kututup pintunya.`
- Counts: 9 partials, 5 finals, 0 failures; partial ASR 426–466 ms, partial MT 99–184 ms; final ASR 414–480 ms, final MT 108–173 ms; 360 frames per file, 0 dropped frames, 0 audio dropouts, 0 leftover partial files, 0 orphans. `samples/expected/floating-partial.jpg` shows the interim caption on screen at 2.6 s into the recording.

Multi-speaker run (9 s, both sources on the reading fixture, `multi-toggles.json`): 7 partials and 8 finalized utterances across Speakers A and B, 0 failures, 0 leftover partial files, 0 orphans; `[active] speaker=Speaker A` then `none` on shutdown. Partials are best-effort in multi-speaker mode when both speakers talk at once.


## Shared-microphone live diarization (ECAPA) and Trelis Tiron (2026-12-23)

`examples/speaker-stage/shared-mic.toml` + `shared-mic-toggles.json` run one audio-only `shared-mic` source (48 kHz synthetic two-voice conversation `samples/shared-mic-conversation.wav`, ArboTTS Nina/Omar voices) beside two floating circle sources. `LiveSharedMicCaptioner` embeds each VAD utterance with SpeechBrain ECAPA-VoxCeleb (Apache-2.0) and clusters normalized embeddings online (threshold 0.45); speaker slots are assigned in first-heard order. The Trelis Tiron harness (Apache-2.0, pinned git commit) is installed in the sidecar for batch diarization via `isocast-sidecar diarize`.

Release runs on the M1 Mac mini:

- 15 s live shared-mic run (`shared-mic.toml`, `dub_replaces_original=on`, `dubbing=on`, `shared-mic-toggles.json`, release engine): `[live] ready whisper=1247ms translator=6785ms speakers=2 diarizer=ecapa load=637ms threshold=0.45`; warm speaker embeddings 27–146 ms per utterance; ASR 784–965 ms; MT 226–364 ms; ArboTTS 80–139 ms per clip. Voice A (Omar slot heard first) matched its own slot at similarity 0.61–0.87 across turns; Voice B (Nina slot) matched at 0.70–0.90; every caption routed to the correct speaker keys (`caption.a.*` / `caption.b.*`), active speaker moved A→B→A→B→A→B→A→B, dubs went to `dub-a` (Nina) and `dub-b` (Omar) via the pacing worker, and the run ended with `[active] speaker=none` and both caption sets cleared. Program recording: 450 frames for 15.0 s, 0 dropped frames, 0 audio dropouts. Screenshots `samples/expected/shared-mic-a.jpg` and `shared-mic-b.jpg`.
- 17 s live shared-mic run (same setup, earlier fixture variant): 510 frames, 0 dropped frames, 0 audio dropouts; recorded program audio (shared-mic original muted by replace mode) matched generated dub clips at normalized correlation 0.886 at 2.47 s, 0.903 at 5.13 s, 0.980 at 8.17 s, 0.978 at 11.00 s, and 0.816 at 13.93 s (full clips; a sixth clip started near the end).
- Trelis Tiron batch run (`isocast-sidecar diarize ... --device mps --dtype auto --ecapa-device cpu --language en`, default constrained decoding, 15.79 s two-voice mix): model load 36.0 s, transcribe 36.5 s (0.43× realtime), 2 speakers and 7 segments with correct alternating attribution (`[2.85-4.13] SPEAKER_01: Thanks for having me.`, `[4.53-5.81] SPEAKER_01: It is great to be here.`, `[6.33-9.13] SPEAKER_00: Today we are testing ... microphone ...`, `[9.69-12.49] SPEAKER_01: Yes, and the ... should follow each speaker.`, `[13.05-15.77] SPEAKER_00: Let us see if the ...`). Too slow for per-utterance live use on this M1, so live uses ECAPA online clustering and Tiron is the batch/comparison command.
- Trelis model card review: `streaming-multispeaker-transcription-1` (4.08 GB + 47.8 MB FDDT, 9 languages no Indonesian, no local inference code published), `speaker-separation-1` (custom architecture, no runtime published, 9 languages no Indonesian), `streaming-transcription-1` (Qwen3-ASR includes Indonesian, future ASR candidate), `streaming-text-to-speech-1` (voice catalog lacks Indonesian). Details in `sidecar/trelis/README.md`.

## App scenes, Edit Transform, and sidecar defaults (2026-12-23)

The `Isocast (Bevry).app` scene editor now exposes effects and subtitles in Transform → Edit Transform…. The Effects section lists the selected item's video source (or nested scene) filters with schema-built forms, turns effects on or off, adds any video filter kind (Speaker Stage effects first), reorders, removes, and resets them. `SpectrumFilter.audio_source` now defaults to `"program"`, so adding an Audio spectrum effect starts valid. The Subtitles section adds, shows or hides, removes, and styles the edited scene's `caption.en` and `caption.id` text items; its text fields write the caption data keys immediately for preview or recording. Screenshots: `samples/expected/app-edit-transform-effects.jpg` and `samples/expected/app-edit-transform-subtitles.jpg`.

The sidecar now defaults to the installed `Isocast (Bevry).app/Contents/MacOS/isocast` CLI when `--isocast` and `ISOCAST_BIN` are omitted, so live captions and toggles reach the fork app's daemon and support folder rather than upstream Isocast. Stage subtitle toggles also apply visibility to every scene text item bound to the toggled caption data keys; derived keys come from the scenes in the toggle patch, with `--en-key`/`--id-key` as fallback.

Isolated debug daemon verification (`floating.toml` plus a patched `cam-on-screen` scene using the reading source and its own `caption.en`/`caption.id` items; `isocast-sidecar stage floating-toggles.json --isocast <debug isocast> --live --audio-target reading --port 8799`): ready `whisper=1489ms translator=14547ms dub=arbo:nina`; captions published `moving around while I read the first chapter of Genesis.` and `pindah - pindah sementara saya membaca pasal pertama buku Kejadian.`; `cam-live.png` (`samples/expected/app-cam-live-captions.jpg`) shows both lines on the new scene. Toggling `original_subtitles` off from the panel set `caption-en` visible false in `floating`, `full`, and `cam-on-screen`; toggling it on restored visibility in all three.

## Filters dialog, microphone subtitles filter, and scene audio (2026-12-24)

- The custom Edit Transform Effects and Subtitles sections were removed; all Speaker Stage effects use the standard source Filters dialog (Effect Filters for picture filters, Audio Filters for sound). Offscreen UI checks on the debug build confirmed the Face crop fields (Deadband, Detect frame rate, Face fraction, Hold, Mode dropdown showing Sitting (chill) / Standing (responsive) / Locked (still), Smoothing, Threshold), numeric typing into Deadband (0.03 to 0.05 persisted to the setup), and selecting Mode to Standing (responsive) persisted mode = standing.
- Face crop now centers horizontally on the midpoint of YuNet's eye landmarks, with the box center fallback. On the owner's angled camera frames this moves the target from the detection-box center (0.433 / 0.364 in a 600x600 crop) to the eye midpoint (0.502 / 0.444), keeping sideways faces centered. Modes: sitting (default; older follow loads here) scales time constants with movement so small movements take seconds, standing is responsive, locked holds the first crop.
- Spectrum now composites its radial bars over the input picture: a test-pattern source kept its colour bars under the ring, while a transparent colour source still shows bars only.
- Subtitles are a subtitles audio filter on a source (usually a microphone), with dropdowns for ASR engine (Whisper / Trelis), translation backend (OPUS-MT / Foundation), and source/target language. The app starts the local caption sidecar automatically for the first enabled subtitles filter, writes per-source keys caption.<source>.en / .id, and stops it when the filter is disabled or the app quits. An isolated debug-engine run with a media source and the same sidecar command (stage + empty config, --audio-target voice --en-key caption.voice.en --id-key caption.voice.id) became ready in 10 s (Whisper 1.29 s, OPUS-MT 8.36 s) and produced everyone welcome to the show. / semuanya selamat datang di pertunjukan.; the program snapshot drew both centered lines in dark boxes only on the scene showing that source (scene other stayed blank).
- Advanced Audio Properties now exposes Follow scene (audio.follow_scene). With follow-scene set on the reading/dubbing sources and an audio-only microphone item in Cam on Screen, program recordings on that scene hear only the microphone; reading/full-reading/dubbing audio is limited to the scenes where those sources are visible.
