---
license: cc-by-4.0
license_name: cc-by-4.0-and-apache-2.0
license_link: LICENSE
language:
  - en
library_name: coreml
pipeline_tag: automatic-speech-recognition
base_model:
  - nvidia/parakeet-tdt_ctc-110m
  - google/electra-small-discriminator
datasets:
  - openslr/librispeech_asr
  - hf-audio/esb-datasets-test-only-sorted
  - amaai-lab/DisfluencySpeech
  - VoiceArena/Dictation_Dataset
  - VoiceArena/Entity_ASR_Dataset
tags:
  - coreml
  - onnx
  - safetensors
  - nemo
  - apple-silicon
  - neural-engine
  - ios
  - macos
  - android
  - keyboard-extension
  - fastconformer
  - parakeet
  - tdt
  - disfluency-removal
  - self-correction
  - itn
  - speech-to-text
  - automatic-speech-recognition
metrics:
  - wer
model-index:
  - name: Kirinki-110M v2 (NeMo FP16 STE-QAT mixed-lut4-lut6-exact)
    results:
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: AMI Meeting Corpus (Cleaned)
          type: hf-audio/esb-datasets-test-only-sorted
          config: ami
          split: test
        metrics:
          - type: wer
            value: 10.28
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: Earnings22-Cleaned-AA-chunked
          type: hf-audio/esb-datasets-test-only-sorted
          config: earnings22
          split: test
        metrics:
          - type: wer
            value: 8.90
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: GigaSpeech (Cleaned)
          type: hf-audio/esb-datasets-test-only-sorted
          config: gigaspeech
          split: test
        metrics:
          - type: wer
            value: 8.56
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: SPGISpeech (test)
          type: hf-audio/esb-datasets-test-only-sorted
          config: spgispeech
          split: test
        metrics:
          - type: wer
            value: 3.05
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: URGENT 2024 (Noisy)
          type: urgent2024
          config: noisy
          split: test
        metrics:
          - type: wer
            value: 14.52
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: Voice Arena Monsoon (en-IN)
          type: VoiceArena/monsoon
          split: test
        metrics:
          - type: wer
            value: 5.52
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: VoxPopuli (AA-Cleaned)
          type: hf-audio/esb-datasets-test-only-sorted
          config: voxpopuli
          split: test
        metrics:
          - type: wer
            value: 4.03
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: URGENT 2024 (Clean)
          type: urgent2024
          config: clean
          split: test
        metrics:
          - type: wer
            value: 6.40
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: VoiceCodeBench
          type: besimple-ai/voice-code-bench
          split: test
        metrics:
          - type: wer
            value: 7.77
            name: WER (Open ASR norm)
  - name: Kirinki-110M v1 (Core ML ANE)
    results:
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: LibriSpeech (test-clean)
          type: openslr/librispeech_asr
          config: clean
          split: test
        metrics:
          - type: wer
            value: 2.54
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: LibriSpeech (test-other)
          type: openslr/librispeech_asr
          config: other
          split: test
        metrics:
          - type: wer
            value: 5.41
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: SPGISpeech (test)
          type: hf-audio/esb-datasets-test-only-sorted
          config: spgispeech
          split: test
        metrics:
          - type: wer
            value: 2.61
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: VoxPopuli (AA-Cleaned)
          type: hf-audio/esb-datasets-test-only-sorted
          config: voxpopuli
          split: test
        metrics:
          - type: wer
            value: 3.89
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: TED-LIUM v3 (test)
          type: hf-audio/esb-datasets-test-only-sorted
          config: tedlium
          split: test
        metrics:
          - type: wer
            value: 3.97
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: Voice Arena Monsoon (en-IN)
          type: VoiceArena/monsoon
          split: test
        metrics:
          - type: wer
            value: 5.97
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: GigaSpeech (Cleaned)
          type: hf-audio/esb-datasets-test-only-sorted
          config: gigaspeech
          split: test
        metrics:
          - type: wer
            value: 9.49
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: Earnings22-Cleaned-AA-chunked
          type: hf-audio/esb-datasets-test-only-sorted
          config: earnings22
          split: test
        metrics:
          - type: wer
            value: 10.13
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: AMI Meeting Corpus (Cleaned)
          type: hf-audio/esb-datasets-test-only-sorted
          config: ami
          split: test
        metrics:
          - type: wer
            value: 12.97
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: URGENT 2024 (Clean)
          type: urgent2024
          config: clean
          split: test
        metrics:
          - type: wer
            value: 7.07
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: URGENT 2024 (Noisy)
          type: urgent2024
          config: noisy
          split: test
        metrics:
          - type: wer
            value: 15.70
            name: WER (Open ASR norm)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: DisfluencySpeech (cleaned transcript_c, Kirinki-110M + Edit-14M)
          type: amaai-lab/DisfluencySpeech
          split: test
        metrics:
          - type: wer
            value: 8.93
            name: WER (Open ASR norm)
          - type: wer
            value: 10.08
            name: WER (filler-preserving)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: VoiceArena Dictation (intended_text, Kirinki-110M + Edit-14M + ITN v2)
          type: VoiceArena/Dictation_Dataset
          split: test
        metrics:
          - type: wer
            value: 7.88
            name: WER (Open ASR norm)
          - type: wer
            value: 8.69
            name: WER (ITN-normalized)
          - type: wer
            value: 8.91
            name: WER (Basic)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: VoiceArena Entity ASR (7 English accents, + ITN v2)
          type: VoiceArena/Entity_ASR_Dataset
          split: test
        metrics:
          - type: wer
            value: 19.62
            name: WER (Open ASR norm)
          - type: wer
            value: 22.40
            name: WER (Basic)
---

![Kirinki — On-device English dictation by Feanor Labs](assets/kirinki_banner.png)

# Kirinki-110M + Kirinki-Edit-14M (v2)

**A 77.5 MB (73.9 MiB) on-device English dictation stack for Apple Silicon, iOS keyboard extensions, Android, and cross-platform ONNX.**

