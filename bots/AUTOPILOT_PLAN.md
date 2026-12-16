# Autopilot plan: two bots (agreed 16 Dec 2026)

## Bot 1: Hue & Hem Instagram (hue.hemapp)
- **Volume:** 10 pieces a week.
  - 7 Reels: myth-busting, informative, fashion roasts. Pinny HD, Granny Regretta, Teacher Cat.
  - 3 carousels.
- **Schedule (IST):**
  - A Reel every day at **8:07 pm**. India's Instagram peak is 7–10 pm.
  - Carousels on **Tue, Thu and Sat at 1:07 pm** (lunch scroll).
- **Each piece:**
  - Topic: trends, plus a myth bank with real sources (no number without a source).
  - Script: hook, context built for a 5-year-old, payoff, CTA.
  - Production: voice, Pinny scene, emotional sound design, captions.
  - Quality check: the taste checklist, a self-rating of 9/10 or better, a fact check. Anything that fails is redone or skipped, never posted.
  - Then caption, hashtags and posting.

## Bot 2: बेटे की परवरिश YouTube (30 days, 2 a day)
- **Volume:**
  - **1 long episode (4–6 min)** each day at **7:37 pm IST** (parents' evening watch time).
  - **1 Short** each day at **12:37 pm IST**: a cut-down of that episode or a standalone tip.
- **Each episode:** a real parenting situation, then the "16 years earlier" flashback, then the lesson. Hindi AI voices, puppet or film style, chapters, thumbnail, SEO title and description, tags and hashtags.
- **Episode plan:** a 30-episode calendar on consent, emotions, respect, screen time, chores, money, failure, siblings, anger, body safety, and more.

## How it runs with almost no work from Divya
- A scheduled cloud task runs every morning:
  - makes the day's posts;
  - checks them against the quality bar;
  - uploads them through **vidIQ** (free for Instagram and YouTube), scheduled for the posting time.
- **Daily review:** a phone notification links to a private review page with the day's videos, captions and post links. Tell me "delete" or "fix" for anything.
- **Learning:** after 14 days, the bot reads Instagram and YouTube analytics and moves posting times and topics to what performs best.

## One-time setup (Divya)
1. Connect Instagram and YouTube to vidIQ (two sign-in links in chat).
2. Create one **private** GitHub repo, e.g. `huenhem-studio`. Every scheduled run starts on a fresh machine, so the pipelines, skill and characters must live in a repo.

## Honest limits
- A daily long Hindi episode on autopilot uses AI Hindi voices, not Divya's acted takes. When she sends acted takes, those episodes get them.
- 2 videos a day on YouTube plus 1–2 on Instagram is about 3–4 hours of rendering a day. It fits in the daily run, but a failed render means that slot is skipped rather than filled with something weak.
- Each platform's own rules apply: AI-content labels, and a YouTube channel may need phone verification for custom thumbnails and videos over 15 minutes.

## Growth target (set 2026-12-16)
- Baseline: hue.hemapp 155 followers on 16 Dec 2026. Target: 10,000 by 31 Dec 2026 (+9,845, ~660/day for 15 days).
- Needs roughly 1-2M reel views from non-followers (follow rate 0.5-1%), so at least 1-2 reels must break out.
- Daily check: followers, reach, shares per reel; double down on the best-performing hook format within 48 h.
- Milestones to watch: 500 by 20 Dec, 2,000 by 25 Dec, 10,000 by 31 Dec. If behind on 25 Dec, shift to 2 reels/day and collab posts.

## Accounts (vidIQ)
- Instagram: hue.hemapp, platformAccountId 30166064089746620.
- YouTube (parenting): "Boyneedstoknow" @bntk09, platformAccountId UCS84u0_rWGDevHkBflQ6INg (0 subs, 0 videos on 16 Dec 2026).
  Never post to "Divya Tripathi" @divyatripathi-y2h (personal channel).

## YouTube notes (16 Dec 2026)
- vidIQ free plan: max 3 YouTube uploads/day (resets midnight Pacific = 1:30 pm IST). Plan = 1 long + 1 Short/day; keep 1 spare for fixes.
- Every parenting episode ends with the movement end card: parents-of-boys address -> spotlight "बलात्कार रोकने की शुरुआत घर से होती है।" -> "ना मतलब ना" + share + comment CTA. Hashtags lead with #नामतलबना #बेटेकीपरवरिश #NaMatlabNa.
- Ep1 live: KYhMUYQZWKs (public 7:37 pm 16 Dec). Short: KAwvzpGwWkw (9:37 pm). Old Ep1 mgqpaPqSos4 cancelled, private.
