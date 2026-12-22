> **Update 17 Dec 2026:** Ms. Hem and Pinny now live in a story world, *The Hem House* (Season 1, 18–31 Dec). Cast, episodes and art style: `brand/STORY_BIBLE.md`. Cast sheet: `brand/hem_house_cast_v1.jpg`. The Ms. Hem and Pinny looks there replace the ones below where they differ.

# New recurring characters (17 Dec 2026)

Both use the **Desk Talk** grammar (`brand/REFERENCE_DESK_TALK.md`): the host on screen, an off-screen voice asking the viewer's questions, a guessing loop, then a veto game.
Both are **original designs**, dressed in the v3 palette (`brand/BRAND_SYSTEM.md`): 2D illustrated, soft-shaded, with big expressive eyes and readable faces. They are built as cut-out puppets (`pipelines/parenting/puppet/`) with the expression set below.

---

## 1. Ms. Hem: the magazine stylist (Instagram, Hue & Hem)
- **Who:** Editor-at-large of "The Hem Edit". She has styled covers for 20 years and now saves you from your own cart. Late 30s, Indian, very sharp, secretly kind.
- **Look (in brand palette):**
  - sleek black bob with one silver streak;
  - Cherry Madder oversized velvet blazer over an Ivory silk tee;
  - thin gold hoops, and reading glasses on a chain that she lowers to judge;
  - emerald velvet desk with gold-edged garment hang-tags, a measuring tape and a fabric swatch book, in a forest-green room with warm lamp light.
