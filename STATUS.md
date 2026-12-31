# Track status and resumption notes

Translation and speech were shelved on 2026-12-29. The model trials moved here on 2026-12-31, organised by what is tested, and continue under the Democratic AI sweep brief; do not start other evaluation work without an owner request.

## Where each track stands

### Translation (`translation/`)

- The survey covers all eleven `task:translation` roots in the Democratic AI catalogue. Nine are in the Indonesian id-en set; two are out of scope: versorMT-EU10 covers ten EU languages and has no Indonesian, and Ampixa's gated nepa-newa-tamang-translator is a Nepali ⇄ Newari/Tamang speech assistant.
- Six roots are measured on `testset-v2`: NLLB-200 distilled 600M and 1.3B, SeamlessM4T v2 large, both OPUS-MT directions, and MADLAD-400-3B.
- Three roots are unmeasured because they do not fit the 16 GB machine: NLLB-200 3.3B, MADLAD-400 10B, and Hy-MT3-30B-A3B.
- The current recommendation is hosted `deepseek-flash` for production, with the caveats in [`translation/docs/recommendation.json`](translation/docs/recommendation.json). The classic NMT tier does not change the ranking.
- Hy-MT3 1.8B and 7B are the local siblings named for the next local comparison.
- Plans are preserved in [`translation/.plans/`](translation/.plans/).

### Speech synthesis (`speech/`)

- All 52 `task:speech-synthesis` records in the catalogue are mapped in [`speech/FINDINGS.md`](speech/FINDINGS.md): 22 direct TTS candidates, 15 audio LLMs or speech-to-speech models, and 15 wrong-language or component records.
- The 29 December catalogue sweep added six speech roots (LongCat-AudioDiT2 AR and NAR, Trelis Streaming Text-to-Speech 1, 1 EN and 2, and ZONOS3-Small); three older Ming records left the 90-day window. The bookmark catch-up added ten more speech roots: Inflect Atom, Micro and Mini v3, Reverb-TTS, AmphionLive 1.0 0.6B/1.7B/4B/9B and Talker, and open-cuddle 4B. The X-gap and watched-lab follow-up added eleven more: Drama-3-Japanese-v2 and ten Ampixa Labs Nepal-language TTS roots; all eleven are outside English or unverified, and six are gated. The 31 December sweep added three: atlas-tts (English CPU TTS, trialled in isocast-bevry), plus the full-duplex LLaDA3.0-Live and MiniCPM-o 5.5.
- The measured winner is Higgs Audio v3 TTS 4B (`bosonai/higgs-tts-3-4b`), running through mlx-audio on Apple Silicon.
- Drama 3 is blocked at 35.9B and is not in the audition queue.
- The next local auditions are listed in `speech/FINDINGS.md` and `speech/README.md`.
- The speech toolchain scripts from `~/.cache/sumba-tts/` are archived in [`speech/toolchain/`](speech/toolchain/). They keep historical paths and need path changes before reuse.
- Sumba Bisa keeps the app-side scripts and assets. Its handoff record remains in `sumba-bisa/.plans/1788888327000-sumba-bisa-handoff-2026-09-08.md`.

### Model trials (`trials/`)

