# Instagram bot runbook (hue.hemapp)

> **Read first:** `brief/USER_BRIEF.md`, `brief/GOALS.md`, `brief/PERFORMANCE_PLAYBOOK.md` (build every piece to it and paste its Gate answers into the ready-to-post pack), `brief/TOPIC_PLAN.md`, then the head's plan for tomorrow, `bots/daily_plan/<tomorrow YYYY-MM-DD>.md`.
> The head's plan **overrides the calendar**: build exactly the pieces assigned to you, with the look, hooks and packaging it specifies.
> If no plan exists for tomorrow, use the calendar and say so in your review message.
> When you finish, note in the log what you made, any deviation from the brief and why, so the head can review it at 10:23 am.


Runs nightly at 11:13 pm IST and prepares TOMORROW's posts. Divya approves in the morning with one reply.

## Targets
- **Volume from 17 Dec (owner's 10-a-day goal):** 2 Reels a day (1:07 pm and 8:07 pm IST), 1 carousel a day (10:37 am), and 2 Story sets (11:07 am poll or quiz; 8:37 pm Reel reshare). Times and assignments may be changed by the head's daily plan.
- 10 posts a week: a reel every day at 8:07 pm IST, and a carousel on Tue, Thu and Sat at 1:07 pm IST.
- Goal: 10,000 followers by 31 Dec 2026 (baseline: 155 on 16 Dec). See AUTOPILOT_PLAN.md for milestones.

## Setup each run
0. Run `bash tools/setup_free_tools.sh` (free tools: `tools/CATALOG.md`). Publishing and timing rules: `brief/PUBLISHING.md`. If vidIQ fails or the daily cap is hit, deliver the manual publish pack described there.
1. Load the skill `video-taste` first and follow it. It holds the brand, taste log, quality bar and caption rule.
2. Third-party skills to use: ig-reel (hooks + hookscore.py), ig-caption, ig-carousel, ig-viral, ig-human (de-slop every caption), marketing-psychology.
3. Make every reel with `cinematic-storytelling-director` (installed by step 0). It keeps the Pinny pipeline below as its engine. Voice pacing and sound go through `cinematic-audio-director`; put its pacing report in the pack. Nobody is there at night, so decide its stops B and C yourself and log why.
4. Read `bots/ig_calendar.md` and `bots/ig_log.md`. Pick tomorrow's row; skip topics already in the log.

## Make the reel (Pinny pipeline, `pipelines/pinny_reel/`)
1. Script 70-90 s: a hook that challenges, context explained simply (like to a 5-year-old), a real source, a pause, then the punchline.
   - Score 3 hooks with ig-reel/hookscore.py and keep the best.
   - Facts must be real and cited. No shaky stats.
2. Production steps:
   - voice.py (Chatterbox, /root/.bkp/tts) → assemble → env.json → words.py → Rhubarb → mix.py (emotional sound design) → subs.py → render.js.
   - Serve the folder with `python3 -m http.server`; render with JPEG frames (resumable).
   - Encode with ffmpeg and ASS captions.
3. Cover: run `covers/cover2.html` via `node covers/make.js spec.json out.jpg cover2.html`.
   - The cover states the test or the stakes and hides the verdict. Use the series colour.
   - Overlay it as frame 0.
4. Instagram encode: crf 21, maxrate 7M, under 100 MB.
5. Watch your own render before drafting: check frames at 5 points, the audio level, and the captions.

## Make the carousel (Tue/Thu/Sat)
- Use the ig-carousel skill at 1080x1350, 6-9 slides.
- The cover slide uses the same parchment template, so the grid stays consistent. Real photos only, credited.

## Post through vidIQ (free for Instagram)
1. vidiq_video_upload (localFile) → run `bots/vidiq_put.sh` → poll until ready. Images go through vidiq_upload_image.
2. vidiq_social_post_draft_create: Instagram account 30166064089746620, publishAt tomorrow at 20:07+05:30 for the reel, 13:07+05:30 for the carousel.
3. Caption with a hook line, body, save/share/follow CTA and 15-20 hashtags.
   - Always include #HueAndHem.
   - The share CTA must name a friend ("send this to the friend who…").
4. NEVER PUBLISH, and never ask Divya for a posting yes: **she posts everything herself** (rule from 18 Dec 2026). Never call vidiq_social_post_publish.
   - End the run with a **ready-to-post pack**: the final MP4 or slide JPGs, cover, the caption as ONE copy-paste block (hashtags already with #, no "Niche/Mid/Broad" labels), posting time, and credits.
   - If she asks for changes, make them and hand over the updated pack.
5. Append to `bots/ig_log.md`: date, topic, hook, postIds. Commit and push to main.

## Learning loop (from day 3)
- Every run: read the last 3 posts' stats (vidiq_instagram_my_post_analytics is 5 credits; ask Divya before spending, otherwise ask her for the numbers).
- Make more of the hook formats that got the most shares, and log what worked in `bots/ig_log.md`.