[![GitHub SDK](https://img.shields.io/badge/GitHub-Feanor--Labs%2Fkirinki-181717?style=flat-square&logo=github)](https://github.com/Feanor-Labs/kirinki)
[![Bundle Size](https://img.shields.io/badge/Core%20ML-77.46%20MB%20ZIP%20%2F%2083.76%20MB%20disk-0F766E?style=flat-square)](#architecture-and-apple-silicon-performance)
[![Open ASR v1.19 7-Set](https://img.shields.io/badge/Open%20ASR%20v1.19%207--Set-7.84%25%20WER%20(v2)-4F46E5?style=flat-square)](#open-asr-leaderboard-public-english-benchmarks)
[![DisfluencySpeech](https://img.shields.io/badge/DisfluencySpeech-8.93%25%20OASR%20%2F%2010.08%25%20strict%20(v1)-4F46E5?style=flat-square)](#real-dictation-disfluencies-and-self-corrections)
[![Apple Silicon ANE](https://img.shields.io/badge/Mac%20%2F%20iPhone%2015%20Pro-514%C3%97%20%2F%20507%C3%97%20RTFx-D97706?style=flat-square)](#hardware-telemetry)
[![License](https://img.shields.io/badge/License-CC%20BY%204.0%20%2B%20Apache--2.0-475569?style=flat-square)](#license-and-attribution)

**Kirinki** (named after the small, clear-voiced scarlet birds of Númenor in Tolkien's legendarium) is a complete offline English dictation bundle built by **Feanor Labs** for [Auri](https://auri.ai). It combines three components into a single **77.46 MB (`73.87 MiB`)** compressed Core ML v2 archive (**83.76 MB / `79.88 MiB`** unpacked on disk) or a **75.77 MB (`72.26 MiB`)** portable `.kbin` v2 archive (**82.32 MB / `78.51 MiB`** unpacked):

1. **`Kirinki-110M` v2** (`72.81 MiB` Core ML): A mixed 4-bit/6-bit per-grouped-channel (`lut4-pgc16` / `lut6-pgc16`) FastConformer-TDT-CTC English ASR model derived from `nvidia/parakeet-tdt_ctc-110m`, trained with **3,000 audio hours** of Clean-Teacher / Noisy-Student knowledge distillation from `nvidia/parakeet-tdt-0.6b-v2`, a **20% WiSE-FT** weight soup with the base checkpoint, and **800 audio hours** of closed-loop Straight-Through Estimator (STE) `mixed-lut4-lut6` QAT (`101/101` `lut4` and `72/72` `lut6` encoder tensors bit-exact `0.0` max diff vs. `Kirinki-110M.nemo`).
2. **`Kirinki-Edit-14M`** (`6.84 MiB` Core ML + `0.22 MiB` vocab): A 4-bit STE-QAT non-autoregressive 16-class word-edit tagger derived from `google/electra-small-discriminator` that removes fillers (`um`, `uh`, `you know`), stutters, and mid-sentence self-corrections (`"build four point two, wait no, four point three"` → `"build 4.3"`) in **1.13 ms** on Apple Neural Engine. Because it only assigns word-level `DELETE` / `KEEP` / casing / punctuation labels, **it cannot invent words outside the ASR transcript**.
3. **`OfflineITNFormatter`** (`0 MB`, `< 0.2 ms`): Deterministic English Inverse Text Normalization (pure Swift and standalone Python included) covering numbers, currencies, percentages, times, dates, versions, phone numbers, invoice IDs, and domains.

![Kirinki Size vs Accuracy Pareto Frontier](assets/pareto_size_vs_accuracy.png)

### Key Measured Results

- **Kirinki-110M v2 clears `< 8.0%` on the Dec 2026 Open ASR `v1.19.1` Public 7-Set (Official HF Jobs H200):** **`7.84%` macro-average WER** at **`5,530×` (`5,529.85×`) pooled H200 RTFx** across all 7 public English sets (`69,884` clips / `154.61 h`, `cr.hf.co/hf-audio/open-asr-leaderboard-nemo:20261222`, `Kirinki-110M.nemo` FP16 STE-QAT `mixed-lut4-lut6`-exact encoder, `greedy_batch` `bs=128`)—beating the `8.00%` Open ASR Pareto bar by **`0.16 pp`**, cutting **`-0.33 pp`** vs. Kirinki-110M v1 H200 NeMo (`8.17%`) and **`-0.84 pp`** vs. Kirinki-110M v1 Core ML ANE (`8.68%`), matching `Whisper large-v3` (`7.84%`, `3.09 GB`), and beating `Whisper large-v3-turbo` (`8.39%`, `1.62 GB`) at **77.5 MB Core ML / 75.8 MB `.kbin`**. On the extra H200 English splits, v2 scores **`6.40%` WER** on `URGENT24-Clean` (`4,086×` RTFx, `-0.46 pp` vs. v1 H200 `6.86%`) and **`7.77%` WER** on `VoiceCodeBench` (`3,069×` RTFx, `300/300` clips, `-0.41 pp` vs. v1 H200 `8.18%`; official `Qwen3.8-27B` CTEM pending maintainer rerun on PR acceptance, v1 reference CTEM `49.46%`). Core ML `Preprocessor.mlmodelc` matches `Kirinki-110M.nemo` bit-exact (`0.0` max diff) on all `101` `lut4` + `72` `lut6` encoder weights (`0.99990–0.99996` encoder feature cosine similarity; 4/4 LibriSpeech character-identical across PyTorch, Core ML ANE/CPU, ONNX INT8, and C++ `.kbin`). Official Open ASR Leaderboard submission: [PR #357](https://github.com/huggingface/open_asr_leaderboard/pull/357).
- **Earlier v1 Apple Silicon ANE full 15-split suite (~182.5 hours):** Kirinki-110M v1 (`kirinki-110m-coreml.zip`) measured **6.72%** macro WER across the 7 cleaned `v1.13.2` sets (**6.38%** across 8 sets with TED-LIUM v3; **7.13%** on `v1.5.0`; **8.68%** on `v1.19.1`), beating `Whisper large-v3` on SPGISpeech (`2.61%` vs `2.71%`), AMI-Cleaned (`12.97%` vs `13.63%`), and VoxPopuli-AA-Cleaned (`3.89%` vs `4.53%`) on Mac ANE (raw per-dataset JSON in [`Feanor-Labs/kirinki`](https://github.com/Feanor-Labs/kirinki/blob/main/benchmarks/results/public_benchmarks_results.json)).
- **Top-tier offline dictation cleanup without an LLM (v1 ANE measurements; Stage-2 Edit-14M & ITN v2 are byte-identical in v2):** Achieves **8.93%** Open-ASR-normalized WER (**10.08%** strict filler-preserving WER) on `amaai-lab/DisfluencySpeech` at `173 ms/min`, outperforming `Whisper large-v3-turbo` (`10.21%`, `1,339 ms/min` on H200) and cutting `VoiceArena/Dictation_Dataset` intended-text WER by **41.6% relative** vs our prior `Auri v1 Core ML int8` export (`15.25%` → `8.91%` basic; `7.88%` Open-ASR norm).
- **27.3 MB peak Jetsam RAM (121.4 MB total) + 506.5× iPhone throughput (v1 device telemetry; identical graph & `mixed-lut4-lut6` topology in v2):** Measured with a standalone Swift Core ML Darwin `TASK_VM_INFO` runner, the full `Kirinki-110M + Kirinki-Edit-14M` stack peaks at **27.3 MB** `phys_footprint` on Apple Neural Engine (**121.4 MB** peak total memory including ANE weights; **39.3 MB** CPU-only)—cutting total memory in **half** vs. stock `nvidia/parakeet-tdt_ctc-110m` Core ML FP16 (`246.4 MB`), **2.6×** vs. `Fluid Speech Mini` (`310.6 MB`), **4.6×** vs. `Parakeet TDT 0.6B v3` (`559.4 MB`), **6.4×** vs. `Cohere Transcribe 2 Nano` (`771.6 MB`), and **22×** vs. Core ML `Whisper large-v3` / `large-v3-turbo` (`~2.7 GB`). Verified on physical iPhones at **506.5× median RTFx** (`1.29 ms` edit p50, **1.93 s** install on **iPhone 15 Pro** ANE; `232.8×` CPU-only) and **72.0× median RTFx** (`8.14 ms` edit p50, **3.98 s** install) in-app on a **2019 4 GB iPhone 11 Pro (A13)**.

---

## Why Kirinki Exists

Shipping accurate, private dictation on iPhones hits two separate walls—**runtime RAM** and **download size + post-editing**:

- **Runtime RAM inside an iOS keyboard extension:** iOS enforces a **~120 MB `phys_footprint` Jetsam limit** on third-party keyboard extensions (leaving ~85–95 MB after keyboard UI), while total unified memory (`phys_footprint` + ANE weights) determines app evictions on 4–6 GB devices. Measured apples-to-apples with the same standalone Swift Core ML runner on Apple Silicon ANE, `Whisper large-v3-turbo` (`212.2 MB` Jetsam / `2,719 MB` total), `Whisper large-v3` (`156.2 MB` Jetsam / `2,687 MB` total), and `Cohere Transcribe 2 Nano 8-bit` (`122.4 MB` Jetsam / `772 MB` total) all exceed the keyboard ceiling on their own; `Parakeet TDT 0.6B v3` (`91.7 MB` warm / `125.5 MB` cold Jetsam; `559 MB` total) sits right on the kill line once UI memory is added; `Fluid Speech Mini` (`51.1 MB` Jetsam / `311 MB` total) and `Bark 3.0` (`48.9 MB` Jetsam / `413 MB` total, encoder-only, `CC-BY-NC-4.0`, `983 MB` CPU fallback) still omit offline self-correction.
- **Download size and offline cleanup:** Mobile users expect a **~2-second download** plus clean punctuation, formatted numbers, and mid-sentence self-corrections—without cloud round-trips or a `0.8–2 GB` generative LLM that cannot run in a keyboard.

Kirinki solves both in a single **77.5 MB (`73.9 MiB`)** compressed bundle (**27.3 MB** peak Jetsam `phys_footprint` / **121.4 MB** peak total memory on ANE):
- **Mixed-precision Core ML quantization** keeps sensitive edge and convolution ops at 6-bit (`lut6-pgc16`) and middle Conformer feed-forward/attention linear ops at 4-bit (`lut4-pgc16`), shrinking stock `nvidia/parakeet-tdt_ctc-110m` from `435 MB` FP32 (`216.9 MB` FP16 Core ML; `114.5 MB` in our prior `Auri v1 Core ML int8` export) down to **`72.81 MiB`** (`79.88 MiB` / `83.76 MB` Core ML with `Kirinki-Edit-14M`) while cutting total ANE + CPU memory by **51%** vs. stock FP16 Core ML (`246.4 MB` → `121.4 MB`) and increasing Apple Neural Engine throughput by **+39%** vs. `Auri v1 Core ML int8` (`371×` → `514×` RTFx on dictation).
- **Non-autoregressive edit tagging** replaces generative LLM post-editing with a single `6.84 MB` forward pass (`seq_len = 192`). Every surviving token is copied directly from stage-1 ASR, eliminating hallucinations, prompt-injection failure modes, and multi-second tail latency.

---

## Open ASR Leaderboard (Public English Benchmarks)

We report **Kirinki-110M v2**'s official HF Jobs H200 Open ASR `v1.19.1` verification (`cr.hf.co/hf-audio/open-asr-leaderboard-nemo:20261222`, `Kirinki-110M.nemo` FP16 STE-QAT `mixed-lut4-lut6`-exact encoder, `greedy_batch` `bs=128`, Hub commit `394e1c35`, scored via exact `open_asr_leaderboard` `normalizer/eval_utils.py` `score_results` + `kaldialign==0.12.0`) separately from **Kirinki-110M v1**'s Apple Silicon Core ML ANE per-dataset suite (`MLComputeUnits.cpuAndNeuralEngine`, zero subsampling). Full per-dataset JSON logs and hardware scripts live in [`Feanor-Labs/kirinki`](https://github.com/Feanor-Labs/kirinki/blob/main/benchmarks/results/public_benchmarks_results.json), and official Open ASR Leaderboard verification is open in [PR #357](https://github.com/huggingface/open_asr_leaderboard/pull/357). Peer baselines come from the public Open ASR Leaderboard and each model's official card.

![Open ASR Leaderboard Comparison and ANE Scorecard](assets/open_asr_leaderboard_breakdown.png)

### 0. Kirinki-110M v2: Official HF Jobs H200 Open ASR `v1.19.1` Public 7-Set (`7.84%` Macro WER · `5,530×` RTFx)

Evaluated across all **69,884 clips (154.61 hours)** of the Dec 2026 Open ASR `v1.19.1` public 7-set plus `URGENT24-Clean` (`1,000` clips) and `VoiceCodeBench` (`300` clips) on `1× NVIDIA H200` using `Kirinki-110M.nemo` (FP16 STE-QAT with `101/101` `lut4` + `72/72` `lut6` encoder weights bit-exact `0.0` max diff vs. Core ML `Preprocessor.mlmodelc`):

| Benchmark Split (`v1.19.1`) | Scored Clips | Kirinki-110M v2 H200 WER ↓ | v2 H200 RTFx ↑ | v1 H200 WER | Δ (v2 vs. v1 H200) | v1 Core ML ANE |
|---|---:|---:|---:|---:|---:|---:|
| AMI Meeting Corpus (`Cleaned`) | 7,715 | **10.28%** | 4,352× | 12.35% | **-2.07 pp** | 12.97% |
| Earnings22 (`Cleaned-AA-chunked`) | 341 chunks (6 calls) | **8.90%** | 3,623× | 9.05% | **-0.15 pp** | 10.13% |
| GigaSpeech (`Cleaned`) | 18,757 | **8.56%** | 5,148× | 8.81% | **-0.25 pp** | 9.49% |
| SPGISpeech (`test`) | 39,341 | 3.05% | 6,042× | **2.31%** | +0.74 pp | 2.61% |
| URGENT 2024 (`Noisy`) | 1,000 | **14.52%** | 4,109× | 15.24% | **-0.72 pp** | 15.70% |
| Voice Arena Monsoon (`en-IN`) | 2,102 | **5.52%** | 4,921× | 5.63% | **-0.11 pp** | 5.97% |
| VoxPopuli (`AA-Cleaned`) | 628 | 4.03% | 3,298× | **3.81%** | +0.22 pp | 3.89% |
| **Open ASR `v1.19.1` Public 7-Set Macro Avg** | **69,884** (`154.61 h`) | **7.84%** | **5,530×** *(pooled)* | **8.17%** | **-0.33 pp** | **8.68%** |
| *Extra: URGENT 2024 (`Clean`)* | *1,000* | ***6.40%*** | *4,086×* | *6.86%* | ***-0.46 pp*** | *7.07%* |
| *Extra: VoiceCodeBench (WER)* | *300* | ***7.77%*** | *3,069×* | *8.18%* | ***-0.41 pp*** | — |

On the Dec 2026 **`v1.19.1` Public 7-Set**, `Kirinki-110M v2` (**`7.84%`** official HF Jobs H200 NeMo, `5,530×` pooled RTFx) beats the `8.00%` Open ASR Pareto bar by **`0.16 pp`**, beats `Whisper large-v3-turbo` (`8.39%`, `1.62 GB`), and matches `Whisper large-v3` (`7.84%`, `3.09 GB`), alongside `Parakeet TDT 0.6B v3` (`6.51%`, `2.51 GB`) and `Cohere Transcribe 2 Nano` (`5.22%`, `887 MB`). All 9 H200 prediction manifests were generated end-to-end inside `cr.hf.co/hf-audio/open-asr-leaderboard-nemo:20261222` and scored with exact `open_asr_leaderboard` `normalizer/eval_utils.py` `score_results` + `kaldialign==0.12.0`. Official VoiceCodeBench CTEM (`Qwen/Qwen3.8-27B` judge) is pending maintainer rerun on [PR #357](https://github.com/huggingface/open_asr_leaderboard/pull/357) acceptance (prior v1 reference CTEM was `49.46%` on `8.18%` WER; not attributed to v2).

### 1. Same-Suite Comparison: Open ASR Cleaned 7-Set (`v1.13.2`, v1 Core ML ANE)

Every model below is scored on the **exact same 7 cleaned English test splits** (`LS Clean`, `LS Other`, `AMI-Cleaned`, `Earnings22-Cleaned-AA-chunked`, `GigaSpeech-Cleaned`, `SPGISpeech`, `VoxPopuli-AA-Cleaned`), and every `7-Set Avg` equals the exact arithmetic mean of its 7 columns (Kirinki row reflects earlier v1 Apple Silicon Core ML ANE run):

| Model | Download Size | License | Runtime | 7-Set Avg ↓ | LS Clean | LS Other | AMI-C | E22-AA | Giga-C | SPGI | VoxPop-AA |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Kirinki-110M v1 + Edit-14M** | **74.2 MiB** | **CC BY 4.0 / Apache-2.0** | **Core ML (ANE)** | **6.72%** | **2.54%** | **5.41%** | **12.97%** | **10.13%**¹ | **9.49%** | **2.61%** | **3.89%** |
| Whisper large-v3-turbo (`v1.13.2`) | 1.62 GB | MIT | GPU BF16 | 6.58% | 2.13% | 3.71% | 13.88% | 8.09% | 8.47% | 2.79% | 7.02% |
| Whisper large-v3 (`v1.13.2`) | 9.26 GB | MIT | GPU BF16 | 6.04% | 1.56% | 3.52% | 13.63% | 7.99% | 8.35% | 2.71% | 4.53% |
| Parakeet TDT 0.6B v3 (`v1.13.2`) | 2.51 GB | CC BY 4.0 | NeMo | 4.94% | 1.52% | 3.13% | 9.42% | 5.85% | 7.99% | 3.63% | 3.05% |
| Bark 3.0 *(no commercial use)* | 163 MB | CC-BY-NC-4.0 | MLX | 4.94% | 1.89% | 4.08% | 7.82% | 7.05% | 7.95% | 3.72% | 2.05% |
| Fluid Speech Mini *(no edit)*² | 253 MB | Apache-2.0 | Core ML | 4.62%² | 1.45% | 3.25% | 8.34% | 6.29% | 7.67% | 3.56% | 1.76% |
| Bark 3.0 Pro *(no commercial use)* | 1.25 GB | CC-BY-NC-4.0 | Core ML / MLX | 4.29% | 1.38% | 3.11% | 7.16% | 5.65% | 7.46% | 3.54% | 1.70% |

### 2. Compact & Edge English ASR Models (`v1.5.0` Same-Suite & Legacy Uncleaned Reference, v1 Core ML ANE)

Older edge models were retired from `hf-audio/open_asr_leaderboard` before `Earnings22-Cleaned-AA-chunked` (or before cleaned splits) existed. We keep each leaderboard suite cleanly separated so no uncleaned score is silently averaged alongside a cleaned split—every `7-Set Avg` and `8-Set Avg` below equals the exact arithmetic mean of its columns:

| Model | Params | Size on Disk / Download | Suite | 7-Set Avg ↓ | 8-Set (+TED) ↓ | LS Clean | LS Other | AMI | E22 | Giga | SPGI | VoxPop | TED-3 | Punct / Case | Self-Correction + ITN | Commercial Open License |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|
| **Kirinki-110M + Edit-14M** | **114M + 14M** | **74.2 MB ZIP** (`72.8 MB` ASR) | **`v1.5.0`** | **7.13%**¹ | **6.73%**¹ | **2.54%** | **5.41%** | **12.97%** | **12.99%**¹ | **9.49%** | **2.61%** | **3.89%** | **3.97%** | **Yes** | **Yes** | **Yes** (`CC BY 4.0 / Apache-2.0`) |
| `nvidia/parakeet-tdt_ctc-110m` *(stock)* | 114M | 435 MB FP32 / 217 MB Core ML | `v1.5.0` | 6.61% | — | 2.01% | 4.71% | 12.69% | 12.02% | 8.84% | 2.26% | 3.72% | — | Yes | No | Yes (`CC BY 4.0`) |
| `usefulsensors/moonshine-base` *(v1)* | 61.5M | ~120 MB ONNX / 237 MB PT | `v1.5.0` | 8.60% | — | 2.90% | 7.62% | 13.68% | 16.08% | 10.58% | 4.96% | 4.41% | — | Yes | No | Yes (`MIT`) |
| `moonshine-ai/moonshine-streaming-medium` *(v2)* | 245M | ~360 MB INT8 ONNX / 1.02 GB PT | Legacy³ | 7.18% | 6.65% | 2.08% | 5.00% | 10.68% | 11.90% | 9.46% | 2.58% | 8.54% | 2.99% | Yes | No | Yes (`MIT`) |
| `abr-ai/niagara-84m-batch.en` | 84M | 832 MB `.pt2` (~168–336 MB weights) | Legacy³ | 8.24% | — | 3.05% | 7.62% | 13.87% | 11.15% | 11.57% | 2.62% | 7.78% | — | **No** *(lowercase)* | No | **No** *(ABR custom)* |
| `moonshine-ai/moonshine-streaming-small` *(v2)* | 123M | ~123 MB INT8 ONNX / 536 MB PT | Legacy³ | 8.42% | 7.84% | 2.49% | 6.78% | 12.54% | 13.53% | 10.41% | 3.19% | 9.98% | 3.77% | Yes | No | Yes (`MIT`) |
| `openai/whisper-small.en` | 244M | 466 MB | `v1.1.0`³ | 9.24% | — | 3.05% | 7.25% | 17.93% | 12.97% | 11.35% | 3.60% | 8.50% | — | Yes | No | Yes (`MIT`) |
| `openai/whisper-base.en` | 74M | 142 MB | `v1.1.0`³ | 11.10% | — | 4.25% | 10.35% | 21.13% | 15.09% | 12.83% | 4.26% | 9.76% | — | Yes | No | Yes (`MIT`) |
| `moonshine-ai/moonshine-streaming-tiny` *(v2)* | 34M | ~64 MB INT8 ONNX / 170 MB PT | Legacy³ | 12.85% | 12.01% | 4.49% | 12.09% | 19.03% | 20.27% | 13.90% | 6.16% | 14.02% | 6.12% | Yes | No | Yes (`MIT`) |
| `openai/whisper-tiny.en` | 39M | 75 MB | `v1.1.0`³ | 13.78% | — | 5.66% | 15.45% | 24.24% | 19.12% | 14.08% | 5.93% | 12.00% | — | Yes | No | Yes (`MIT`) |

> ¹ **Earnings-22 transparency:** Kirinki's `10.13%` (`6.72%` 7-set / `6.38%` 8-set) uses the official cleaned Open ASR split (`Earnings22-Cleaned-AA-chunked`, 6 calls / 341 chunks, `1.92 h`, `0` errors), matching `v1.13.2` / `v1.19.1` models in Table 1. On the uncleaned 5-shard `hf-audio/esb-datasets-test-only-sorted` `earnings22` split (`2,737` scored clips, `5.39 h`), Kirinki scores `12.99%` (with 209 ultra-short/long clip decoder skips), giving **`7.13%`** on `v1.5.0` (matching `parakeet-tdt_ctc-110m` stock and `moonshine-base`) and **`6.73%`** across 8 sets with TED-LIUM v3.
> ² `Fluid Speech Mini`'s published `4.54%` averages 8 splits including `Monsoon` (`3.96%`); across the 7 cleaned splits in Table 1, its exact arithmetic mean is **`4.62%`**.
> ³ `v1.1.0` and Legacy model-card rows (`Whisper tiny/base/small.en`, `Moonshine v2`, `Niagara-84M`) were evaluated on the pre-2026 uncleaned Open ASR splits (not directly comparable to cleaned-split averages on `AMI`, `Earnings-22`, `GigaSpeech`, and `VoxPopuli`). Across the 3 splits unchanged between suites (`LS Clean`, `LS Other`, `SPGISpeech`), 74.2 MB Kirinki (`2.54%` / `5.41%` / `2.61%`) reduces errors by **55%–65%** vs. `Whisper tiny.en` (`5.66%` / `15.45%` / `5.93%`) and beats `Moonshine v2 Small` (`2.49%` / `6.78%` / `3.19%`) and `Niagara-84M` (`3.05%` / `7.62%` / `2.62%`).

### Full Per-Dataset Breakdown (Kirinki-110M v1 on Apple Silicon ANE)

Across **11 Open ASR English splits (169.9 hours of audio)**—plus uncleaned `earnings22` (`5.39 h`, making `175.3 h` across 12 Open ASR splits) and **~182.5 hours across all 15 public splits**—Kirinki-110M v1 ran on Apple Silicon Core ML ANE with zero crashes and **228×–481×** real-time throughput (see Section 0 above for Kirinki-110M v2's `7.84%` official HF Jobs H200 `v1.19.1` 7-set breakdown):

| Benchmark Split | Open ASR `v1.19.1` | Scored Clips | Audio Hours | Kirinki-110M WER ↓ | Throughput (RTFx) ↑ | ms / min Audio ↓ | Median Clip Latency |
|---|:---:|---:|---:|---:|---:|---:|---:|
| LibriSpeech `test-clean` | `v1.13.2` | 2,620 | 5.40 h | **2.54%** | 377.6× | 158.9 ms | 16 ms |
| LibriSpeech `test-other` | `v1.13.2` | 2,939 | 5.34 h | **5.41%** | 356.7× | 168.2 ms | 16 ms |
| SPGISpeech `test` | `v1.19.1` + `v1.13.2` | 39,341 | 100.00 h | **2.61%** | 428.3× | 140.1 ms | 19 ms |
| VoxPopuli (`AA-Cleaned`) | `v1.19.1` + `v1.13.2` | 628 | 1.98 h | **3.89%** | 456.7× | 131.4 ms | 20 ms |
| TED-LIUM v3 `test` | Classic-8 | 1,155 | 2.62 h | **3.97%** | 377.6× | 158.9 ms | 19 ms |
| Voice Arena Monsoon (`en-IN`) | `v1.19.1` | 2,102 | 5.62 h | **5.97%** | 480.6× | 124.9 ms | 20 ms |
| URGENT 2024 (`Clean`) | Optional | 1,000 | 1.93 h | **7.07%** | 334.7× | 179.3 ms | 19 ms |
| GigaSpeech (`Cleaned`) | `v1.19.1` + `v1.13.2` | 18,757 | 35.15 h | **9.49%** | 311.5× | 192.6 ms | 18 ms |
| Earnings22 (`Cleaned-AA-chunked`) | `v1.19.1` + `v1.13.2` | 341 chunks (6 calls) | 1.92 h | **10.13%** | 398.9× | 150.4 ms | 53 ms |
| AMI Meeting Corpus (`Cleaned`) | `v1.19.1` + `v1.13.2` | 7,715 | 8.02 h | **12.97%** | 228.6× | 262.4 ms | 15 ms |
| URGENT 2024 (`Noisy`) | `v1.19.1` | 1,000 | 1.93 h | **15.70%** | 337.3× | 177.9 ms | 19 ms |
| **Total (11 Plotted Open ASR Splits)** | **11 splits** | **77,598** | **169.89 h** | — | — | — | — |
| **Open ASR `v1.19.1` Public 7-Set Macro Avg** | **7 sets** | **69,884** | **154.61 h** | **8.68%** | **377.4×** | **168.5 ms** | — |
| **Open ASR Cleaned 7-Set Macro Avg (`v1.13.2`)** | **7 sets** | **72,341** | **157.81 h** | **6.72%** | **365.5×** | **172.0 ms** | — |
| **Open ASR Cleaned 8-Set Macro Avg (+TED-3)** | **8 sets** | **73,496** | **160.42 h** | **6.38%** | **367.0×** | **170.4 ms** | — |

On `VoxPopuli (AA-Cleaned)` (`3.89%`) and `SPGISpeech` (`2.61%`), Kirinki outperforms `Whisper large-v3` (`4.53%` / `2.71%`), `Whisper large-v3-turbo` (`7.02%` / `2.79%`), `Cohere Transcribe (03-2026)` (`5.38%` / `2.74%`), and `Granite Speech 4.1 2B` (`4.18%` / `3.47%`).

---

## Real Dictation, Disfluencies, and Self-Corrections

Standard read-speech benchmarks do not test how people actually dictate messages, emails, and code notes—where speakers pause, say *"um"* or *"you know"*, repeat words, or change their mind mid-sentence (*"at seven, actually eight thirty"*).

![DisfluencySpeech and VoiceArena Dictation Results](assets/disfluency_and_dictation_cleanup.png)

### 1. `amaai-lab/DisfluencySpeech` (Full Test Set, 250 Clips, 27.22 Min)

Because the Open ASR `EnglishTextNormalizer` strips `"um"` and `"uh"` by default, we report **both** Open-ASR-normalized WER and strict **filler-preserving WER** (which scores every retained disfluency as an insertion error) against cleaned `transcript_c`:

| Pipeline | Bundle Size | Hardware | Cleaned `transcript_c` WER (Open-ASR norm) ↓ | Cleaned `transcript_c` WER (Strict Fillers) ↓ | Verbatim `transcript_a` WER (Strict) ↓ | Speed (ms / min) ↓ |
|---|---:|---|---:|---:|---:|---:|
| **Kirinki-110M + Kirinki-Edit-14M** (`tau = 0.65`) | **74.2 MB** | **Mac ANE** | **8.93%** | **10.08%** | **7.27%** *(raw)* | **173 ms/min** (`347×`) |
| Kirinki-110M (raw ASR only) | 72.8 MB | Mac ANE | 11.35% | 12.86% | 7.27% | 163 ms/min (`368×`) |
| Auri v1 Core ML int8 *(prior 110M, raw)* | 114.5 MB | Mac ANE | 10.84% | 11.87% | 7.83% | 206 ms/min (`292×`) |
| Whisper large-v3 | 9.26 GB | H200 BF16 | — | 10.02% | — | 3,573 ms/min |
| Whisper large-v3-turbo | 1.62 GB | H200 BF16 | — | 10.21% | — | 1,339 ms/min |
| Distil-Whisper large-v3.5 | 1.51 GB | H200 BF16 | — | 11.29% | — | 813 ms/min |
| Parakeet 1.1B | 4.30 GB | H200 FP32 | — | 13.92% | — | 708 ms/min |
| Parakeet TDT 0.6B v2 | 2.40 GB | H200 FP32 | — | 15.84% | — | 486 ms/min |
| Parakeet TDT 0.6B v3 | 2.51 GB | H200 FP32 | — | 16.57% | — | 443 ms/min |
| Parakeet Ultra 0.6B | 1.26 GB | H200 | — | 16.75% | — | 276 ms/min |
| Parakeet Redux | 178 MB | H200 | — | 17.97% | — | 289 ms/min |

Adding `Kirinki-Edit-14M` costs **1.08 ms per clip** (`9.9 ms/min` audio) and cuts strict cleaned WER by **-2.78 pp** (`12.86%` → `10.08%`). On verbatim `transcript_a`, `Kirinki-110M` also improves over our prior `Auri v1 Core ML int8` export (`7.27%` vs `7.83%` strict; `5.00%` vs `5.18%` Open-ASR norm).

### 2. `VoiceArena/Dictation_Dataset` (Full Test Set, 151 Clips)

| Pipeline Mode | Unpacked Disk | Median Latency (Mac ANE) | Throughput | Spoken ITN WER ↓ | Intended ITN WER ↓ | Intended Basic WER ↓ | Intended Open-ASR WER ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Auri v1 Core ML int8 *(prior 110M, raw)* | 114.52 MB | 48.0 ms | 370.6× | 5.24% | 11.71% | 15.25% | 9.51% |
| Kirinki-110M (`.raw` ASR only) | 72.82 MB | 35.0 ms | 514.2× | 4.94% | 11.58% | 15.24% | — |
| Kirinki-110M + ITN v2 (`.raw` + formatting) | 72.82 MB | 35.0 ms | 514.2× | 4.94% | 9.95% | 10.25% | 9.12% |
| **Kirinki Full Stack (`.clean` = 110M + Edit-14M + ITN v2)** | **79.87 MB** | **36.1 ms** | **514.2×** | **4.94%** | **8.69%** | **8.91%** | **7.88%** |

### Real Output Examples (Unedited from Evaluation Logs)

| Dataset | Stage-1 Raw ASR (`Kirinki-110M`) | Final `.clean` Output (`+ Kirinki-Edit-14M + ITN v2`) | Behavior |
|---|---|---|---|
| `VoiceArena` `dict_0053` | *"This started in build four point two wait, no, four point three. when we added the prefetching."* | *"This started in build **4.3.** when we added the prefetching."* | Deletes retracted version (`four point two wait, no,`) and formats `4.3`. |
| `VoiceArena` `dict_0077` | *"Q four budget review. Marketing is at sixty two percent... fourteen thousand two hundred... under budget slash twenty twenty six"* | *"**Q4** budget review. Marketing is at **62%**... **14,200**... under **budget/2026**"* | Formats quarter, percent, number, and path deterministically. |
| `DisfluencySpeech` | *"Or, you know, whatever the case may be and may not have any idea..."* | *"Or whatever the case may be and may not have any idea..."* | Strips discourse filler without touching content words. |
| `VoiceArena` `dict_0108` | *"But I also think we've I think I've let it go on too long."* | *"But I also think I've let it go on too long."* | Resolves false-start self-repair cleanly. |
| `VoiceArena` `dict_0087` *(limitation)* | *"I'll leave the Spirake at the front desk. Sorry, with my neighbors across the hall..."* | *"I'll leave the Spirake at the front with my neighbors across the hall..."* | Partial repair: removed `desk. Sorry,` but left `at the front`; cannot fix upstream ASR substitution (`Spirake` vs `spare key`). |

---

## Accented English & Entity Recognition (`VoiceArena/Entity_ASR_Dataset`)

Evaluated across all **931 clips (5.92 hours)** covering 7 English accents (`133` clips each) on Apple Silicon ANE (`496.1×` RTFx, `120.9 ms/min`, `0` errors). `OfflineITNFormatter` cuts Basic Entity WER by **-13.04 percentage points** (`35.44%` → `22.40%`) by normalizing spoken numbers, dates, currencies, codes, and domains with zero model size overhead:

| Accent Subset | Clips | Kirinki Raw (Basic WER) | Kirinki + ITN v2 (Basic WER) ↓ | Kirinki + ITN v2 (Open-ASR WER) ↓ |
|---|---:|---:|---:|---:|
| US English | 133 | — | 19.61% | 16.41% |
| Filipino English | 133 | — | 20.90% | 18.69% |
| Portuguese-Accented English | 133 | — | 21.63% | 18.90% |
| Indian English | 133 | — | 22.63% | 19.70% |
| East African English | 133 | — | 23.57% | 20.21% |
| Mexican-Accented English | 133 | — | 23.34% | 20.66% |
| Nigerian English | 133 | — | 25.10% | 22.73% |
| **Overall (All 7 Accents)** | **931** | **35.44%** | **22.40%** | **19.62%** |

---

## Architecture and Apple Silicon Performance

![Kirinki Three-Stage Core ML Pipeline](assets/kirinki_pipeline_architecture.png)

### Bundle Inventory (`77.46 MB` / `73.87 MiB` ZIP · `83.76 MB` / `79.88 MiB` Unpacked)

| File / Component | Unpacked Size | Precision / Quantization | Role |
|---|---:|---|---|
| `coreml/Preprocessor.mlmodelc` | 67.67 MiB | Mixed `lut4-pgc16` (60.9% params) + `lut6-pgc16` (39.1% params) | Mel spectrogram + fused FastConformer-110M v2 encoder (15 s windows; bit-exact vs. `Kirinki-110M.nemo`) |
| `coreml/Decoder.mlmodelc` | 3.78 MiB | Per-channel symmetric INT8 | 1-layer 640-hidden TDT prediction network |
| `coreml/JointDecision.mlmodelc` | 1.35 MiB | Per-channel symmetric INT8 | Lean TDT joint network (1,024 tokens + blank + 5 duration outputs) |
| `coreml/parakeet_vocab.json` | 0.01 MiB | JSON | 1,024-token SentencePiece vocabulary |
| `coreml/KirinkiEdit.mlmodelc` | 6.84 MiB | `lut4-pgc16` (vectorized STE 4-bit QAT) | 16-class word-edit tagger (`seq_len = 192`, `96.37%` val deletion F1, `0.047%` clean false-delete rate) |
| `coreml/kirinki_edit_vocab.txt` | 0.22 MiB | Text | Uncased BERT/Electra WordPiece vocabulary (30,522 entries) |
| `coreml/kirinki_edit_config.json` | <0.01 MiB | JSON | `seq_len = 192`, `default_delete_threshold = 0.65`, retention guard metadata |
| `offline_itn.py` | 0.03 MiB | Pure Python (Swift port in Auri) | Deterministic English ITN v2 (`0 MB` weights) |

### Hardware Telemetry *(v1 device measurements; identical graph and `mixed-lut4-lut6` quantization layout in v2)*

![Apple Silicon Real-Device Speed and Measured Core ML Runtime RAM](assets/apple_silicon_on_device_speed.png)

| Device | Compute Units | ASR Throughput (RTFx) | ASR p50 | Edit-14M p50 | ITN v2 p50 | Memory / Install Notes |
|---|---|---:|---:|---:|---:|---|
| **Apple Silicon Mac** (macOS) | `cpuAndNeuralEngine` | **514.2×** (dictation) / **377.6×** (LibriSpeech) | 35.0 ms | 1.13 ms | 0.15 ms | **27.3 MB** peak `phys_footprint` (`24.5 MB` steady, `94.1 MB` ANE offload, `96 ms` warm load in standalone Swift Core ML) |
| **iPhone 15 Pro** (A17 Pro, 8 GB RAM) | `cpuAndNeuralEngine` | **506.5× median** (`386.5×`–`541.5×`, 17–32 s clips) | 45.0 ms | 1.29 ms | 0.74 ms | **1.93 s** download + SHA-256 + unzip (`74.2 MB` ZIP); runs inside `AuriKeyboard` via ANE offload |
| **iPhone 15 Pro** (A17 Pro, background) | `cpuOnly` | **232.8× median** (`205.1×`–`243.7×`, 17–32 s clips) | 89.3 ms | 2.93 ms | 0.44 ms | 694 ms ASR load / 167 ms Edit load; zero Neural Engine contention in background |
| **iPhone 11 Pro** (2019, A13, 4 GB RAM) | `cpuOnly` | **72.0× median** (`66.5×`–`79.4×`, 17–32 s clips) | 288.5 ms | 8.14 ms | 0.65 ms | **3.98 s** download + SHA-256 + unzip; runs offline in-app on 4 GB A13; warm ASR reload `10.1 ms` |
| **Google Pixel 11** (Tensor G6, Android 17) | ARM64 NEON CPU (`3T` auto) | **81× median** (`92×` max) | 114 ms | 2.9 ms *(17 ms cold standalone)* | 0.15 ms | **46 MB** dirty RAM (`82.3 MB` read-only `mmap` `.kbin`, `75.7 MB` ZIP, `525 KB` Android library) |

### Core ML Runtime RAM Comparison (Apples-to-Apples Darwin `phys_footprint` + Total Memory)

Measured on Apple Silicon using a fresh standalone native Swift Core ML process ([`measure_coreml_ram.swift`](https://github.com/Feanor-Labs/kirinki/blob/main/benchmarks/measure_coreml_ram.swift), `1.64 MB` empty baseline, zero Python/UI overhead) loading all `.mlmodelc` components simultaneously and running forward inference while sampling Mach `TASK_VM_INFO` every 10 ms (warm ANE cache; full JSON in [`benchmarks/results/giant_ram_benchmark.json`](https://github.com/Feanor-Labs/kirinki/blob/main/benchmarks/results/giant_ram_benchmark.json)):

| Model (Core ML, Apple Silicon ANE) | Core ML Disk Size | Peak Jetsam RAM (`phys_footprint`) ↓ | ANE Offload (`neural_nofootprint`) | Peak Total Memory (`phys_footprint` + ANE / Res) ↓ | CPU-Only Peak `phys_footprint` ↓ | License |
|---|---:|---:|---:|---:|---:|---|
| **Kirinki-110M + Edit-14M** | **79.6 MB** *(74.2 MB ZIP)* | **27.3 MB** | **94.1 MB** | **121.4 MB** *(118.6 MB steady)* | **39.3 MB** | CC BY 4.0 / Apache-2.0 |
| OpenAI Whisper `tiny.en` *(12.8% WER)* | 73.1 MB | 26.0 MB | 80.0 MB | 106.0 MB | 28.2 MB | MIT |
| Auri v1 Core ML int8 *(prior 110M, no edit)* | 114.5 MB | 24.0 MB | 125.4 MB | 149.4 MB | 46.6 MB | CC BY 4.0 |
| `nvidia/parakeet-tdt_ctc-110m` *(stock FP16)* | 216.9 MB | 21.8 MB | 224.6 MB | 246.4 MB | 70.4 MB | CC BY 4.0 |
| Fluid Speech Mini *(no edit)* | 240.9 MB | 51.1 MB | 259.5 MB | 310.6 MB | 74.1 MB | Apache-2.0 |
| Bark 3.0 *(Core ML encoder only)*³ | 182.2 MB *(+10.7 MB CPU dec)* | 48.9 MB³ | 364.1 MB³ | 413.0 MB³ | 982.9 MB | CC-BY-NC-4.0 |
| NVIDIA Parakeet TDT `0.6B v3` *(FP16)* | 460.6 MB | 91.7 MB *(125.5 MB cold)* | 467.8 MB | 559.4 MB *(485.9 MB steady)* | 81.4 MB | CC BY 4.0 |
| Cohere Transcribe 2 Nano *(8-bit)* | 505.7 MB | 122.4 MB | 649.2 MB | 771.6 MB | 286.3 MB | Apache-2.0 |
| OpenAI Whisper `large-v3` *(FP16)* | 2,947.2 MB | 156.2 MB | 0.1 MB *(CPU fallback)* | 2,687 MB *(peak res)* | 121.3 MB | MIT |
| OpenAI Whisper `large-v3-turbo` *(FP16)* | 1,550.8 MB | 212.2 MB | 335.6 MB | 2,719 MB *(peak res)* | 203.8 MB | MIT |

> ³ `Bark 3.0`'s Core ML release exports only the encoder (`BarkEncoder.mlpackage`, compiled to `182.2 MB` `.mlmodelc`); its separate `10.7 MB` NumPy/CPU `decoder.npz` adds extra runtime RAM on top of `48.9 MB`, and `cpuOnly` fallback peaks at `982.9 MB`.

### Repository Formats Included

| Path | Format & Size | Target Platforms |
|---|---|---|
| `coreml/` & `coreml/kirinki-110m-v2-f88fb40a6f1ae65e.zip` | Mixed `lut4-pgc16`/`lut6-pgc16` Core ML v2 (`77.46 MB` / `73.87 MiB` ZIP · `83.76 MB` / `79.88 MiB` disk) | iOS 17+, iOS Keyboard Extensions, macOS 14+ (Apple Silicon ANE & CPU) |
| `portable/kirinki-110m-v2-719d142a0191ac46.zip` | Portable `.kbin` v1 container, Kirinki-110M v2 (`75.77 MB` / `72.26 MiB` ZIP · `82.32 MB` / `78.51 MiB` unpacked `kirinki-110m-v2.kbin`, combined 110M + Edit-14M, `0.0` diff vs. Core ML) | Android (`arm64-v8a`, `x86_64`), Linux, macOS via zero-dependency C++20/NEON runtime (`525 KB` library) |
| `onnx/` | INT8 ONNX Runtime (`encoder.int8.onnx`, `decoder.onnx`, `joint_decision.onnx`, `kirinki_edit.int8.onnx`, `mel_frontend.npz`) | Linux, Windows, Android, and WebAssembly (`onnxruntime-web`) |
| `Kirinki-110M.nemo` | FP16 STE-QAT NVIDIA NeMo checkpoint (`229.90 MB` / `219.25 MiB`, SHA-256 `93f4395f85cf375b46e4e0849684ce71e8b62edc14707390598b72ed917ea643`) | PyTorch / CUDA training, fine-tuning, and Open ASR Leaderboard evaluation (`ASRModel.from_pretrained("FeanorLabs/Kirinki-110M")`) |
| `pytorch_edit/` | Hugging Face `Safetensors` (`ElectraForTokenClassification`, `51.5 MB`) + tokenizer | Standard `transformers` inference & fine-tuning |

> **Backward compatibility:** Legacy v1 archives (`kirinki-110m-coreml.zip` and `portable/kirinki-110m-v1.zip`) remain on Hub `main` untouched so shipped `0.1.0` and `v0.2.0` SDK clients continue verifying SHA-256 checksums without interruption. Upgrade to [`Feanor-Labs/kirinki` `v0.3.0`](https://github.com/Feanor-Labs/kirinki) to pull the immutable v2 archives by default.

---

## Quickstart

### 1. Download from Hugging Face

```bash
# Option A: Download only the Apple Silicon Core ML v2 bundle + standalone scripts
hf download FeanorLabs/Kirinki-110M \
  --include "config.json" --include "coreml/*" \
  --exclude "coreml/*.zip" \
  --include "kirinki_transcribe.py" --include "kirinki_edit_inference.py" --include "offline_itn.py" \
  --local-dir ./kirinki

# Option B: Download the single 77.46 MB (73.87 MiB) Core ML v2 ZIP archive (+ config.json) and verify SHA-256
hf download FeanorLabs/Kirinki-110M coreml/kirinki-110m-v2-f88fb40a6f1ae65e.zip config.json --local-dir .
echo "f88fb40a6f1ae65eb5055b1cb0bf6b2566b343563fee6aa478f9ee2fc66bd355  coreml/kirinki-110m-v2-f88fb40a6f1ae65e.zip" | shasum -a 256 --check
unzip coreml/kirinki-110m-v2-f88fb40a6f1ae65e.zip -d ./coreml

# Option C: Download the 75.77 MB (72.26 MiB) Android / Portable .kbin v2 archive (82.32 MB unpacked kirinki-110m-v2.kbin)
hf download FeanorLabs/Kirinki-110M portable/kirinki-110m-v2-719d142a0191ac46.zip --local-dir .
echo "719d142a0191ac46a5f030460d5048e6e45138eb095f869c747cef5504ac2074  portable/kirinki-110m-v2-719d142a0191ac46.zip" | shasum -a 256 --check
unzip -q portable/kirinki-110m-v2-719d142a0191ac46.zip -d ./portable
```

### 2. Python Quickstart — End-to-End Audio Transcription on Apple Silicon (Zero PyTorch)

`kirinki_transcribe.py`, `kirinki_edit_inference.py`, and `offline_itn.py` run the full 3-stage pipeline (`WAV/M4A/MP3/FLAC -> Kirinki-110M -> Kirinki-Edit-14M -> Offline ITN v2`) directly on Apple Neural Engine with only `coremltools` and `numpy`:

```bash
pip install coremltools numpy

# End-to-end audio transcription + neural self-correction + ITN v2
python kirinki_transcribe.py --model-dir ./coreml --clean sample.wav
# Output:
# I'm on the checkout v2 feature branch. How do I undo my last git commit...
# [21.07s audio | ASR 58.1 ms (362.6x RTFx) | Edit 2.21 ms | ITN 0.50 ms]

# Standalone Stage-2 self-correction + ITN on existing text
python kirinki_edit_inference.py --model-dir ./coreml --itn \
  "Um, meet me at seven, actually eight thirty on v four point two."
# Output:
# Meet me at 8:30 on v4.2.
# [1.25 ms on Apple Neural Engine]
```

Or load the source PyTorch/NeMo checkpoints on Linux/CUDA:

```python
import nemo.collections.asr as nemo_asr
from transformers import AutoModelForTokenClassification, AutoTokenizer

# Stage 1: Root FP16 STE-QAT NeMo checkpoint (229.90 MB / 219.25 MiB)
asr = nemo_asr.models.ASRModel.from_pretrained("FeanorLabs/Kirinki-110M")
# Or from a local download of Kirinki-110M.nemo:
# asr = nemo_asr.models.EncDecHybridRNNTCTCBPEModel.restore_from("Kirinki-110M.nemo")

# Stage 2: Standard Hugging Face Safetensors token classifier (16 edit labels)
tok = AutoTokenizer.from_pretrained("FeanorLabs/Kirinki-110M", subfolder="pytorch_edit")
edit_model = AutoModelForTokenClassification.from_pretrained("FeanorLabs/Kirinki-110M", subfolder="pytorch_edit")
```

### 3. Swift Quickstart (iOS, Keyboard Extensions & macOS)

Stage 1 (`Preprocessor.mlmodelc`, `Decoder.mlmodelc`, `JointDecision.mlmodelc`, `parakeet_vocab.json`) follows the standard 3-model fused-encoder `AsrModels` TDT layout used by `FluidAudio` / `AuriSpeechRuntimeCore`. Load Stage 2 (`KirinkiEdit.mlmodelc`) directly with Apple's `CoreML` framework:

```swift
import CoreML

let config = MLModelConfiguration()
// Use .cpuOnly in-app on 4 GB A13 devices or when running backgrounded;
// use .cpuAndNeuralEngine on macOS and 6 GB+ iPhones (including keyboard extensions).
config.computeUnits = .cpuAndNeuralEngine

let editModel = try MLModel(
    contentsOf: bundleDirectory.appendingPathComponent("KirinkiEdit.mlmodelc"),
    configuration: config
)

// Inputs: int32 [1, 192] input_ids + attention_mask (WordPiece uncased, CLS=101, SEP=102)
// Output: "logits" float16/float32 [1, 192, 16]
// Class 0 = DELETE (apply only when softmax_prob[0] >= 0.65)
// Classes 1..15 = KEEP with (case_mode in {as_is, cap, lower} x punct in {orig, "", ",", ".", "?"})
```

For production iOS keyboard integration, gate deletions with `deleteThreshold = 0.65` and a short retention guard (rejecting outputs that drop more than ~35% of words unless an explicit repair cue such as `"actually"` / `"wait no"` / `"sorry"` is present).

### 4. Android Quickstart (Kotlin / Gradle & C++20 NEON)

Add `implementation("ai.feanorlabs:kirinki-android:0.3.0")` (`525 KB` native `arm64-v8a` library from [`Feanor-Labs/kirinki`](https://github.com/Feanor-Labs/kirinki)):

```kotlin
import ai.feanorlabs.kirinki.*

// Downloads portable/kirinki-110m-v2-719d142a0191ac46.zip (75.77 MB ZIP -> 82.32 MB kirinki-110m-v2.kbin) with SHA-256 verification
val kbin = KirinkiAndroid.ensureModelDownloaded(applicationContext, KirinkiModel.EN_110M)

// Full 3-stage pipeline: Kirinki-110M + Kirinki-Edit-14M + Offline ITN v2 (81x median / 92x max on Pixel 11, 46 MB dirty RAM)
Kirinki110MTranscriber(kbin, KirinkiRuntimeConfig.mainApp()).use { asr ->
    val result = asr.transcribe(pcm16 = recordedPcm16, mode = TranscriptMode.CLEAN, applyItn = true)
    println(result.text)
}

// Standalone Kirinki-Edit-14M on the same .kbin (demand-pages only edit weights; 17 ms cold standalone on Pixel 11)
KirinkiEditTagger(kbin).use { editor ->
    println(editor.edit("Um, meet me at seven, actually eight thirty on v four point two.", applyItn = true))
}
```

---

## Training and Quantization Recipe

- **Acoustic Adaptation (`Kirinki-110M` v2):** Starts from `nvidia/parakeet-tdt_ctc-110m` and runs **3,000 audio hours** of Clean-Teacher / Noisy-Student knowledge distillation from `nvidia/parakeet-tdt-0.6b-v2` (dual-layer hidden alignment + hybrid `0.7*TDT + 0.3*CTC`, permissive `CC-BY-4.0`/`CC0-1.0`/`Apache-2.0` English corpora with zero Open ASR test contamination, plus real RIR, MUSAN, and babble augmentation). We then initialize from a **20% WiSE-FT weight soup** (`0.80 × KD + 0.20 × base nvidia/parakeet-tdt_ctc-110m`) and run **800 audio hours** of closed-loop Straight-Through Estimator (STE) `mixed-lut4-lut6` QAT with locked BatchNorm (`0.0` drift) and frozen FP self-distillation, exporting the `229.90 MB` (`219.25 MiB`) FP16 `Kirinki-110M.nemo` checkpoint.
- **Mixed-Precision Core ML Palettization:** Exported with `coremltools 9.0` using per-grouped-channel lookup tables (`group_size = 16`): `lut4-pgc16` on `101` middle Conformer feed-forward and attention linear projections (`60.9%` of encoder parameters) and `lut6-pgc16` on `72` sensitive edge/conv projections (`39.1%`), plus per-channel symmetric INT8 on the TDT prediction network and lean joint head. Because STE-QAT snaps weights onto exact FP16 `pgc16` centroids, all `101/101` `lut4` and `72/72` `lut6` encoder tensors in `Preprocessor.mlmodelc` match `Kirinki-110M.nemo` with **`0.0` max absolute difference**.
- **Non-Autoregressive Self-Correction (`Kirinki-Edit-14M`):** Fine-tuned `google/electra-small-discriminator` as a 16-class word-edit tagger (`seq_len = 192`) on curated real disfluency datasets and synthetic mid-sentence repair pairs, using vectorized Straight-Through Estimator (STE) `lut4-pgc16` quantization-aware training so 4-bit Core ML export preserves `96.37%` validation deletion F1 and a `0.047%` false-delete rate on clean prose.
- **Deterministic Formatting (`OfflineITNFormatter`):** Pure Swift and standalone Python rule engine covering cardinal/ordinal numbers, currencies, percentages, times, dates, software versions, phone numbers, invoice IDs, and domain paths with zero model weight overhead.

---

## Limitations

- **English only:** Both `Kirinki-110M` and `Kirinki-Edit-14M` are English-only models. Non-English dictation requires a separate language bundle.
- **No generative word correction:** By design, `Kirinki-Edit-14M` can only delete, keep, recapitalize, or re-punctuate words produced by `Kirinki-110M`. If stage-1 ASR mishears a proper noun or homophone (`"spare key"` → `"Spirake"`, `"git"` → `"get"`), stage 2 cannot rewrite it into a new word.
- **Complex multi-clause rewrites:** Long-range structural revisions (for example, re-ordering clauses across two sentences or recomputing arithmetic from a changed premise) remain harder for a 14M token tagger than for a large autoregressive LLM.
- **Heavy background noise:** Under severe synthetic acoustic degradation (`URGENT 2024 Noisy`: `14.52%` WER in v2 official HF Jobs H200 NeMo; `15.70%` in v1 Core ML ANE), larger 600M–2.5B parameter encoders maintain a clear advantage.
- **15-second Core ML windowing:** `Preprocessor.mlmodelc` uses a fixed 15-second (`240,000` sample) window for ANE compilation speed; longer recordings should be segmented with 2-second overlap stitching.

---

## License and Attribution

This bundle contains two models under their respective upstream permissive licenses (see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE)):

- **`Kirinki-110M`** (`Preprocessor.mlmodelc`, `Decoder.mlmodelc`, `JointDecision.mlmodelc`, `parakeet_vocab.json`): Licensed under **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**, derived from [`nvidia/parakeet-tdt_ctc-110m`](https://huggingface.co/nvidia/parakeet-tdt_ctc-110m) by NVIDIA Corporation.
- **`Kirinki-Edit-14M`** (`KirinkiEdit.mlmodelc`, `kirinki_edit_vocab.txt`, `kirinki_edit_config.json`) and standalone inference/ITN code (`kirinki_edit_inference.py`, `offline_itn.py`): Licensed under **[Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)**, derived from [`google/electra-small-discriminator`](https://huggingface.co/google/electra-small-discriminator) by Google Research.

Both licenses allow commercial and non-commercial use with attribution.

---

## Citation

```bibtex
@misc{feanorlabs2026kirinki,
  title        = {Kirinki-110M + Kirinki-Edit-14M: A 74 MB On-Device English Dictation Stack for Apple Silicon and iOS Keyboard Extensions},
  author       = {Feanor Labs},
  year         = {2026},
  howpublished = {\url{https://huggingface.co/FeanorLabs/Kirinki-110M}},
  note         = {Core ML FastConformer-TDT-CTC ASR + Non-Autoregressive 16-Class Word-Edit Tagger + Deterministic Offline ITN}
}
```
