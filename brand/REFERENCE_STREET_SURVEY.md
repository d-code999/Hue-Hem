# Reference style: "street survey" conversation reels (Divya, 18 Dec 2026)

Source: an Instagram story Divya screen-recorded (26 s). A clipboard "surveyor" stops a man at a bus stand; the conversation flows line by line to a twist (he turns out to be the bus driver), then cuts to a reaction meme.
The recording has no audio, so this read is from the frames.

## What to copy (mandatory for the "Street survey" format, and the expression rules apply to every Reel and Short)
1. **Expressions do the storytelling.** Big, readable faces:
   - eyes half-lidded when smug, wide when shocked;
   - eyebrows angled when judging;
   - mouth open on the outrage line.
   - **The expression changes on every line**, and the listener reacts while the speaker talks.
   - Props carry attitude: a sip of coffee before a smug answer, a clipboard pointed like a finger.
   - Rig: Tia, Ms. Hem and Mr. Markdown need at least **8 expressions** each: neutral, smug, shocked, sceptical, angry, embarrassed, proud, frozen.
2. **Conversation flow.** Short lines (3-8 words). Question → confident answer → follow-up → the answer gets worse → judgement → **twist** → freeze on the reaction face. No narrator, no explaining.
3. **Captions word by word**, big bold white with a dark outline, one keyword per line in red (our Cherry Bright #E23B4E). They sit in the middle band (y 800-1250), **never over a face**.
4. **One fixed, detailed background** (a mall entrance for us), so all the attention goes to the faces. Background people react at the twist.
5. **Top hook text** for 2 s: "Wait for the twist 😜" style, ours in brand fonts: "Do YOU know your colours?"
6. **Ending:** freeze on the stunned face for 0.5-1 s, then a hard cut. Optional 1 s reaction beat (our own character, never someone else's meme footage).
7. **Length** 20-30 s. **Timing:** a beat of silence before the twist line (Divya's "hook, pause, punchline").

## Our series: "Mall Survey" (Tia with a clipboard outside CITY MALL, a generic mall, no real branding)
Every survey teaches one true fact and leads softly to an app feature. Shoppers are new side characters (design 4-6 varied shoppers across Monk 5-10, all ages, men and women). Until they exist, the frame-1 previews use Ms. Hem as a stand-in.

### Flagship script: "Do you know your colours?" (26-28 s)
| t | Who | Line | Expression / action |
|---|---|---|---|
| 0.0 | Top text | "Do YOU know your colours? 👀" | Mall wide shot, shoppers passing |
| 0.3 | TIA | "Excuse me ma'am! Quick survey?" | Bright, clipboard up |
| 1.6 | SHOPPER (6 bags) | "Make it quick, sale ends at 9." | Sunglasses down, impatient |
| 3.0 | TIA | "Do you know your colours?" | Pen ready |
| 4.2 | SHOPPER | "Obviously. Black." | Smug, sips coffee |
| 5.4 | TIA | "Just… black?" | One eyebrow up |
| 6.4 | SHOPPER | "Black goes with everything, darling." | Hair flick |
| 8.0 | TIA | "And what's in the bags?" | Leans in |
| 9.0 | SHOPPER | "Black. Black. And… black." | Proud, lifts each bag |
| 11.0 | TIA | "How many black tops at home?" | Writing |
| 12.2 | SHOPPER | "Maybe… forty?" | Eyes shift sideways |
| 13.4 | TIA | "And how many do you wear?" | Deadpan |
| 14.6 | SHOPPER | "…" (beat) "Two." | Freezes, small voice |
| 16.0 | TIA | "So why buy more?" | Tilted head |
| 17.0 | SHOPPER | "Because I have NOTHING to wear!" | Outraged, bags swing |
| 19.0 | BYSTANDER (passing teen) | "Aunty, your top is navy." | Doesn't stop walking |
| 20.4 | SHOPPER | (looks down) | **Frozen shock face**, 1 s hold, silence |
| 21.6 | TIA | (to camera) "Do you know YOUR colours?" | Sly smile, clipboard tap |
| 23.5 | Card | "Find your colours, then shop. huenhem.com" | 1.5 s |
| 25.5 | Hard cut back to frame 1 (loop) | | |

- **Truth check:** there are no statistics in it; it's a relatable sketch. The facts live in the explainer pieces.
- **Share:** "Send to your all-black friend."
- **Comment:** "What colour is 40% of your wardrobe?"
- **Caption first line:** "Asked a shopper if she knows her colours. The twist 😭"

### Other Mall Survey episodes (in the calendar, one a day)
Calendar ids 19-1, 20-2, 21-3, 22-2, 23-4, 24-3, 25-1, 26-4, 27-3, 28-4 and 29-2 each carry a question, a confident answer and a twist (`bots/calendar/dec19_30.py`, SURVEY). Each twist must be true to the fact the episode teaches.

## Cast v2 (18 Dec 2026, waiting for Divya's approval on the review board)
- Generator: `brand/characters/v2/make_chars.py`. It writes `<character>_<expression>.svg` (600x900).
  - Characters: tia, ms_hem, mr_markdown, shopper.
  - Expressions: neutral, happy, smug, shocked, sceptical, angry, embarrassed, frozen.
- Previews: `expression_sheet.jpg`, `scene_mall_survey_open.jpg`, `scene_mall_survey_twist.jpg`.
- Style: a big head (about 40% of height), large white eyes with thick outlines, eyelids for smug or sceptical looks, and thick eyebrows drawn above the hair so they always show. Simple mouths with big shape changes, plus a blush, sweat drop or anger mark as accents. Identity kept from v1:
  - **Tia:** curls, gold clip, hoops, lavender hoodie.
  - **Ms. Hem (the stylist), revised 18 Dec per Divya:** a snatched face (high cheekbones, narrow V jaw), big brunette 1980s curls, red lipstick, winged eyeliner and lashes, a mole beside her lips, cherry blazer with 80s shoulders, gold drop earrings.
  - **Mr. Markdown, revised 18 Dec per Divya:** back to the original tall, narrow price-tag face, with a creepy wide toothy grin in most expressions (clenched teeth when angry or frozen, an open toothy O when shocked), curled moustache, 'ENDS TONIGHT', lime suit.
- **Animation:** swap the expression SVG on each line, tween the eyebrows and pupils between poses, blink every 3-5 s, and add a small head tilt on emotional lines.
- **Next:** add mouth visemes for lip-sync (Rhubarb A-H) and arms/hands, once Divya approves the look.
