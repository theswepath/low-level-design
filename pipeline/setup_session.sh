#!/usr/bin/env bash
# Get a fresh cloud session ready to make a lesson. Safe to run again.
set -euo pipefail
cd "$(dirname "$0")/.."
for t in java javac go g++ python3 ffmpeg ffprobe; do command -v $t >/dev/null || { echo "missing: $t"; exit 1; }; done
[ -n "${CHROME:-}" ] || command -v google-chrome >/dev/null || python3 -m playwright --version >/dev/null 2>&1 || true
pip install -q --break-system-packages -r pipeline/requirements.txt
mkdir -p .cache/kokoro .cache/asr
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -f ".cache/kokoro/$f" ] || curl -fsSL -o ".cache/kokoro/$f" \
    "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
(cd .cache/kokoro && sha256sum -c ../../pipeline/kokoro.sha256)
if [ ! -d .cache/asr/sherpa-onnx-whisper-base.en ]; then
  cd .cache/asr
  curl -fsSL -o whisper-base.en.tar.bz2 \
    https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2
  sha256sum -c ../../pipeline/asr.sha256
  tar xjf whisper-base.en.tar.bz2 && rm whisper-base.en.tar.bz2
fi
echo ready
