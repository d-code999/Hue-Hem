# Five places, one pair of jeans
Script: `pipelines/hemhouse/wardrobe_secrets/scripts.md`, no. 1. Approved by Divya, 24 Dec 2026.
Status: full voice recorded (62 s, target under 60); 12.8 s opening test made, waiting for Divya's eye. No full film before that passes.

| File | Job |
|---|---|
| `voice/` | lines with acting notes, joining and pace settings, timings |
| `perf.py` | joins recorded human movements into one performance; body, head, hand and face acting on top |
| `choreo.py` | the acting of the opening, timed to the voice |
| `figure.py` | draws the cast: her in five tops, sister, boss, Grandma |
| `places.js`, `paint.js`, `scene.js` | the five places, the paint, the camera and captions |
| `sound.py`, `render.cjs` | effects and quiet bass; stills or the film |

Rebuild: `draw_all.sh <python> <BVH folder> <scratch>` then `sound.py voice.wav mix.wav` then `node render.cjs <scratch> <jost woff2> out.mp4 mix.wav`. Drawing and rendering must not run at the same time.
Takes used: 36_02, 40_10, 40_11, 19_08 from mocap.cs.cmu.edu (created with funding from NSF EIA-0196217), BVH conversion by B. Hahne.
Hidden joke: Grandma is in every place, tinted dark. Never light her before the reveal.
