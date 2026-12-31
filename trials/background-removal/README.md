# Background removal trials

Person-matting and background-blur trials: BreadGenie/dodo MicroMatte-v3 (CPU and WebGPU), BiRefNet base/lite/matting, withoutBG Open Weights v4, BRIA RMBG-1.4, Robust Video Matting (MobileNetV3), the Cloudflare RealtimeKit background-blur review, and Discourse Live's MediaPipe selfie segmentation. Measurements and decisions are in [../model-trials.md](../model-trials.md).

- `scripts/` — matting benchmark scripts.
- `out/` — generated masks and composites.