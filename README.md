# Hue & Hem content bots

Code for the Instagram (hue.hemapp) and YouTube autopilot bots.

- `bots/` plan, posting schedule (IST) and vidIQ upload helper.
- `covers/` cover template (`cover2.html` is the current parchment design). `node make.js spec.json out.jpg cover2.html`
- `pipelines/pinny_reel/` Pinny 3D reel pipeline: voice.py → assemble2.py → env/words/rhubarb → mix.py → subs.py → render.js → ffmpeg.
- `pipelines/flatlay/` outfit flat-lay image generator.
- `skill/video-taste/` creative rules and taste log used by every bot run.
- `brief/` the owner brief, goals and scorecard, and access/skills. **Every bot reads it first.**
- `bots/HEAD_BOT.md` + `skill/studio-head/` the head bot (art director, marketing manager and research lead) who plans `bots/daily_plan/` and supervises both bots.

Posting goes through vidIQ (free for Instagram and YouTube). No paid services.
