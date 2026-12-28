#!/bin/bash
# curl-based HF file download with retries (hf_hub_download gets 404s on this network)
# usage: curl-download.sh <relative-path-in-repo>  -> prints local file path
set -e
REPO_PATH="$1"
OUT="$HOME/.cache/sumba-tts/piper-voices/$REPO_PATH"
mkdir -p "$(dirname "$OUT")"
for attempt in 1 2 3 4 5; do
  if curl -sL --fail --max-time 300 --retry 2 -C - -o "$OUT" "https://huggingface.co/rhasspy/piper-voices/resolve/main/$REPO_PATH"; then
    echo "$OUT"; exit 0
  fi
  sleep $((attempt * 5))
done
exit 1
