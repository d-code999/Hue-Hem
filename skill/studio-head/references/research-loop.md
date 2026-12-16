# Daily research loop (about 45 minutes, evening run)

The goal is a **trend board**: the top 10 opportunities for tomorrow, each scored and backed by evidence.
Spend free sources first. Paid credits (vidIQ, Apify) are only used with Divya's OK; check `brief/ACCESS_AND_SKILLS.md` for the current balance.

## 1. Our own data (free: Windsor)
- **Instagram:** Windsor `get_data` on connector `instagram` with fields `date, media_type, media_caption, media_views, media_reach, media_shares, media_saved, media_permalink` and `date_preset: last_7dT`.
  Plus `followers_count`. The trial keeps 30 days of history.
- **YouTube:** Windsor connector `youtube`.
  - First confirm the connected account is the Boyneedstoknow channel. If it is a different channel, stop and tell Divya.
  - Call `get_fields` and pull views, subscribers gained, watch time and average view duration per video.
- vidIQ (when credits allow):
  - `vidiq_channel_analytics`, `vidiq_channel_performance_trends`
  - `vidiq_instagram_my_post_analytics`
  - `vidiq_youtube_channel_audit` (once a week)
- Compute per piece: shares/reach, saves/reach and views vs our 7-day median. Mark anything at 3x the median as a **breakout**.

## 2. What is trending now
| Question | Free first | Paid / extra |
|---|---|---|
| What's breaking on YouTube in India (Hindi, parenting, Bigg Boss, social issues)? | WebSearch `mode: extended` for news from the last 48 h; YouTube trending via web | `vidiq_trending_videos`, `vidiq_outliers`, `vidiq_youtube_search`, `vidiq_keyword_research` |
| Which Shorts formats are exploding? | skills `youtube-shorts`, `viral-reverse-engineering`, vidIQ skill `vidiq-shorts-inspiration` | `vidiq_watch_shortform_content` |
| Which Reels formats and audio are trending (India + US)? | skills `ig-viral`, `trend-jacking`; @creators and Later/Hootsuite trend posts via WebSearch | `vidiq_instagram_tiktok_outlier_search`, `vidiq_tiktok_trending_sound_search` |
| What is the internet arguing about today? | **trendspyg** (`download_google_trends_rss(geo='IN')`, plus interest-over-time for candidate topics); WebSearch | `vidiq_x_trending_post_search` |
| Competitors and outliers in our niche | skill `competitor-analysis`; **yt-dlp + PySceneDetect + faster-whisper** to break down reference videos (pace, hook and structure); **youtube-comment-downloader** for audience language; repo skill `skill/third_party/reverse-any-video` | `vidiq_list_competitors`, `vidiq_similar_channels`, Apify scrapers |
| Seasonal moments (Christmas, New Year, wedding season, year-end "Wrapped") | skill `seasonal-and-moment-marketing` | - |

## 3. Score each opportunity (keep 8/10 and above)
Score each item 0-2 on each of these, for a total out of 10:
- **Proof:** a real breakout exists.
- **Fit:** it suits the channel's niche and brand.
- **Shareability:** there is a named person to send it to.
- **Speed:** we can ship it within 24 h at full quality.
- **Packaging:** a strong title, thumbnail or cover exists for it.

## 4. Fact-check anything you will claim
Use two or more independent sources. Where Reddit is blocked, say so and use news and fan-roundup sources (the Bigg Boss fact sheet is the model).
Record sources in the brief.

## 5. Write the trend board into the daily plan
For each item: the evidence links, the score and the assigned piece.