- **Off-screen voice: "Bestie"**, the viewer's proxy: impulsive, funny, always about to buy something. Lines of 1-5 words: "I want this one." "Why?!" "Just tell me!"
- **Voice:** English with an Indian ear, crisp and dry, with a slight smile in the voice. Free TTS: Kokoro `bf_emma` or `bf_isabella` for Ms. Hem (test both) and a brighter `af_*` voice for Bestie. Act every line: pauses before the verdicts.
- **Expressions:** neutral · smirk · eyes closed with a smug smile · eye-roll · glasses lowered with one brow raised · "darling, no" head tilt · rare genuine delight.
- **Catchphrases:** "Darling, no." · "Guess again." · "You don't want it." · "Cost per wear, not price tag." · "Wear it 30 times or don't buy it."
- **Recurring formats:**
  1. *Guess the cost per wear* (price game).
  2. *You don't want it* (veto game: 3 wrong picks, then the right one).
  3. *Ms. Hem reviews your cart* (followers' screenshots; ask for consent first).
  4. *Colour season verdicts* (Hue & Hem scan as the reveal; this is where the app is the hero).
- **Rules:**
  - Every claim about fabric or durability must be sourced; colour-theory claims are framed as colour-analysis guidance, not science.
  - She never shames bodies or budgets. She shames bad value.

### Script 001: "The ₹4,000 blazer" (Reel, about 40 s, 9:16)
```
[0.0] HEM  (eyes closed, smug) "₹4,000 blazer. Guess what it really costs."
[1.8] BESTIE "₹4,000?"
[2.6] HEM  "Much less. Guess again."                      → caption: Guess again.
[3.8] BESTIE "₹400?"
[4.6] HEM  "Less. Worn twice a week for two years…"       → chip: 200 wears
[7.0] HEM  "…₹20 a wear."                                 → big Golden Coin number: ₹20
[8.2] BESTIE "What?"
[8.8] HEM  "And that ₹799 party top you wore once? ₹799 a wear." (glasses down)
--- veto game: 3 tops on the desk, hang-tags ---
[12.0] BESTIE "Okay, I want this one."   (neon orange)
[13.2] HEM  "You don't want it."   BESTIE "Why?"
[14.6] HEM  "Next to cool undertones, neon makes skin look grey." → tag: WRONG SEASON
[17.4] BESTIE "Fine, this one."          (black top)
[18.4] HEM  (eye-roll) "Darling, no. It's your ninth black top." → tag: NO. 9
[21.0] BESTIE "This one?"                (thin tee)
[21.8] HEM  "Paper-thin. In a 2025 Leeds and WRAP test, heavier fabrics lasted longest." → tag: TOO THIN
[26.0] BESTIE "Then what do I buy?!"
[26.8] HEM  (rare smile) "Your colours. Heavier fabric. Goes with six things you own." → gold circle + arrow on the 4th piece
[30.5] HEM  "Send this to the friend with nine black tops." → banner
[33.0] HEM  "Find your colours free. Link in bio."           → chip: huenhem.com
[35.5] BESTIE "…okay, I want this one."   HEM "You can have it." (loops)
```
**Cover:** `NO. 015 · MS. HEM` + "₹4,000 blazer. *₹20 a wear.*"
**Caption, first line:** "Darling, the price tag is lying to you."

---

## 2. Dr. Mann (डॉ. मन): the psychologist (YouTube, Boyneedstoknow; Shorts + long-form)
- **Who:** a fictional child and family psychologist (the name means "mind"). Mid-40s, warm and calm, and unshockable.
  She explains the small daily habits that shape children:
  - **Boys:** taught not to feel, not to hear "no", not to ask for help.
  - **Girls:** taught to over-accommodate. A girl whose feelings were often brushed aside can grow into an adult who says yes to everything and no to herself.
- **Look:**
  - silver-streaked bun, round tortoiseshell glasses;
  - Emerald kurta with an Oxblood shawl;
  - a study with books, a plant and a small chalkboard;
  - her notes are chalk-style sticky notes.
- **Off-screen voice: "Papa" or "Mummy"**, a loving, busy, everyday parent who says the common lines out loud. Never a villain: they say them because their own parents did.
- **Voice:** Hindi-Hinglish, slow, with a smile. Free TTS: Kokoro Hindi female (`hf_alpha` or `hf_beta`) for Dr. Mann and the Hindi male voice for Papa. Or Divya records Dr. Mann herself, which gives better trust.
- **Expressions:** a warm listening nod · a gentle "hmm" with a raised brow · a soft head-shake · hands together explaining · a hopeful smile.
- **Catchphrases:** "आप ये नहीं कहना चाहते।" · "बच्चे बातें नहीं, आदतें सीखते हैं।" · "Feeling को नाम दो।"
- **Safety rules (non-negotiable):**
  - She is labelled a character in the description: "Dr. Mann is a fictional character; content is educational, based on published research, not therapy."
  - Every claim is sourced in the description. No diagnosing, no shaming parents, no explicit content.
  - Topics touching abuse include a helpline line (verify the current Indian number at publish time).
- **Recurring formats:**
  1. Short: *"आप ये नहीं कहना चाहते"* (veto game on 3 everyday sentences, then the better sentence).
  2. Short: *"Guess the age"*: at what age does a child learn X?
  3. Long-form (8-12 min, cinematic documentary): *रोज़ की 5 गलतियाँ*, one habit per chapter, each with a story, the research and the swap.
  4. It fits the recommended channel direction (`brief/YOUTUBE_DIRECTION.md`): the psychology of boys (and girls), built on everyday moments.

### Script 001: "3 lines parents say every day" (Short, about 45 s, Hindi)
```
[0.0] PAPA   "रोज़ बेटे से यही कहता हूँ: 'लड़के रोते नहीं।'"   → chalk note 1
[2.2] MANN   "आप ये नहीं कहना चाहते।"     PAPA "क्यों?"
[4.0] MANN   "वो रोना बंद नहीं करेगा… बताना बंद कर देगा।"  → caption: बताना बंद
[7.5] MUMMY  "और बेटी से: 'दीदी हो, adjust कर लो।'"          → chalk note 2
[9.6] MANN   "ये भी नहीं।"                MUMMY "पर क्यों?!"
[11.0] MANN  "जो बच्ची हर बार adjust करती है, वो बड़ी होकर 'ना' कहना भूल जाती है।" → caption: 'ना' भूल जाती है
[15.8] PAPA  "ठीक है… 'मैंने कहा ना, बस!'"                     → chalk note 3
[17.6] MANN  (soft head-shake) "बात बंद, तो भरोसा बंद।"
[20.5] BOTH  "तो फिर क्या कहें?!"
[21.5] MANN  (hopeful smile) "बेटे से: 'रोना ठीक है। बताओ क्या हुआ?'"  → gold circle on a new note
[25.5] MANN  "बेटी से: 'तुम्हारी ना भी उतनी ही ज़रूरी है।'"
[29.0] MANN  "बच्चे बातें नहीं, आदतें सीखते हैं।"
[32.0] MANN  "ये उस parent को भेजिए जो रोज़ ये कहता है।"         → banner
[35.0] MANN  "पूरी बात: 'रोज़ की 5 गलतियाँ', चैनल पर।"             → end card (Short → long-form)
```
**Before publishing:** source the claims about emotional suppression in boys and about emotional neglect and people-pleasing in the description (peer-reviewed or reputable bodies). Soften any claim that can't be sourced.
**Thumbnail (long-form):** Dr. Mann's face (gentle, raised brow) + a chalk note "लड़के रोते नहीं" crossed out in Cherry Bright.

---

## Production order
1. Divya approves the palette and the character looks (this file + `brand/hue_hem_brand_board_v3.jpg`).
2. The head assigns a bot to draw each character turnaround and expression sheet as an SVG cut-out puppet in brand colours, using free tools only, then rig it in `pipelines/parenting/puppet/`.
3. First pieces: Ms. Hem Script 001 (Instagram Reel) and Dr. Mann Script 001 (YouTube Short), then judge them on shares.
