# Hue & Hem content bots

Code for the Instagram (hue.hemapp) and YouTube autopilot bots.

- `bots/` plan, posting schedule (IST) and vidIQ upload helper.
- `covers/` cover template (`cover2.html` is the current parchment design). `node make.js spec.json out.jpg cover2.html`
- `pipelines/pinny_reel/` Pinny 3D reel pipeline: voice.py → assemble2.py → env/words/rhubarb → mix.py → subs.py → render.js → ffmpeg.
- `pipelines/flatlay/` outfit flat-lay image generator.
- `skill/video-taste/` creative rules and taste log used by every bot run.

Posting goes through vidIQ (free for Instagram and YouTube). No paid services.
