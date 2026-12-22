#!/usr/bin/env bash
# Free, offline voice set-up. Safe to re-run; does nothing when everything is there. No account, key or payment.
#   PY_DIR and KOKORO_DIR choose other folders.
set -euo pipefail
V=${PY_DIR:-$HOME/.bkp/py}; K=${KOKORO_DIR:-$HOME/.bkp/kokoro}
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing: apt-get install -y ffmpeg"; exit 1; }
[ -x "$V/bin/python" ] || { command -v uv >/dev/null && uv venv -q "$V" || python3 -m venv "$V"; }
if ! "$V/bin/python" -c "import kokoro_onnx, faster_whisper, soundfile, numpy, edge_tts" 2>/dev/null; then
  P="kokoro-onnx faster-whisper soundfile numpy edge-tts"
  if command -v uv >/dev/null; then uv pip install -q -p "$V/bin/python" $P; else "$V/bin/pip" install -q $P; fi
fi
mkdir -p "$K"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$K/$f" ] || { curl -fsSL --retry 3 -o "$K/$f.part" "$R/$f" && mv "$K/$f.part" "$K/$f"; } &
done; wait
[ -s "$K/kokoro-v1.0.onnx" ] && [ -s "$K/voices-v1.0.bin" ] || { echo "voice model download failed"; exit 1; }
echo "voice tools ready: $V/bin/python, $K"