- The trial record is [`trials/model-trials.md`](trials/model-trials.md), indexed by subject in [`trials/README.md`](trials/README.md), with per-subject directories (speech recognition, text-to-speech, speech enhancement, speech-to-speech, translation, background removal, person tracking, talking-head), shared fixtures in [`trials/fixtures/`](trials/fixtures/), research in [`trials/research/`](trials/research/), the commons-licensed audit in [`trials/commons-licensing/commons-licensed-audit.json`](trials/commons-licensing/commons-licensed-audit.json), and sample fixtures and expected outputs in [`trials/samples/`](trials/samples/) (merged with full history from the former isocast-bevry-samples repo).
- The latest sweep trialled atlas-tts (Apache-2.0, 945,296 parameters, English-only) and integrated it as opt-in `tts_engine = "atlas"` in isocast-bevry commit `fb1dbfb`: 1.62 s of audio in 98 ms in the release CLI, and 1.26 s in about 436 ms in the debug integration test, including helper start/load. Defaults unchanged.
- Earlier trials (2026-12-30) covered TinyASR, Peel Listen 1, Kirinki-110M, Cohere Transcribe 2.0 Nano, Parakeet Ultra/Redux, Earlybird, Rumble-2-Flash, Echo-Air, ZONOS3-Mini, Audio8-TTS, VelvetVoice, Voxtral TTS, BiRefNet, withoutBG, RMBG, RVM, PHALP++, talkinghead, and others; integration status is recorded in the trial record.
- isocast-bevry keeps the implementations and [docs/options-and-hardware.md](https://github.com/bevry-vibes/isocast-bevry/blob/main/docs/options-and-hardware.md), and links here for trial evidence. Heavy trial caches stay outside Git at `/Volumes/Kingstons/Cache/democratic-analysis-trials`.

## What the hosted-evaluation investigation found

The hosted route research was a side investigation, not a sweep task. It is relevant mainly to the translation track.

- For translation, hosted evaluation can close the three explicit size-blocked gaps. No hosted run was performed.
- For speech, hosted evaluation is not the main need. The app constraint is free, offline, Apple Silicon. Only `ZONOS3-Mini`, `Audio8-TTS-Realistic-Air`, `Ming-3.0-tts-0.5B`, and `Ming-3.0-tts-tiny` are direct candidates. Drama 3 is blocked and not queued. The six Haru and Ming audio/omni/UniAudio models are not standalone TTS and are outside the speech comparison. Higgs TTS 3 is already the measured winner.
- Cloudflare Workers AI cannot run arbitrary weights. Its translation catalogue has only `@cf/meta/m2m100-1.2b` and `@cf/ai4bharat/indictrans2-en-indic-1B`. Its TTS catalogue has only MyShell MeloTTS and the Deepgram Aura voices. Cloudflare AI Gateway adds no compute.

### Provider coverage for the 15-model probe set

The probe set was NLLB-200 3.3B, MADLAD-400 10B, Hy-MT3-30B-A3B, Drama 3, Haru-4B, Haru-122B, Ming-3.0-audio-flash, Ming-3.0-tts-0.5B, Ming-3.0-tts-tiny, Ming-flash-omni-2.0, Ming-UniAudio-16B-A3B (base and Edit), ZONOS3-Mini, Higgs TTS 3, and Audio8-TTS-Realistic-Air. It includes models that later proved out of scope.

| Provider | Direct | Dedicated or custom | Excluded | Included / 15 |
| --- | ---: | ---: | ---: | ---: |
| Cloudflare Workers AI | 0 | 0 | 15 | 0 / 15 |
| Hugging Face Inference Providers | 0 | 0 | 15 | 0 / 15 |
| Hugging Face Inference Endpoints or Jobs | 0 | 15 | 0 | 15 / 15 |
| OpenRouter | 1 | 0 | 14 | 1 / 15 |
| FlexAI | 0 | 6 | 9 | 6 / 15 |
| Tencent TokenHub | 1 | 0 | 14 | 1 / 15 |
| Fish Audio | 1 | 0 | 14 | 1 / 15 |
| Boson AI | 1 | 0 | 14 | 1 / 15 |
| Zyphra | 1 | 0 | 14 | 1 / 15 |
| NLPCloud | 1 | 0 | 14 | 1 / 15 |
| Azure AI Foundry | 0 | 1 | 14 | 1 / 15 |
| Vercel AI Gateway | 1 | 0 | 14 | 1 / 15 |
| Featherless | 0 | 0 | 15 | 0 verified / 15 |
| Together, Fireworks, DeepInfra, Novita, Nebius, Hyperbolic | 0 | 0 | 15 | 0 verified / 15 |
| RunPod, Modal, Lambda, Spheron | 0 | 15 | 0 | 15 / 15 |

Managed routes are recorded in [`translation/docs/model-survey.md`](translation/docs/model-survey.md) and [`speech/FINDINGS.md`](speech/FINDINGS.md). They are measurement routes, not production candidates.

### Minimum self-host memory

These are minimums for one request at a time. They exclude activations, KV cache, audio buffers, and runtime overhead.

| Model | Params | BF16 weights | Practical minimum | Lower precision or CPU |
| --- | ---: | ---: | --- | --- |
| NLLB-200 3.3B | 3.3B | ~7–9 GB | 12 GB VRAM; 16 GB system RAM on CPU | CTranslate2 INT8 ~3.5 GB; CPU is slow |
| MADLAD-400 10B | 10.7B | ~21 GB | 24 GB VRAM tight; 40 GB comfortable | Q8 ~11 GB; Q4 ~5–6 GB; CPU is very slow |
| Hy-MT3-30B-A3B | 30B total, 3B active | ~60 GB | 80 GB GPU BF16; 40 GB FP8; 24 GB Q4 | Official GGUF Q4 fits 24 GB |
| Drama 3 | 35.9B | ~72 GB | 80 GB GPU at FP8; 2×40 GB at BF16 | INT4 ~18 GB; still GPU-class |
| Haru-4B | 5.27B | ~10.6 GB | ~12 GB VRAM | 8-bit ~5 GB; 4-bit ~3 GB |
| Haru-122B | 123.3B | ~247 GB | 4×80 GB, or one Blackwell GPU with NVFP4 | GGUF IQ2/IQ4 keeps experts in host RAM |
| Ming-3.0-audio-flash | 128.2B | ~256 GB | 4×80 GB H800 reference; more for long audio | SGLang can serve chat and TTS on two GPUs |
| Ming-3.0-tts-0.5B | 1.5B checkpoint | ~3 GB | 8–12 GB VRAM practical; vendor tested H800 | CPU is possible but slow |
| Ming-3.0-tts-tiny | 7.9B total, 1.3B active | ~16–18 GB | 24 GB VRAM practical; card recommends H800 | SGLang-Omni serves it on one GPU |
| Ming-flash-omni-2.0 | 104B total, 6B active | ~208 GB | ~4×80 GB estimate | No small official quantisation |
| Ming-UniAudio-16B-A3B base and Edit | 18.3B | ~37 GB | 80 GB GPU; 40 GB is tight | Tested on H800 and H20 |
| ZONOS3-Mini | 100M active | <2 GB | CPU, WebGPU, or ~2 GB VRAM | Runs on phones, laptops, and Apple Silicon |
| Higgs TTS 3 | 4.65B | ~9.3 GB | 24 GB VRAM practical; vendor benchmarks 1×H100 | 8-bit and 4-bit builds; MLX on Apple Silicon |
| Audio8-TTS-Realistic-Air | 0.6B | ~1.2 GB | 4–8 GB VRAM; CUDA recommended | GGUF and CPU are possible |

## Account and provider state at shelving

- No hosted run was performed.
- Local provider credentials created on 2026-12-29 stay outside the repository in the owner's secret store.
- Observed blockers: the Fish Audio key returned HTTP 402 for `drama-3` because API credit is separate from app credit; FlexAI requires a payment method before serving; the Hugging Face account had no PRO compute credits; Runpod MCP OAuth is connected, and a new Runpod API key requires adding funds.

## If resumed

1. Decide whether to measure the three blocked translation roots. The cheapest paths are Tencent TokenHub for Hy-MT3-30B-A3B, NLPCloud or Azure for NLLB-200 3.3B, and Hugging Face Jobs or RunPod for MADLAD-400 10B.
2. For speech, start with the local audition queue in `speech/README.md`. Do not queue Drama 3 or the non-standalone audio models for the Sumba Bisa word-audio job.
3. If a measurement lands, update the track’s findings and recommendation log. Record measured results in the Democratic AI Journal only when they explain a catalogue change.
4. The Democratic AI overlay reports (`translation-id-en`, then the speech report) are designed but not implemented. They belong in Democratic AI Phase 3 after the measurements exist. Do not add model pages to this repository.
