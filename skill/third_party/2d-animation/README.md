# 2D Animation

Make any 2D animation video from an idea, a script, or a story. Give it a brief and get a frame-exact MP4 that is ready for YouTube.

This skill is general. It is not tied to one character, one story, or one style. The same character, the same look, and the same voice can be reused across many videos.

## What it makes

- **Talking character video** — a character speaks on camera, with lip-sync from a voice file.
- **Silent story video** — a story told only with movement, acting, and sound. No dialogue.
- **Explainer / motion graphics video** — clean vector motion, kinetic type, and diagrams.
- **Hand-drawn cartoon** — a hand-drawn look, written as code or drawn frame by frame.

Pick one type per video. Pick one renderer per video. The skill tells you how to choose.

## Install

### Claude Code

```sh
claude plugin marketplace add <your-github-user>/2d-animation-skill
claude plugin install 2d-animation@2d-animation-skill
```

Or clone it and point any coding agent at `skills/2d-animation/SKILL.md`:

```sh
git clone https://github.com/<your-github-user>/2d-animation-skill.git
```

Replace `<your-github-user>` with the GitHub username you publish under.

### Claude.ai

Upload the `skills/2d-animation` folder as a skill, or zip it and upload it under Skills.

### Requirements

- Node 20 or newer
- ffmpeg and ffprobe
- For talking characters: Rigby2D (free, open source)
- For hand-drawn story films: the Node canvas + ffmpeg method in this skill
- No browser, no GPU, and no API key are required for the core template.

## Quick start

```sh
mkdir my-film && cd my-film
cp ../2d-animation-skill/skills/2d-animation/templates/film-template.mjs film.mjs
cp ../2d-animation-skill/skills/2d-animation/templates/beat-sheet.md beat-sheet.md
npm install canvas
node film.mjs sheet 0,1,2,3,4
node film.mjs render
```

That renders a short test, checks the frames, and then renders the full MP4.

For a talking character, make the voice file first, then rig the character in Rigby2D and run lip-sync from the audio. See `skills/2d-animation/references/characters.md` and `skills/2d-animation/references/sound.md`.

For a silent story, write the beat sheet first, then block key poses as stills, then add motion between them. See `skills/2d-animation/references/workflow.md`.

## What's inside

```text
skills/2d-animation/
  SKILL.md                 the rules and the map
  references/
    workflow.md            plan, storyboard, render, check
    detail.md              the detail bible: base, texture, edge
    characters.md          character consistency, rigs, talking
    motion.md              timing, acting, camera, transitions
    sound.md               voice, lip-sync, music, effects, mix
    tools.md               which tool for which video, and why
  templates/
    beat-sheet.md          the story planning sheet
    film-template.mjs      Node canvas + ffmpeg film template
  examples/
    README.md              three example ideas, no videos built
```

## Tools covered

- **Rigby2D** — talking characters. AutoRig turns a layered PSD or SVG into bones, meshes, and IK in one step. Film workspace with 4K output, an animatable camera, audio tracks, and viseme lip-sync from audio with on-device Whisper transcription. Renders to PNG sequences, WebM with alpha, or MP4. Site: https://rigby2d.com/ — Source: https://github.com/jaisurya-dev-art/rigby2d
- **Hand-drawn story method** — the method from buildwithhanif/claude-animation-skill: hand-drawn 2D animation written as code, with a detail bible, character rigs, brush and watercolour pens, a frame-matched recreation loop, and synthesised sound. Node canvas + ffmpeg. Source: https://github.com/buildwithhanif/claude-animation-skill
- **Remotion** — motion graphics and explainer videos written in React and TypeScript, rendered to MP4.
- **Motion Canvas** — clean 2D vector animation written in TypeScript.
- **Manim** — maths and science explainers written in Python.
- **HyperFrames** — HTML animation rendered frame by frame to MP4.
- **OpenToonz** — full hand-drawn 2D production.
- **Synfig Studio** — 2D animation from key poses, without drawing every frame.
- **Pencil2D** — simple hand-drawn cartoons for beginners.

Pick one renderer per video. Do not mix two renderers in one film unless the skill says to.

## How to use it

1. Say what kind of video you want: talking, silent story, explainer, or hand-drawn cartoon.
2. Give the idea in one or two lines, or paste a script.
3. The agent asks for the character, the voice, the language, and the size if any of those are missing.
4. The agent plans the scenes, makes the voice first for talking videos, blocks key poses first for silent videos, renders a 3-second test, and then renders the full MP4.
5. The agent watches the full render, checks the mouth against the voice or checks that the story reads without words, and then delivers the MP4 with a title, a description, and hashtags for YouTube if you ask for them.

## Bangla Toon instruction

For a detailed Bangla Toon flat-vector video, use the instruction in [`BANGLA_TOON_INSTRUCTION.md`](BANGLA_TOON_INSTRUCTION.md). It covers YouTube 16:9, 1920×1080, 30fps, MP4, the Bangla Toon palette, code-drawn characters, scene ratios, captions, sound, and the step-12 quality check. It works for both routes in this skill: a talking character with lip-sync, and a silent story with movement only. Multiple characters: one narrator talks alone, characters only act. The same file is also in the skill at `skills/2d-animation/references/bangla-toon-instruction.md`.

## License

MIT. See `LICENSE`.
