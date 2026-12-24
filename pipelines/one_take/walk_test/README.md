# Walk test: 5.5 seconds, one take
Stand, look, turn, three steps, stop, look around. 81 whole drawings over 132 frames. Method: `skill/one-take-story/references/character_animation.md`.
Rebuild: `run.sh <take 40_10.bvh> <python with numpy, scipy, scikit-image> <scratch folder>` with `CHROME` set. Drawing takes about three minutes on four cores.
Onion skin of the drawings alone: `node render.mjs film.html --look plain --onion 62,8,6`.
Motion reference: mocap.cs.cmu.edu (created with funding from NSF EIA-0196217), BVH conversion by B. Hahne. Renderer: hand-drawn-film, MIT, see LICENSE-hand-drawn-film.
Status: checked frame by frame by the studio. WAITING for Divya's eye. No full film before that.
