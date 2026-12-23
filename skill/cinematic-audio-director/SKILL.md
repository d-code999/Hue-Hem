---
name: cinematic-audio-director
description: "Narration, audio pacing and sound director for every Hue & Hem and Boyneedstoknow video. Turns a script into a directed voice performance with exact pauses, word timings, captions, ducked music, placed sound effects, a mastered mix and a separate audio-pacing check, using only free tools (Kokoro, Whisper, FFmpeg, optional Edge TTS) or the owner's own recording. Use it whenever a video, reel, Short, episode, film or documentary needs a voice, voiceover, narration, dubbing, music, sound effects or a mix, and when someone says the voice is flat, robotic, rushed, monotone, too loud or badly paced, or asks for pauses, narration, sound design or Hindi/English voice. Called by cinematic-storytelling-director."
---

# Cinematic audio director

Direct the voice like an actor, not a text reader. A listener should be able to follow and feel the story with the picture switched off. Audio is recorded **before** the picture, and the picture is cut to it.

`video-taste` and `brief/PERFORMANCE_PLAYBOOK.md` outrank this file.

## Free only
Qwen3-TTS and Chatterbox (acted voices, offline), Kokoro (guide track; it reads rather than tells), faster-whisper (word timing) and FFmpeg run on this machine. Edge TTS is free but sends the script text to Microsoft and is unofficial, so use it only when Kokoro's voice doesn't suit and the script isn't private. No ElevenLabs, OpenAI or vidIQ voices, even if a key or credits exist, without Divya's explicit yes. Set-up on a new machine: `bash scripts/setup.sh`.

## Order of work
Paths below are relative to this skill; `PY=~/.bkp/py/bin/python`.

0. **For any story, read `tell-it-like-a-friend` first.** It decides phrasing, takes and pauses, and Divya hears the voice alone before animation.
1. **Mark up the script.** Give every line a `job`: setup, build, turn, reveal, land or section. If nothing is a turn or reveal, send the script back; no voice can save it.
2. **Direct it.** Read `references/performance.md`. For each line write how it should be said and why, then set speed, pitch, emphasis and pause. Save as `performance.json` (format: top of `scripts/narrate.py`; worked example: `examples/bombay-time/performance.json`).
3. **Cast.** Record the same two lines (the hook and the turn) in 2 or 3 voices. In an interactive session, let Divya pick; otherwise use the series voice in `video-taste/references/brands.md`. Their own recorded voice beats any synthetic one: put the file in `take`.
4. **Record.** `$PY scripts/narrate.py performance.json --out build/audio`. Gives `narration.wav`, `timing.json`, `captions.srt`. Fix any line whose match is under 85%: spell numbers and names the way they sound in `spoken`. Unchanged lines are reused, so iterate freely.
5. **Pace it.** Read `references/pacing.md`, then run `$PY scripts/pacing_qa.py --audio build/audio`. This is its own stage: pass it before any picture is made, because moving a pause later moves every shot after it.
6. **Picture.** Hand `timing.json` to the animator. Every cut, reveal and caption reads its times; nobody types seconds by hand.
7. **Sound.** Read `references/sound-design.md`. Place music cues and effects against words in `mix.json`, then `$PY scripts/mix.py mix.json --audio build/audio --out build/audio/mix.wav --video film.mp4 --mux final.mp4`.
8. **Check the finished film.** `$PY scripts/pacing_qa.py --audio build/audio --mix build/audio/mix.wav --video final.mp4`. Fix every FAIL; fix or explain every WARN in the pack.

## What the check can and cannot tell you
It measures pace, pause shape, silence before reveals, dead air, pronunciation, voice against music, loudness, clipping and sync. It cannot hear whether a line moves anyone. Never claim the emotion "sounds right": say what was measured, and ask a person to listen once on a phone.

## Reference map
| Read | When |
|---|---|
| `references/performance.md` | directing lines, Hindi, own recordings |
| `references/pacing.md` | setting pauses and fixing pacing warnings |
| `references/sound-design.md` | music, ambience, effects, levels |
| `references/credits.md` | sources and licences |
| skills `voice-direction`, `brainkit-voice` | deeper casting or accent questions (ideas only; their recording scripts are paid) |
| skill `sound-design` | finding a track's tempo, key or drop; editing music on the bar; synthesised foley |
| skills `earshot`, `real-sound` | sourcing or making effects |
