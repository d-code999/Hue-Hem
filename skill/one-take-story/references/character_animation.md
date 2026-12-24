# Character animation: how people move in our films

Requested by Divya on 24 Dec 2026: "Do not accept robotic, sliding, mechanically rotating or puppet-like movement."
**Gate: no full film goes into production until a short test of its main action has passed Divya's eye.**

## What we use, and why
| Source | Taken | Left |
|---|---|---|
| `hand-drawn-film` (github.com/anzal1/hand-drawn-film, MIT, commit c4e600c), installed as a personal skill | whole drawings per pose, exposure sheet, onion skin, strips, motion review, frame-exact MP4 render | its pencil look |
| `claude-animation` (github.com/buildwithhanif/claude-animation-skill, MIT, commit 4ddb8c8), read, not installed | timing table, anticipation, overlap, "snap then hold", loops out of phase | its people: jointed limbs that rotate, which is the puppet look we refuse |
| Recorded human movement, mocap.cs.cmu.edu (free to use, credit it), 2,500 takes | the real weight shift, turn order and foot timing | the raw take: cut it, stage it, lift the chin, add eyes |
| Our own `pipelines/one_take/walk_test/` | `motion.py`, `figure.py`, `film.html`, `qa.py`, `run.sh` | |

## The method
1. **Find a real performance.** Search the index for the feeling, not only the action ("wait for bus" gave us standing, looking, turning, three steps and stopping in one take).
2. **Cut it** where head and body are both still. Never speed up or slow down a step.
3. **Act on top of it:** eyes go first, a blink in the middle of a head turn, cloth and hair arrive late.
4. **Lock planted feet** and re-solve the knee.
5. **Draw the whole figure again for every pose**: one clothed body, one outline, one shadow shape, folds only where cloth bunches. No part is ever picked up and rotated.
6. **Expose** on twos; fast turns on ones. The camera stays on ones.
7. **Look:** strip, onion, review report, then the video.

## Divya's ten goals
| Goal | How | State |
|---|---|---|
| 1. Natural human movement | recorded performance as reference | in the walk test |
| 2. Whole-pose frames | `figure.py`, one new drawing per pose | in the walk test |
| 3. Same character in every scene | one character description, drawn from any side | in the walk test, one scene so far |
| 4. Walk, turn, sit, gesture, interact | walking and turning tested; sitting, gestures and two-person takes exist in the archive | sitting, gestures, interaction NOT tested |
| 5. Faces and lip-sync | eyes, lids and brows tested; mouth shapes come from our Rhubarb step | lip-sync on this figure NOT built |
| 6. Hair and cloth | curls and jacket hem follow late on a spring | in the walk test, subtle |
| 7. Documentary camera and places | `look_and_camera.md`, layered street | slow push only in the test |
| 8. Onion skin and QA | `render.mjs --onion`, `--strip`, `review.mjs`, `qa.py` | working |
| 9. Synced to voice | existing word timing drives the sheet | works in our older films, NOT joined to this figure |
| 10. MP4 | 1080 by 1920, 24 fps, H.264 | working |

## Reasons to reject a shot
Foot moves while it carries weight · head, chest and hips start together · head turns with the eyes locked to it ·
a limb changes length · arms swing like a clock · everything stops on the same frame · the outline breaks into tubes at
the elbow or knee · hat, hair and hem glued on · the face slides over the head in a turn.

## Learned on "Five places" (24 Dec 2026)
- Build performances with `pipelines/one_take/five_places/perf.py`: chain recorded takes, then key the acting (eyes, brows, mouth, shrug, sink, reach) to word times.
- A long top must be drawn in front of the jeans, or the thigh pokes through it.
- When she walks, the floor moves exactly as fast as she does. Slower floors make feet skate.
- Hidden characters are tinted dark and half covered. Bright means found.
- If the voice engine crawls, load it in float32: some machines have no fast bfloat16.
