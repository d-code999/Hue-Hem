# Publishing: free route, manual fallback, and timing

## The free route we use (vidIQ, already connected)
Checked 17 Dec 2026, from vidIQ's own tool pricing:
- **Free (0 credits):** vidiq_video_upload, vidiq_social_post_draft_create and vidiq_social_post_publish to **YouTube and Instagram**. Only X/Twitter posts cost credits.
- A scheduled draft goes out at its exact `publishAt` time, set to the plan's IST slot. A custom thumbnail rides on the draft (`thumbnailImageId`), which is free; the channel must be phone-verified for custom thumbnails.
- **Limit:** 3 YouTube uploads a day on the free plan (resets at midnight Pacific, which is 1:30 pm IST).
- **What costs credits (avoid):** vidiq_update_video_thumbnail (5) and the research and analytics tools (5 each).
- Flow is unchanged: the bot drafts, Divya says yes in the bot's session, then the bot publishes (scheduled).
  **Batch approval:** one "yes" to the evening review message covers the whole next day's slate, so each slot still goes out on time.

Why not YouTube's own API directly? It's free, but uploads from an unverified Google Cloud project are **forced to private**. Verification is a long audit, so it's not worth it now.

## Manual fallback (when vidIQ fails or the cap is hit)
The bot delivers a **publish pack** per piece in `out/YYYY-MM-DD/<slot>/`:
- `video.mp4`
- `thumbnail.jpg` or `cover.jpg`
- `meta.md`: title, description, tags, hashtags, chapters, pinned comment, and the exact posting time in IST

Divya uploads it and **schedules** it natively, which is also free and keeps timing exact:
- **YouTube Studio** → Visibility → Schedule → the date and time from `meta.md`.
- **Instagram app** → New Reel → Advanced settings → Schedule (or Meta Business Suite on desktop).

## Timing rules (head can change them per data)
- YouTube Shorts 12:37 pm and 5:37 pm IST; long videos 7:37 pm IST; Community posts 10:07 am IST.
- Instagram carousels 10:37 am, Reels 1:07 pm and 8:07 pm, Stories 11:07 am and 8:37 pm IST.
- After 7 days, the head re-times each slot using Instagram's `online_followers` data and YouTube's "when your viewers are on YouTube" (Studio screenshot).
