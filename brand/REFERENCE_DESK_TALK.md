# Reference breakdown: the "desk talk" style (Divya's screen recording, 17 Dec 2026)

**Source:** a sponsored Reel by @feelsupr (a protein brand), 48 s. On screen: **7,673 likes, 46 comments, 5,266 shares**. A share count that high (about 0.7 shares per like) means people send it to friends; that is exactly our target behaviour.
A second recording with audio (60 s) was transcribed with faster-whisper. We copy the **grammar**, never the brand, character, art or lines.

## The transcript (it is a two-voice conversation)
Host = the character on screen. Friend = an off-screen voice that speaks for the viewer.
```
HOST   ₹1,000? It's clean plant protein, not whey. 23 grams a scoop, no bloating, no heaviness.
HOST   Much less. Guess again.
FRIEND 4,000?
HOST   It has inositol and shatavari for your hormones, plus biotin and vegan collagen for hair and skin.
HOST   Even less. Guess again.
FRIEND Just tell me the price.
HOST   Okay, listen. With every 1 kg pack you get a shaker, a tumbler, a tote and two cookies. All free.
FRIEND What?
HOST   Yeah. But stock is very limited… tap below and grab yours.
-- second half: the veto game --
FRIEND I want to drink this.      HOST You don't want it.  FRIEND Why?  HOST Because it's whey. It'll leave you bloated and heavy.
FRIEND Okay, I want this one.     HOST You don't want it. It's full of sugar and junk your body can't process.
FRIEND Okay, I want this one.     HOST You don't want it. It was designed for men and doesn't care about your hormones.
FRIEND I want it.                 HOST You can have it. (reveal: our product)
```
**The mechanics we take:**
- **Two voices.** The friend asks the viewer's real questions ("just tell me the price", "why?"), so the expert never lectures; she answers.
- **The guessing loop.** "Guess again" ×2 keeps people watching for the answer (curiosity + retention), and each wrong guess slips in one benefit.
- **The veto game.** "I want this one" / "You don't want it" / "Why?" / reason. It repeats three times, with a different reason each time, and the 4th pick is the right one. The rhythm is very satisfying, and every reason is a mini-lesson.
- **Pace.** About 175 words a minute, no pauses longer than 0.3 s, and the friend's lines are 1-5 words.
- Two full games in 60 s: a price game (0-35 s) and a veto game (36-60 s), so it loops.

## What it does, beat by beat
1. **Cold open mid-conversation.** The character is already talking: "Much less." The viewer feels they walked into a chat.
2. **A price or answer guessing game with the viewer.** "₹4,000?" (eyes closed, smug) → "Guess again." → "What?!" Each beat is one or two words and one expression change.
3. **Objects pop onto the desk as they're mentioned:** the product, a shaker, a tumbler, a tote. Yellow "FREE" stickers stack up. The value builds up visually.
4. **Ingredient chips:** clean white rounded cards with an icon and one word (Inositol, Shatavari, Biotin) slide in, with a serif-italic label "for your hormones". Information goes into icons, not paragraphs.
5. **A "this or that" game, around 0:30:** three cups on the desk. A hand-drawn yellow circle and arrow pick one ("I want to…"). The character vetoes it ("You don't want it.") and explains why ("Because it's whey… bloated"). Sticky-note labels go on each cup. The verdict: "I want this."
6. **The CTA sits mid-video, not just at the end:** "free goodies with every 1 kg+ pack · TAP BELOW ↓". Then a second loop starts, so it rewatches well.
7. **A banner to stop the scroll:** "Tired of protein ALWAYS being made for men? WATCH THIS!", a relatable grievance plus a command.

## Why it gets shared
- It feels like a friend with an opinion talking to you, not an ad. Sassy expressions (eye-roll, smug closed eyes, raised brow) carry the jokes.
- The audience is named and the grievance is relatable ("made for men"), so people send it to someone who has that problem.
- Speed: a new caption every 1-2 s, an expression change on almost every beat, and a new object every 3-4 s.

## Our version ("Desk Talk" format) for both channels
| Element | Theirs | Ours |
|---|---|---|
| Host | Illustrated woman in a teal blazer | **Ms. Hem** (Instagram) and **Dr. Mann** (YouTube). Our own designs, in our palette. |
| Desk | Mint desk, sunset window | Emerald velvet desk in a forest-green room with a warm gold lamp (Ms. Hem); an emerald and oxblood study with a chalkboard (Dr. Mann) |
| Game | Price guess, 3 cups | Price or cost-per-wear guess; **3 garments or 3 parenting sentences** on the desk |
| Pick marker | Yellow circle + arrow | Golden Coin hand-drawn circle + arrow |
| Labels | Yellow sticky notes | Ivory hang-tags with gold edges, tied with string, and chalk sticky notes for Dr. Mann |
| Info chips | White icon cards | Ivory cards with a forest line icon + one word, edged in the series colour |
| CTA | "TAP BELOW" | "Send this to ___" mid-video + "Free colour scan ↓" (Hue & Hem), or "Part 2 on the channel" (Dr. Mann) |

**Build:** 2D cut-out puppet rig (`pipelines/parenting/puppet/`) with an expression set, captions in our type, and objects animated in with Remotion or GSAP. Voice from free TTS (Kokoro), acted per line with pauses.
