# Model trials

Open model trials and measurements, organised by what is tested. This directory is generic across consuming projects: products keep their implementations and point here for trial evidence. The full dated evidence log is [model-trials.md](model-trials.md); the table below indexes the subject areas and shared material.

## Subjects

| Subject | Scope | Artifacts |
| --- | --- | --- |
| [Speech recognition](speech-recognition/) | ASR models, language coverage, diarization, speaker attribution | scripts, cards |
| [Text-to-speech](text-to-speech/) | TTS, voice cloning, streaming synthesis | scripts, cards, outputs |
| [Speech enhancement](speech-enhancement/) | Voice isolation, semantic VAD, separation, turn detection | scripts, cards, outputs |
| [Speech-to-speech](speech-to-speech/) | Full-duplex spoken-dialogue models | cards |
| [Translation](translation/) | Offline machine-translation trial | scripts |
| [Background removal](background-removal/) | Person matting and background blur | scripts, outputs |
| [Person tracking](person-tracking/) | Face/body tracking and re-identification components | scripts, requirements |
| [Talking-head](talking-head/) | Avatar and talking-head rendering | scripts, cards, outputs |

The evidence includes the trials for speech recognition (Peel Listen 1, TinyASR, Kirinki, Whistle, Odesa-1 Mini, dots.scribe, Cohere Transcribe, Parakeet, Earlybird, Rumble-2-Flash, Underdog Bark, Trelis ASR/Tiron, Voxtral), text-to-speech (NeuTTS, Trelis TTS 1/2, Inflect v3, Reverb-TTS, ZONOS3-Mini, Audio8-TTS, VelvetVoice, Voxtral TTS, Underdog Woof, Echo-Air, atlas-tts, LongCat-AudioDiT2), speech enhancement (Inworld Voice Isolator, Trelis voice-isolator, SAVA), speech-to-speech (Haru, LLaDA3.0-Live, MiniCPM-o, AmphionLive, open-cuddle), translation (NLLB-200), background removal (dodo MicroMatte-v3, BiRefNet, withoutBG, BRIA RMBG, RVM, MediaPipe Selfie), person tracking (PHALP++), and talking-head avatars (ampixa/talkinghead).

## Shared material

- [fixtures/](fixtures/) — shared audio clips used by trial scripts (Genesis reading clips and shared-microphone clips).
- [samples/](samples/) — fixture samples and expected outputs, with their full Git history preserved from the former companion samples repository.
- [commons-licensing/](commons-licensing/) — commons-licensed audit (`commons-licensed-audit.json`), audit script, model licence texts, and Hugging Face metadata.
- [research/](research/) — background research: real-time speaker-effects findings and the speaker-effects proposal.

Heavy working caches are not committed: `caches/`, `hf/`, `models/`, `repos/`, `uv-cache/`, and `venv/` are ignored symlinks to `/Volumes/Kingstons/Cache/democratic-analysis-trials`. Scripts use `/Users/balupton/Projects/vibes/democratic-analysis/trials` as their trial root.