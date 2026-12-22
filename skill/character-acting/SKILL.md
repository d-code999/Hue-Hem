---
name: character-acting
description: How studio characters act - outbursts such as a scream, faces, body language, walks, pauses and spoken lines that sound human. Use for any film with Tia, Pinny or another character, when writing their lines, planning gestures or animating them, and whenever a performance feels robotic, flat or over-explained. Called by cinematic-storytelling-director at script, voice and animation.
---

# Character acting

Divya, 22 Dec 2026: "like how a human would just scream if they get annoyed. So those emotions I want in my videos in bits and pieces." `video-taste` outranks this file.

## Lines
- Give every line a want: what is she trying to do to the listener (hide it, win, confess)? If a line only informs, make it a label on screen.
- **Say the opposite of the feeling, and let the face tell the truth.** "I'm fine. I'm totally fine." beats "I was so angry."
- Put the word that matters last, then stop. Never explain the joke after it.
- The angrier the character, the shorter the sentence. The hardest line is often the quietest.
- At most one callback per film, and it must mean something new the second time (the shoes in Case File 03).

## The outburst: one big, one or two small
0. **Build-up:** the whole scene that leads here, played out (`feel-the-story`, "Build up before you pay off"). 1. **Cause** on screen. 2. **Politeness** that is too bright (1.5 to 2 s). 3. **Door**: a change of place, music out. 4. **Pressure**: about 0.7 s, face reddens, small tremble, rising quiet sound. 5. **Snap**: hard cut to a close-up on the first sample of the scream; 0.9 to 1.2 s; eyes squeezed shut, mouth follows the recording's loudness, hair and arms fly, camera kicks. 6. **Silence**, frozen, about 0.4 s. 7. **Recovery**: tiny and embarrassed, with witnesses.
- Use a real recording: Divya's own if they give one, else CC0. The voice engine can't scream. Annoyed is rough and mid-pitched; a high clean shriek reads as fear.
- The scream sits 3 to 5 dB above the talking voice, under the true-peak limit, with no fact under or near it.
- **`mix.py` aligns effects by their loudest point.** Give screams, sighs, gasps and risers `"align": "start"`, or they play early. Then check the loudness every 0.1 s around the outburst.

## A look that hurts (the mean once-over)
Hands stop. Eyes slide sideways while the head stays turned away. Eyes travel hair, dress, shoes, resting on each. Pause at the shoes. Slow roll up and round with the lids half down. Head turns away, back to the task as if nobody came in. Show what the eyes see, on the person wearing it.

## Faces and bodies
- Eyes move first, then head, then body. Faces change about 2 frames before the word.
- Blink at uneven gaps of about 1 to 3 s, 4 frames each.
- Every gesture: a small pull back, the action, a settle. Hold the key pose 0.3 to 0.5 s.
- Elbows and knees are curves that round more as they bend. Characters seen whole need feet.
- Walks: one foot is always planted, arms swing opposite the legs, the body is lowest at contact.
- Impacts: the camera offset flips every frame and is gone in about 7 frames. Emotional holds: a slow push in, never a wobble.
- Freeze everyone else when one person acts.

## Where these come from
Our own films, plus ideas from MIT-licensed skills: `character-body-animation` and `motion-design` (both installed; read them for walks, sitting, gesture tables, easing), motion measurements in mromidev/claude-animated-shorts, and craft principles in jtydhr88/screenwriting-skills. Working code: `pipelines/hemhouse/case03_snub/film/rig.js`.
