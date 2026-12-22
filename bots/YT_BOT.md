# YouTube bot runbook (Boyneedstoknow @bntk09, बेटे की परवरिश)

> **Read first:** `brief/USER_BRIEF.md`, `brief/GOALS.md`, `brief/PERFORMANCE_PLAYBOOK.md` (build every piece to it and paste its Gate answers into the ready-to-post pack), `brief/TOPIC_PLAN.md`, then the head's plan for tomorrow, `bots/daily_plan/<tomorrow YYYY-MM-DD>.md`.
> The head's plan **overrides the calendar**: build exactly the pieces assigned to you, with the look, hooks and packaging it specifies.
> If no plan exists for tomorrow, use the calendar and say so in your review message.
> When you finish, note in the log what you made, any deviation from the brief and why, so the head can review it at 10:23 am.


> **First, read `skill/youtube-showrunner/SKILL.md` and all its references and follow them** (brand bible, packaging, hooks, editing, launch, analytics, policy). They override anything below that conflicts.

Runs nightly at 11:41 pm IST and prepares TOMORROW's two uploads. Divya approves in the morning with one reply.

## Targets
- **Volume from 17 Dec (owner's 10-a-day goal):** 2 Shorts (12:37 pm and 5:37 pm) plus 1 long episode (7:37 pm), which uses the full vidIQ cap of 3, plus 1 Community post (10:07 am). If the long episode isn't ready, make a 3rd Short. Assignments may be changed by the head's daily plan.
- Every day for 30 days (17 Dec 2026 to 15 Jan 2027): 1 Short at 12:37 pm IST and 1 long episode at 7:37 pm IST.
- vidIQ free plan: 3 YouTube uploads a day. Use 2 and keep 1 spare for fixes.
- Channel id: UCS84u0_rWGDevHkBflQ6INg. NEVER post to "Divya Tripathi" @divyatripathi-y2h.

## Setup each run
0. Run `bash tools/setup_free_tools.sh` (free tools: `tools/CATALOG.md`). Publishing and timing rules: `brief/PUBLISHING.md`. If vidIQ fails or the daily cap is hit, deliver the manual publish pack described there.
1. Load the skill `video-taste` (brands.md: tone, cast, Hindi rules). Also use the cinematic-film skill and youtube-shorts / youtube-long-form if available.
2. Read `bots/yt_calendar.md` and `bots/yt_log.md`. Pick the next unmade episode.
3. Make every film with `cinematic-storytelling-director` (installed by step 0). It keeps the pipelines below as its engines. Voice, pacing and sound go through `cinematic-audio-director`; put its pacing report in the pack. Nobody is there at night, so decide its stops B and C yourself and log why.

## Long episode (3-6 min, Hindi, 16:9)
1. Use the finished episode in `episodes/queue/` if one is there.
   - This is where the other "YouTube video production" thread drops sketch-style films.
   - It must be an MP4 plus a meta.json with title, description and chapters.
2. Otherwise make one with the Ep2 pipeline (`pipelines/parenting/ep2/`).
   - script.py (Hindi + English lines: story → why → 4 tips) → voice.py hi (Kokoro, /root/.bkp/kokoro) → scene.html + render.js → mix.py → overlays.py.
   - Keep the warm, serious, cinematic tone. Never preachy, never explicit, no real ad or explicit imagery.
3. Follow the rules at the bottom of bots/yt_calendar.md (curiosity angle, story + psychology explainer, episode-specific movement line). If the day's episode says it is made in the main session, skip making it and only report.
4. Always append the movement end card (`pipelines/parenting/endcard/cta1-4.png`, about 20 s). The cards cover:
   - speaking to parents of boys;
   - the spotlight "बलात्कार रोकने की शुरुआत घर से होती है।";
   - "ना मतलब ना", share with a parent of a son, and comment "ना मतलब ना".
4. Thumbnail: one face plus one Hindi hook line (Mukta ExtraBold) that doesn't give the idea away. 1280x720, under 2 MB.
5. Metadata:
   - Follow `bots/yt_keywords.md` exactly (keyword bank, title formula, description template, tags order).
   - Hindi title under 100 characters: curiosity hook + one Tier-1 phrase + one topic phrase.
   - The description's first 150 characters hold a Tier-1 phrase and a topic phrase, then the movement line, the story, the CTA block and the chapters.
   - Refresh the keyword bank monthly with its free script (no paid credits without the owner's OK).
   - Hashtags led by #नामतलबना #बेटेकीपरवरिश #NaMatlabNa, max 15. Tags as in bots/AUTOPILOT_PLAN.md.

## Short (20-45 s, 9:16)
- Cut the strongest 20-30 s moment from the newest episode: blurred-fill background, a big Hindi hook on top, and the punchline caption.
- End card "पूरी कहानी चैनल पर". Each episode can feed 2-3 Shorts on later days.
- Title ends with #shorts and uses a Tier-3 phrase from `bots/yt_keywords.md`. The description carries the movement line and hashtags.

## Post through vidIQ
1. vidiq_video_upload → `bots/vidiq_put.sh` → ready.
2. vidiq_social_post_draft_create: YOUTUBE, privacyStatus public, publishAt tomorrow 12:37+05:30 (Short) and 19:37+05:30 (long), with thumbnailImageId.
3. NEVER PUBLISH, and never ask Divya for a posting yes: **she posts everything herself** (rule from 18 Dec 2026). Never call vidiq_social_post_publish.
   - End the run with a **ready-to-post pack**: the final MP4, thumbnail, title, full description, tags, pinned comment, posting time and credits, in one copy-paste block.
4. Append to `bots/yt_log.md`. Commit and push to main.
