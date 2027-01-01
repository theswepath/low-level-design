#!/usr/bin/env bash
# Get a fresh cloud session ready to make a lesson. Safe to run again.
set -euo pipefail
cd "$(dirname "$0")/.."
for t in java javac go g++ python3 ffmpeg ffprobe; do command -v $t >/dev/null || { echo "missing: $t"; exit 1; }; done
[ -n "${CHROME:-}" ] || command -v google-chrome >/dev/null || python3 -m playwright --version >/dev/null 2>&1 || true
pip install -q --break-system-packages -r pipeline/requirements.txt
mkdir -p .cache/asr
if ! .cache/voice-env/bin/python -c "import chatterbox.tts" 2>/dev/null; then
  python3 -m venv .cache/voice-env
  .cache/voice-env/bin/pip install -q -r pipeline/voice-requirements.txt
  .cache/voice-env/bin/pip install -q --no-deps chatterbox-tts==0.1.7 s3tokenizer==0.3.0 conformer==0.3.2 resemble-perth==1.0.1
fi
if [ ! -d .cache/asr/sherpa-onnx-whisper-base.en ]; then
  cd .cache/asr
  curl -fsSL -o whisper-base.en.tar.bz2 \
    https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2
  sha256sum -c ../../pipeline/asr.sha256
  tar xjf whisper-base.en.tar.bz2 && rm whisper-base.en.tar.bz2
fi
[ -f .cache/voice-recording.m4a ] || echo "NEXT: copy voice-recording.m4a from the owner's Drive folder to .cache/voice-recording.m4a"
echo ready
