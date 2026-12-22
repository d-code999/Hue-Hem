#!/usr/bin/env bash
# Installs the studio's free, open-source toolbox. Idempotent and safe to re-run at the start of any bot session.
# Every tool here is free (MIT, BSD, Apache or Unlicense). Licences and uses: tools/CATALOG.md
set -u
log(){ echo "[tools] $*"; }
need_apt=()
command -v ffmpeg >/dev/null || need_apt+=(ffmpeg)
dpkg -s libcairo2-dev libpango1.0-dev >/dev/null 2>&1 || need_apt+=(libcairo2-dev libpango1.0-dev pkg-config)
if [ ${#need_apt[@]} -gt 0 ]; then
  (apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq "${need_apt[@]}") >/dev/null 2>&1 \
    && log "apt ok: ${need_apt[*]}" || log "apt FAILED: ${need_apt[*]}"
fi
CORE="trendspyg yt-dlp scenedetect[opencv-headless] auto-editor youtube-comment-downloader faster-whisper rembg[cpu] pydub"
pip install -q --upgrade $CORE >/dev/null 2>&1 && log "core python tools ok" || log "core python tools: some FAILED (re-run with output)"
# Manim: optional, heavier
if [ "${WITH_MANIM:-1}" = "1" ]; then
  # system pip can't build manim's 'srt' dependency (patched setuptools), so it gets its own venv
  if ! command -v manim >/dev/null; then
    (python3 -m venv /opt/manim && /opt/manim/bin/pip install -q --upgrade pip setuptools && /opt/manim/bin/pip install -q manim \
      && ln -sf /opt/manim/bin/manim /usr/local/bin/manim) >/dev/null 2>&1 && log "manim ok" || log "manim FAILED"
  fi
fi
# Heavy models (whisperX, demucs) download only on request: WITH_HEAVY=1
if [ "${WITH_HEAVY:-0}" = "1" ]; then
  pip install -q whisperx demucs >/dev/null 2>&1 && log "whisperx+demucs ok" || log "whisperx/demucs FAILED"
fi
bash "$(dirname "$0")/install_studio_skills.sh" || log "studio skills FAILED"
bash "$(dirname "$0")/../skill/cinematic-audio-director/scripts/setup.sh" >/dev/null 2>&1 && log "✓ narration voice (Kokoro, offline)" || log "✗ narration voice: run skill/cinematic-audio-director/scripts/setup.sh to see why"
for c in yt-dlp scenedetect auto-editor youtube-comment-downloader manim; do command -v $c >/dev/null && log "✓ $c" || log "✗ $c"; done
python3 -c "import trendspyg, faster_whisper, rembg" 2>/dev/null && log "✓ trendspyg faster_whisper rembg" || log "✗ a python import failed"
