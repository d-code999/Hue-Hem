---
name: tell-it-like-a-friend
description: How narration in every Hue & Hem and बेटे की परवरिश video is written, recorded and checked so it sounds like a person telling a friend what happened, not a voice reading lines. Use it for every script with a narrator or character, before writing the spoken words and again before recording, and whenever a voice sounds robotic, read-out, choppy, over-paused, flat or unnatural. Called by feel-the-story (words) and cinematic-audio-director (recording). It outranks both on phrasing and pauses.
---

# Tell it like a friend

Divya, 23 Dec 2026: "the dialogue delivery still doesn't feel very natural, like how a human would tell a story... somebody's telling a story with emotions. There are some irrelevant breaks... breaking that pace and that momentum."
Their own example, which is the target sound: "You know what happened? This one time, my brother had his interview and he was ironing his white shirt, and I happened to put that same shirt with some coloured shirt in the washing machine, and everything got mixed up. It got so spoiled."

Why the old films failed: 19 short lines, each recorded alone, with a gap after each. The voice ran at 147 words a minute with the gaps in, and stopped 5 times every 10 seconds. People telling a real story do the opposite of people reading: faster, fewer pauses, looser words, more pitch movement (Edinburgh, Interspeech 2024).

## 1. Say it before you write it
Tell the story in one go, as a voice note to one friend. Write down **that**. Then trim. Never start from a list of beats and turn each beat into a line; beats are for the animator.

## 2. Words
- **Open the way people open:** "Okay, so you know what happened?" / "So this one time..." The bold claim can sit on screen as the text hook while the voice starts like a person.
- **Run on.** Join events with *and, so, and then, but, because*. One breath carries two to four events. ("And then" as a joiner in speech is good. A beat that adds nothing is still a hole.)
- **Slip into the present tense** when it gets exciting: "So I open the machine, and everything is pink."
- **Quote people, don't report them:** "and I'm like, wait, put it on."
- **React inside the sentence:** "like, he ironed it *twice*", "oh my god", "I swear", "literally". One every two sentences at most, and never two the same.
- **An aside or a small self-dig:** "And I, being the helpful sister..."
- **Contractions always.** "My towel's pink", not "My towel. My socks."
- **No fragments in a row.** One per film, on the worst moment. Three in a row is a poster, not a person.
- Facts go in as gossip: "and the seller literally warned them!" Dates and names hang on a sentence that already has feeling.
- Humour, follow line, share line and app line are said in the same breath as the story, never as a separate announcement.

## 3. Pauses must be earned
A pause is allowed only when: something happens on screen that we need to watch (the scream, the door), the speaker is deciding whether to admit something, or the punchline needs one beat. **Two or three in a one-minute film.** Everywhere else the next sentence starts as the last one ends (0.05 to 0.2 s). Full stops are not pauses.

## 4. Recording
1. **Record whole passages, never single lines.** One take from one event to the next interruption, so the pitch and speed carry over. Cut only where another character breaks in.
2. **Direct a person in a situation, not an adjective:** who they are, who they're talking to, what just happened, what they're trying not to laugh at. "Telling a best friend over coffee, breathless, near laugh" beats "emotional".
3. Free engines on this machine: **Qwen3-TTS VoiceDesign** (Apache 2.0; takes directions in plain English), **Chatterbox** (MIT; acted, needs a reference clip: synthetic voices only, never a real person's without consent). Kokoro only for labels or as a guide track: it reads.
4. Two or three takes with different seeds. Choose by ear and by the check below.
5. Other characters overlap or jump in on the last word. People interrupt.
6. Tighten after recording: cut every silence that isn't earned down to about 0.15 s. Don't slow a voice to fill a picture; the picture follows the voice.

### Tia's voice: act first, then Bella (chosen by Divya, 23 Dec 2026)
One setting for a whole story gives one mood. Cut the passages at every **change of feeling** (about 5 to 10 s each) and give each its own direction: what just happened to her, how her body feels, which word it lands on, how it changes by the end. "Her stomach drops, voice getting quieter with each item, breathless whisper on oh my god", not "worried".
1. Act each passage in Qwen3-TTS VoiceDesign, two seeds.
2. Turn the take into Bella with Chatterbox voice conversion (it keeps the acting and changes only the voice). Bella likeness went from about 0.75 to 0.95. Synthetic voices only.
3. Bad news is slower and quieter than the line before it. Tender lines too.
Scripts and directions: `pipelines/hemhouse/case04_madras/audio/v3/`. Reference clip: `bella_reference.mp3` there.
Words that blur when converted ("send them this") get rewritten ("send this to them"), then checked with speech recognition.

## 5. Check (`scripts/natural.py file.wav`)
| Measure | Aim | Old film |
|---|---|---|
| words a minute, gaps included | 180 to 220 | 147 |
| pauses over 0.25 s, per 10 s | under 3 | 5.2 |
| longest unplanned pause | under 0.5 s | 1.5 s |
| pitch spread (sd) | 3 semitones or more | 2.9 |

Numbers only catch a reader. They can't prove a storyteller: play it to a person with the picture off and ask "is someone telling you this, or reading it?" **Send Divya the voice alone before animating.**

**Worked example** (Madras v2, `pipelines/hemhouse/case04_madras/audio/v2/`): recorded in long runs, silences capped at 0.17 s, sped up 6 to 12%. Result: 198 to 200 words a minute, 1.3 to 2.3 pauses per 10 s, pitch spread 3.6 to 4.3. A first try at 230 words a minute with almost no pauses was breathless: if it's too long, cut words, don't speed up.

## Before you hand over
Read it aloud once. If you'd be embarrassed to say a line to a friend, change it.
