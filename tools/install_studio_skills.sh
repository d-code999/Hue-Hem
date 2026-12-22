#!/usr/bin/env bash
# Puts every skill in this repo into ~/.claude/skills so any Claude session on this machine can use it. Safe to re-run.
set -eu
R=$(cd "$(dirname "$0")/.." && pwd); D=${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}; mkdir -p "$D"; n=0
for s in "$R"/skill/third_party/*/ "$R"/skill/*/; do
  s=${s%/}; [ -f "$s/SKILL.md" ] || continue
  t="$D/$(basename "$s")"
  [ -e "$t" ] && [ "$(realpath "$t")" = "$(realpath "$s")" ] && continue   # already linked to this repo
  mkdir -p "$t"; cp -r "$s/." "$t/"; n=$((n+1))
done
echo "[skills] $n installed in $D; start every video with cinematic-storytelling-director"
