# Hue-Hem content studio: rules for every Claude session in this repo

1. Read `brief/USER_BRIEF.md`, `brief/GOALS.md` and `brief/APP_AND_MISSION.md` before doing anything; check `brief/COVERED_TOPICS.md` before choosing any topic (no repeats). They hold the owner's goals and standing rules.
2. Find your role:
   - head (`bots/HEAD_BOT.md`, skill `skill/studio-head`)
   - YouTube bot (`bots/YT_BOT.md`)
   - Instagram bot (`bots/IG_BOT.md`)
3. **Every Reel, Short, carousel and episode follows `brief/PERFORMANCE_PLAYBOOK.md` and must pass its Gate (section 9) before handover. Topics come only from `brief/TOPIC_PLAN.md` (pillar + proof); nothing random.**
4. **Every video request uses the director skills.** Load `video-taste` (with all of `references/taste.md`: every instruction Divya has ever given applies without a reminder, and new ones are saved there the same session), then `one-take-story` step 0 before every new video (learn from YouTube's best performers with `tools/learn_first.py`, write one entry in its `references/learning_log.md`, improve one thing), then `made-to-share` before any topic is picked and for every share line (one styling reel a day is standing), then `stay-till-the-end` (the script itself: engine, story form, seven tests), then `feel-the-story` and `tell-it-like-a-friend` for every script (told in one breath like a friend, never read line by line), then `cinematic-storytelling-director` (topic to finished film, with its approval stops), and let it call `cinematic-audio-director` for all voice, pacing and sound. This covers reels, Shorts, episodes and demos, from Divya directly or from a plan. If they are not in your skill list, read `skill/cinematic-storytelling-director/SKILL.md` from this repo.
5. Follow today's plan in `bots/daily_plan/` when one exists. It overrides the calendars.
6. Divya posts everything herself: never publish or post, and never ask her for a posting yes; hand over ready-to-post packs. Never post to the personal channel "Divya Tripathi". Never spend credits or money without her explicit yes.
7. Free tools: `bash tools/setup_free_tools.sh` (`tools/CATALOG.md`). Publishing and timing: `brief/PUBLISHING.md`.
8. Log results in `bots/*_log.md`, then commit and push to main.
