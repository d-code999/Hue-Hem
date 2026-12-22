# Toolkit: free tools only, and which tool does which job

Paths are on the cloud container. If one is missing (new container), the environment setup script reinstalls the
core tools. Otherwise reinstall with the command given.

## Pick the pipeline
| Job | Use | Where |
|---|---|---|
| Pinny / mascot 3D reel (9:16) | Three.js `scene.html` + Playwright `render.js`, lines → env.json → words.py → mix.py → subs.py | `/home/user/hueandhem/daily/<slug>/` (copy the newest, e.g. `santa2`) |
| 2D cut-out family drama (parenting) | autorig → Puppet → scene_kit Track keyframes → 4 parallel chunks → ffmpeg | `/home/user/parenting/puppet/` |
| Body and face performance capture | MediaPipe pose, face and hand landmarkers (she acts each line on phone video, then the puppet copies it) | `~/.bkp/mp` (py3.12), models `~/.bkp/models/*.task` |
| Lip sync | Rhubarb 1.14 `-f json --extendedShapes GHX`, giving 9 mouth shapes per character | `~/.bkp/rhubarb/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb` |
| Documentary or explainer "evidence board" film | **cinematic-film** skill (Skia; word-timed stamps, maps, captions, synthesized sound effects) | skill `cinematic-film`; python `~/.bkp/mp/bin/python` has skia |
| Motion graphics, kinetic text, captions, explainers | **Remotion** skills (React → MP4) | skills `remotion-*`; free for individuals and teams of up to 3 |
| Idea → whole video (research, script, TTS, stock, subtitles) | **OpenMontage** (free path: Piper TTS, Archive.org, NASA, Wikimedia; Pexels and Pixabay keys are free) | `/home/user/tools/OpenMontage` (`.venv`, `remotion-composer`), playbooks in `skills/creative/*.md` |
| Real sound design (sourcing, licence audit, mix, QA) | **earshot** + `real-sound` skill | skills `earshot` + `real-sound`; python `~/.bkp/earshot/bin/python` (or `/home/user/tools/earshot/.venv/bin/python`). `earshot make` builds 922 free CPU sound designs (taps, whooshes, foley, ambience) |
| Dub or translate (Hindi ↔ English) | VideoLingo (needs an LLM key; use only if a free key is available) | `/home/user/tools/VideoLingo` (not installed) |
| Website (huenhem.com redesign) | Design skills: `frontend-design`, `design-taste-frontend`, `hallmark`, `impeccable`, `unslop`, `ui-ux-pro-max`, `emil-design-eng`, `gsap-*`, `animate`; spec-kit `specify` for the plan | `~/.claude/skills`, `specify` CLI |
| Memory and knowledge base | obsidian-wiki plugin (`/obsidian-wiki:wiki-capture`, `wiki-query`) | Claude Code plugin |
| Token savings across sessions | TokenEconomizer plugin (learns repo facts, prunes unused tools; feedback only if she opts in) | Claude Code plugin |

## Voices
- **Chatterbox** (`~/.bkp/tts`, py3.11): `ChatterboxTTS.from_pretrained(device="cpu").generate(txt, exaggeration=, cfg_weight=)`.
  Pinny uses the default male voice, which she approved. Shape emotion with exaggeration (0.3 calm to 0.8 big), plus
  rubberband pitch and tempo per character, EQ, and a short echo for a "voice from above".
- **Kokoro** (`~/.bkp/py`): quick, light English and Hindi voices. Drive it with `cinematic-audio-director/scripts/narrate.py` for directed pauses and word timings.
- **Seed-VC** (`~/.bkp/vc`, `~/.bkp/seed-vc`): converts *her acted Hindi recording* into each character's voice while
  keeping her emotion and timing. This is the best route for parenting dialogue.
- **Indic Parler-TTS** (`~/.bkp/parler`): good Hindi TTS, but gated. It needs her Hugging Face account and a token (ask with
  request_credential for huggingface.co).
- **faster-whisper**: word timestamps for captions and for timing gestures and stamps to words.

