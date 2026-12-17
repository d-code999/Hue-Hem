# Art direction: style bible, toolbox and QA gate

The head picks one **look** per piece from the table below and names it in the brief, so the bots never guess.
Hue & Hem visuals follow `brand/BRAND_SYSTEM.md` (v3 "Emerald, Cherry & Gold", with Bricolage/Instrument/Manrope). Divya's taste rules (`skill/video-taste/references/taste.md`) always apply: clean not busy, real over fake, colour not greyscale, readable text, expressions and timing first.

## Looks we use
| Look | When | Grammar | Build with |
|---|---|---|---|
| **Cinematic documentary** (the million-view explainer style) | YouTube long episodes, social-issue stories | Cold open on the most dramatic moment; map, archive and texture backgrounds; 2.5D parallax on real photos; kinetic typography for key lines; slow push-ins; a music bed with risers into each reveal; a grain and vignette grade | skill `cinematic-film`; Remotion (`remotion-*` skills); repo `skill/third_party/hyperframes` + `hf-vox-explainer`; ffmpeg-skill for the grade |
| **Data story** | Myth-busting, studies, numbers | Animated bar, counter and map charts; one number per beat; source line always on screen | `dataviz` skill; Remotion; GSAP (`gsap-*`); `skill/third_party/remocn` |
| **Puppet / character drama** | बेटे की परवरिश episodes, Pinny reels | Expressions do the acting; hold the pause before the punchline; warm grade | `pipelines/parenting/puppet`, `pipelines/pinny_reel` |
| **Kinetic-type Short** | Fast trend Shorts and Reels | Big bold captions synced to the word; a cut or zoom every 1-2 s; one-word punches | `remotion-captions`; `skill/third_party/hf-camera-3d-captions`; ffmpeg ASS captions |
| **Editorial carousel** | Instagram carousels | Parchment/cream template, real photos with credits, one idea per slide | `covers/cover2.html`; Canva or Figma connectors; skill `ig-carousel` |
| **Desk Talk** (two-voice host + off-screen friend; guessing loop + veto game) | Ms. Hem Reels (Instagram), Dr. Mann Shorts (YouTube) | See `brand/REFERENCE_DESK_TALK.md`: a caption every 1-2 s, an expression change each beat, objects pop onto the desk, a hand-drawn circle + arrow picks | Puppet rig + Remotion/GSAP; Kokoro voices; `brand/CHARACTERS.md` |
| **POV / commentary** (Trending POV, Case File) | Bigg Boss-style trend takes | The owner's voice; real-clip-style screenshots used under fair-use limits; a case-file graphic system | `episodes/trend01_biggboss_uditi/` as the template |

Optional paid or authorised extras (ask first):
- vidIQ `vidiq_motion_graphics`, `vidiq_generate_video` and `vidiq_generate_thumbnail` cost credits.
- The motion-graphics-studio connector needs Divya to authorise it.

## Motion and sound rules
- Something changes on screen every 4-8 s on YouTube long-form and every 1-2 s in Shorts and Reels.
- Ease every move (no linear moves). Keep camera moves slow and motivated.
- Sound effects only when something happens on screen; Divya called constant effects irritating. Music ducks under the voice.
- Keep one colour grade per piece and one type system per series.
- Text stays on screen for about 13 characters per second plus 1 s, and never covers a face.

## Thumbnails (YouTube) and covers (Instagram)
- **Thumbnail:** one subject (a face with clear emotion, or a striking object), 3-4 words maximum in Hindi or English, and a curiosity gap that the title completes.
  - High contrast, readable at 160 px wide.
  - Make 2 variants; score them with `vidiq_score_thumbnail` if credits allow, otherwise with the head's checklist.
- **Instagram cover:** it states the test or the stakes, hides the verdict, uses the series colour, and keeps the grid consistent.

## QA gate (score out of 10; ship at 8 or above)
1. Does frame 1 hook (movement plus text plus sound by 0.5 s)?
2. Is the promise clear within 3 s for Reels and Shorts, or 15 s for long-form?
3. Is there a visual change at the required pace, with no dead air?
4. Do the look and grade stay consistent and match the named look?
5. Is all text readable on a phone, never over a face, and on screen long enough?
6. Is the audio clean, with expressive voice and effects only on actions?
7. Is every fact sourced, with nothing defamatory or unsafe?
8. Is the share or subscribe reason explicit?
9. Do the packaging pieces (title, thumbnail, cover, caption) match the brief?
10. Would Divya proudly post it? (Check `skill/video-taste/references/checklist.md`.)
