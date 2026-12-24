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
# Craft crew plugins (skill/one-take-story/references/craft_crew.md)
command -v espeak-ng >/dev/null || (apt-get update -qq && apt-get install -y -qq espeak-ng) >/dev/null 2>&1 || log "espeak-ng FAILED"
if command -v claude >/dev/null; then
  for x in "jtydhr88/screenwriting-skills screenwriting@screenwriting-skills" "melodic-software/claude-code-plugins speech@melodic-software"; do
    set -- $x
    (claude plugin marketplace add "$1" && claude plugin install "$2"; claude plugin enable "$2"; claude plugin list | grep -q "$2") >/dev/null 2>&1 && log "$2 ok" || log "$2 FAILED"
  done
fi
# Hand-drawn film skill (MIT): whole-pose drawing, onion skins, motion review. Pinned to the commit we read.
HDF="$HOME/.claude/skills/hand-drawn-film"; HDF_REV=c4e600c
if [ ! -e "$HDF" ]; then
  T=$(mktemp -d); (git clone -q https://github.com/anzal1/hand-drawn-film "$T/h" && git -C "$T/h" checkout -q "$HDF_REV" && mkdir -p "$HOME/.claude/skills" && rm -rf "$T/h/.git" && cp -r "$T/h" "$HDF" \
    && cd "$HDF/scripts" && npm ci --no-audit --no-fund --ignore-scripts) >/dev/null 2>&1 && log "✓ hand-drawn-film" || log "✗ hand-drawn-film"
fi
# The cloud runs as root, where Chrome needs --no-sandbox: CHROME=~/.local/bin/film-chrome node render.mjs film.html
if [ -x /opt/pw-browsers/chromium ] && [ ! -e "$HOME/.local/bin/film-chrome" ]; then mkdir -p "$HOME/.local/bin"; printf '#!/bin/sh\nexec /opt/pw-browsers/chromium --no-sandbox "$@"\n' > "$HOME/.local/bin/film-chrome"; chmod +x "$HOME/.local/bin/film-chrome"; fi
bash "$(dirname "$0")/../skill/cinematic-audio-director/scripts/setup.sh" >/dev/null 2>&1 && log "✓ narration voice (Kokoro, offline)" || log "✗ narration voice: run skill/cinematic-audio-director/scripts/setup.sh to see why"
for c in yt-dlp scenedetect auto-editor youtube-comment-downloader manim; do command -v $c >/dev/null && log "✓ $c" || log "✗ $c"; done
python3 -c "import trendspyg, faster_whisper, rembg" 2>/dev/null && log "✓ trendspyg faster_whisper rembg" || log "✗ a python import failed"