## Images and video generation
- vidIQ MCP: images cost 12 credits. **Only free credits** (about 30 left until 2027-01-15). Never buy.
- Real photos: Wikimedia Commons (`cinematic-film/scripts/fetch_commons.py` checks licences), Pexels, Pixabay, Unsplash.
- Gemini key: she pasted one in chat; it is stored only in the session scratchpad. Never echo it. Advise her to rotate it.

## Craft numbers worth keeping (from OpenMontage and earshot playbooks)
- Shorts: the hook in the first second, a pattern interrupt every 2–4 s (58% vs 41% retention), 180–200 words per minute for fast
  formats and about 150 for storytelling. On-screen text in the top 40%, 3–5 words, a 0.2–0.3 s pop entrance.
- Sound: whoosh 10–20 ms *before* the cut, peaking at the biggest visual change. Duck music 6–12 dB under the voice. Cut
  music at 2–4 kHz to make room for speech. Voice chain: high-pass at 80–100 Hz, EQ, compression, de-ess at 6–8 kHz, limiter at −1.5 dBTP.
- Cinematic-film rules: one hero per line, hits land on the spoken word, show a phrase in one place only, and nothing invented that
  looks real.

## Pinny HD (default from 2026-12-16)
- Start from `/home/user/hueandhem/daily/shirt1/` (newest; or `myth1`). Pipeline: voice.py (Chatterbox, codes P/E/X/R/M1-M4)
  → master (highpass, compressor, loudnorm -16) → env.json (RMS per frame) → words.py → Rhubarb
  `rhubarb -f json --extendedShapes GHX -d dialog.txt -o cues.json vo.wav` → mix.py → subs.py → render.js (4 chunks, 1080)
  → ffmpeg with `ass=…:fontsdir=fonts`. About 75 frames a minute on 4 chunks.
- Scene cards: TEXTC (big text), SWC (colour swatches), PHOTO (image + caption + credit).
- Outfit visuals with no licence risk: canvas flat-lay illustrations, `shirt1/flatlay/fl.html` (shirt, trousers, skirt,
  sweater with collar out, coat, shoes, accessories). Real photos: Wikimedia via `hueandhem/tools/wm_get.py`, or Pexels once
  she adds a free key as a Network secret (host api.pexels.com, header Authorization, raw key, no Bearer).

## Lemo-Opuscar (installed 2026-12-16)
- 99 code-made film styles; skill `lemo-opuscar`, library `~/lemo-opuscar`. Core deps done; voice/music tiers:
  `sh ~/lemo-opuscar/plugin/skills/lemo-opuscar/scripts/setup.sh deps voice music` when a film needs them.
- Needs ffmpeg 7: run films with `PATH=~/.bkp/ff7/bin:$PATH` (static 7.0.2; system ffmpeg stays 6.1 for the Pinny pipeline).
- Render frames as JPEG (quality 93), never PNG: 1080 PNG frames are 3 MB each and filled the disk once.

## Artifacts (her libraries; all private to her)
- **Video style guide** (this skill as a page; republish when rules change; slug b38df380-c68f-46c4-9f19-3350cde18f6e): https://claude.ai/artifact/PAz8TX7MeAABzzYyng1ki9
- Explainer Motion Kit https://claude.ai/artifact/PVPRjwDbL2GBnynf65Bx67
- Collage Motion Kit https://claude.ai/artifact/CRuRRJ9bFpb8DqkTWH3k1C
- Product Motion Kit https://claude.ai/artifact/6njaZvZH1mcfEYSVCUm2RJ
- Art Style Library https://claude.ai/artifact/SY19ZxgJiPDETYQ9zTQU4M
- Lookbook flip template https://claude.ai/artifact/M46mXFnWDa3bKJ6ppVGJ4Q
- Psychology of Buying visual board https://claude.ai/artifact/8iMcUiuKEzJxmNxkkWzSED
- The Munsell Orange https://claude.ai/artifact/1a8DAnGih65CYF9Xe7UiP9
- Hue & Hem 10k plan https://claude.ai/artifact/XYC6rsSKueHYPj7y8E9uT7

## Rules for tools
- Review any new third-party skill before installing; skills run with full permissions.
- Don't download YouTube or Instagram videos by workaround; the session blocks it. Ask her to attach the files.
- Never put her email or personal details in requests to outside services.
