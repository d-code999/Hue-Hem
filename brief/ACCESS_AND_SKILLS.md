# Access, credits and skills: what we have and what blocks us (checked 16 Dec 2026)

## Blockers. Only Divya can fix these.
| # | Item | Status | Why it matters | Fix |
|---|---|---|---|---|
| 1 | **vidIQ credits** | **2 left**; most research and analytics tools cost 5 | Trending/outlier search, keyword research, title and thumbnail scoring, IG post analytics | Buy credits or upgrade the vidIQ plan. This is the single biggest unlock for research. |
| 2 | vidIQ YouTube upload cap | 3 uploads a day on the free plan. **Uploading and publishing through vidIQ is free (0 credits)** | Caps YouTube at 3 videos a day | Manual publish pack + YouTube Studio scheduling (`brief/PUBLISHING.md`) |
| 3 | Windsor YouTube connector | Connected to a different Google account than the vidIQ one | We may be reading the wrong channel's analytics | Confirm it's Boyneedstoknow; if not, reconnect Windsor with the channel's account |
| 4 | Windsor plan | Trial: 30 days of history | Fine for now | Upgrade only if it is still needed in January |
| 5 | LinkedIn / Threads | Not connected | Extra slots toward 10 a day | Connect them in Windsor (or vidIQ) if wanted |
| 6 | motion-graphics-studio connector | Needs sign-in | Extra motion-graphics generator | Authorise it in claude.ai connector settings (optional) |
| 7 | YouTube Studio-only metrics | Our tools can't read impressions CTR or "viewed vs swiped" | The core YouTube KPIs | Send a daily Studio screenshot, or connect YouTube Analytics in Windsor |

## Skills already available
- **In this repo:**
  - `skill/video-taste`, `skill/youtube-showrunner`, `skill/studio-head`
  - `skill/cinematic-storytelling-director` and `skill/cinematic-audio-director` (22 Dec): used for every video
  - about 90 third-party skills in `skill/third_party/`: hyperframes, framejam, remocn, ffmpeg-skill, media-use, reverse-any-video, ig-*, marketing.
- **Installed in Claude:**
  - remotion-*, gsap-*, cinematic-film, video-taste
  - social-media-skills (youtube-long-form, youtube-shorts, thumbnail-design, viral-reverse-engineering, trend-jacking, hook-writer and more)
  - vidIQ skills (trend-radar, packaging-studio, retention-analysis, shorts-inspiration, youtube-seo)
  - the motion-video and make-video plugins, dataviz, Canva, Figma, Apify.

Honest view: **skills are not the gap.** Credits, access and analytics visibility are.

## Free additions: APPROVED by Divya on 17 Dec and installed via `tools/setup_free_tools.sh` (see `tools/CATALOG.md`)
- **trendspyg** (MIT) replaces pytrends, which was archived in 2025: India trend curves and daily trending searches.
- **yt-dlp + Whisper** (free): download reference videos *for analysis only*, then transcribe them for hook and structure breakdowns. Don't re-upload anyone's footage.
- **Manim Community** (free, MIT licence): precise animated diagrams and data for documentary explainers.
