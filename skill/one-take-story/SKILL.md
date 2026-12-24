---
name: one-take-story
description: The studio's illustrated story style, learned from the reference Short Divya sent on 24 Dec 2026 ("How He Became California's First Millionaire"). Hand-inked characters in a two-light world, one camera that never stops, one hidden object that carries the whole story, a dry storyteller's voice, and an ending that runs into the first line. Use it for every animated story Short or Reel (fashion history, styling told as a story, case files), whenever Divya says "that style", "the reference video", "similar vibe", or asks for better storytelling, camera, characters or narration. Also holds the standing "learn before you make" step that comes before EVERY new video in any style.
---

# One take

The viewer should feel one person leaning in and telling them something, while one camera follows it without blinking.
Take the method from the reference, never its characters, drawings, story or narrator's voice. Ours look like ours.

Works with, and never replaces: `video-taste` (Divya's rules win), `made-to-share` (topic and share line),
`feel-the-story`, `tell-it-like-a-friend`, `cinematic-storytelling-director` (approval stops), `cinematic-audio-director`.

## Step 0. Learn before you make (every video, every style)
Divya, 24 Dec: "every time whenever you are about to create a new video, you learn something from the internet, from the
YouTube, from the best performing shots, and you make something more better in your next video."

1. `python3 tools/learn_first.py "<topic>" "<topic said another way>" "<style or format>"`
2. Watch or read the best performer AND a weak one on the same subject. Ask what the good one has that the weak one lacks.
3. Look at our own last video's numbers if they are available. If they are not, write "not available". Never guess.
4. Write one entry in `references/learning_log.md`: what I saw (with numbers and links), **one** thing this video will do
   differently, and afterwards whether it helped. No entry, no script. One change at a time, or we learn nothing.

## Step 1. Is the topic worth a film?
The style is not what gets views. The same channel, in the same style, has Shorts from 29 thousand to 3.6 million.
Read `references/reference_study.md` for the list. Go ahead only if all four are true:
- **A contradiction in one line.** Someone does the opposite of what makes sense, and we can't tell why.
- **One person**, wanting one thing, with somebody in the way.
- **One object** we can hide, show, and open at the end.
- **A last line that changes how the viewer sees something they own or do.**

## Step 2. Write it
Beat map, voice rules and a worked example: `references/story_and_voice.md`. The short version:
strange act → everyone misreads it → object shown, not explained → question → somebody funny → reveal →
date and place, late → the rule in one short line → one, ten, everyone → the number → the turn → back to line one.

Present tense. Plain words. A name, date or lesson never comes first.

## Step 3. Show the words before the pictures
Script and a voice sample go to Divya first. Animation starts after the yes.

## Step 4. Draw and shoot it
`references/look_and_camera.md`: palette, ink, faces, camera moves, hidden cuts, captions.
Engine: `pipelines/one_take/` (`ink.js` is the drawing kit, `proof/` is a working scene to copy). Free, runs here.

People: `references/character_animation.md`. Every person is redrawn whole for every pose from a real performance, never
assembled from rotating parts. Test the main action for about 5 seconds and get Divya's yes before full production.

## Step 5. Check before Divya sees it
- [ ] Learning log entry written, and its one change is visible in the film
- [ ] Muted, the story still reads. Eyes shut, it still pulls
- [ ] Frame 1 is a face or an act, never a title
- [ ] The object appears in the first quarter and is opened in the last quarter
- [ ] The question is asked out loud at least once before it is answered
- [ ] No hold longer than 3 seconds without a camera move or a change of face
- [ ] Only the hero wears the hero colour
- [ ] Every cut is hidden or lands on a word
- [ ] Last line plus first line reads as one sentence
- [ ] One laugh, and it comes from a side character
- [ ] Follow, share and Hue & Hem are each said inside the story, in one line
- [ ] Every fact has an opened source; imagined scenes are called imagined in the caption
- [ ] `video-taste` checklist and the playbook Gate
