# The two channels

> **v4 (17 Dec 2026, owner picked colourway A): this block overrides the palette below.**
> - **Base:** Paper #EFE6D6 (50%). Ivory Silk #F3EBDC for cards and for text on dark tiles.
> - **The only green:** Sage Olive #3E5B49 (20%), used for ink, panels and statement tiles. Deep text tone: #2A3F33.
> - **Reds:** Cherry Madder #8A1024 is the hero; Oxblood #3A0A0E is PSYCH. Use Cherry Bright #E23B4E only on dark tiles.
> - **Gold:** Golden Coin #F1D27C works as thread only, on sage or cherry, never on paper. Marigold #C8551C is a spark (max 10%).
> - **Christmas rule:** dark red always pairs with Sage Olive, never with Forest #122319 or Emerald #2F5A47. Those two are retired as main colours (emerald is allowed as a small detail, such as Pinny's calyx or a swatch). No tartan, no snow.
> - **Board:** `brand/hue_hem_brand_board_v4.jpg` (source `board_v4.html`); v3 is retired. **Cast sheet:** `brand/hem_house_cast_v1.jpg` (colourway A).


## Hue & Hem (Instagram; huenhem.com)
- **What:** an AI colour-analysis and styling app. Its key feature, *Scan and Decide*, takes a screenshot of a garment and
  gives a verdict on colour palette, body proportions, silhouette, fabric breathability for the weather, and cost; if the
  verdict is "don't buy", it suggests up to 3 better alternatives.
- **Goal:** 10k followers. Content teaches the psychology, economics and environmental cost of fashion: think before
  you buy, style over trends, and the most sustainable purchase is the one you don't make.
- **Brand system v3 (chosen 17 Dec 2026; replaces v2 and the parchment + Poppins look): `brand/BRAND_SYSTEM.md` + `brand/hue_hem_brand_board_v3.jpg`.**
  Palette "Emerald, Cherry & Gold": Forest Night #122319 (base), Emerald #2F5A47 (STYLE), Cherry Madder #8A1024 (hero red, Pinny, Ms. Hem), Cherry Bright #E23B4E (red text on dark), Oxblood #3A0A0E (PSYCH), Golden Coin #F1D27C (headlines/accents), Marigold #C8551C (MYTH, max 10%), Ivory Silk #F3EBDC (text; every 3rd post is a light Ivory post).
  Type: Bricolage Grotesque ExtraBold (display), Instrument Serif Italic in gold (1-3 word asides only), Manrope (body), Mukta (Hindi). Fonts are in `brand/fonts/`.
  Feed posts are 3:4 (1080×1440), with a gold folio "NO. 0xx · THE HEM EDIT · SERIES" on every post.
- **New characters:** Ms. Hem (magazine stylist, Hue & Hem) and Dr. Mann (psychologist, YouTube). See `brand/CHARACTERS.md`. Format grammar: `brand/REFERENCE_DESK_TALK.md`.
- **Voice:** witty and sharp, it calls the viewer out with love, educates without shaming, and is never a typical fashion-influencer voice.
- **Recurring formats:**
  - *Pinny* (3D mascot; Three.js `scene.html` pipeline). Daily trend reels: Wardrobe Wrapped, Dear Santa.
    Voice: Chatterbox default male, calm. Expression maps are per line (brows, lids, smile or frown).
  - *Granny Regretta* (original 3D witchy granny): case studies such as Balenciaga, in a husky nasal voice.
  - *Teacher cat* (a real cat with sunglasses): dramatic call-out reels.
  - *Timeless vs trend-led* carousels in the lookbook template: timeless on the left, trend on the right, real photos.
  - *Founder explainers* (Divya to camera, for example The Psychology of Buying or the France fast-fashion ban): clean AVTV-style
    visuals, collage plus motion graphics, real B-roll.
  - *101 Villains* (her painting challenge, art reels starting with Goldfinger): a dramatic reveal and quirky colour-droplet minions.
- **Daily task:** a scheduled task at 5:37 am IST finds the top 5 Instagram trends (India and USA) and makes one Pinny reel.
- **Libraries (artifacts):** Explainer Motion Kit, Collage Motion Kit, Product Motion Kit, Art Style Library, Lookbook
  flip template, Psychology of Buying visual board, The Munsell Orange, Hue & Hem 10k plan (links in `toolkit.md`).

## बेटे की परवरिश (YouTube, Hindi; Shorts and long-form)
- **Mission:** help Indian parents raise boys who understand consent from age 5: what "ना" means, respect for girls,
  and later why porn is not what it seems. Aimed at parents of boys first, then girls too.
- **Tone:** a warm, serious, cinematic family drama in Hindi. The characters "hold gravity". Never preachy, never
  explicit, never fear-mongering. No real ad, porn or explicit imagery, even blurred.
- **Cast (Ep1 "ना"):** Narrator (calm, slow, serious), Papa (warm, loud in front of family, soft alone), Mom (calm,
  firm, never shouts), Bua (loud, affectionate, bossy), Aarav at 21 (charming, a little pushy, then learns), Meera at 21 (polite,
  tired, uncomfortable, then relieved), Little Aarav at 5 (playful, confused when stopped), Pihu at 4 (giggly, upset, cheeky).
  Kits and rigs are in `/home/user/parenting/puppet` (kits/, parts/, rig_*.json).
- **Look:** a 2D cut-out puppet style over painted backgrounds (living room, courtyard, terrace, rooftop), 16:9 1920×1080,
  Hindi subtitles in Mukta.
- **Thumbnails:** one face plus one hook line in Hindi, without giving the idea away (for example "उसने कहा 'ना' … अगले 5
  सेकंड"), A/B tested.
- **Next:** Ep1 re-animation with MediaPipe performance capture (she acts each line on video), Rhubarb mouths,
  elbow arms; Ep2 covers sexualised ads in kids' games (Hindi and English) and must never show real ad imagery.
