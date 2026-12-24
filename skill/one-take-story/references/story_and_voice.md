# Story and voice

## Beat map (times for a 60 second film)
| At | Beat | Job |
|---|---|---|
| 0 to 3 s | **Strange act** | one person does something that makes no sense. No name, no date |
| 3 to 9 | **Everyone misreads it** | a clerk, a neighbour, the town. We think we know better |
| 9 to 14 | **The object** | shown, touched, not explained |
| 14 to 17 | **The question** | said aloud, in under six words |
| 17 to 27 | **It gets worse, or funnier** | a side character gets the laugh |
| 27 to 33 | **Now the date and place** | it was true all along; one line of context |
| 33 to 45 | **One, ten, everyone** | the idea spreads. This is where the useful part lives: five outfits, five colours, five places |
| 45 to 52 | **Open the object** | the answer, short |
| 52 to 58 | **The turn** | one line that changes what the viewer thinks of their own wardrobe |
| 58 to 60 | **Back to line one** | the last words need the first words to finish |

Give a clue every 8 to 10 seconds. If a stretch adds no clue, laugh or trouble, cut it.

## How it is written
- Someone who saw it is telling it. "He", "she", "the clerk". Present tense.
- One picture per sentence. If the camera can't show it, cut it.
- Follow two or three short sentences with a longer one. All short sounds like a list.
- Side characters speak in one line, and it is rude, silly or hungry.
- State the rule once, plainly, in under eight words.
- Numbers come late, two at most, side by side.
- Never open with a lesson, "did you know", "are you tired", a year or a brand.
- Follow, share and Hue & Hem lines sit inside the story. The reference has none; Divya has asked for all three.

## How it is said
Sample direction for the free voice (Qwen3-TTS voice design, `pipelines/one_take/audio/`):
*A warm woman in her thirties, low, smooth and dry. She knows how it ends and is enjoying keeping it from you.*
- About 205 words a minute, pauses included (Divya picked narrator B, 24 Dec 2026: 150 was too slow). Shorten the pauses first, then lift the tempo a little with pitch untouched: `scripts/tighten.py out.wav 1.13 0.42 line1.wav line2.wav`. The pause before the turn stays the longest.
- Full second of air before the reveal and after the turn. No music in that second.
- Down at the end of a sentence. Up only on the question.
- The funny line is thrown away, never sold.
- Side characters get their own voice, one line each.
- Never clone the reference narrator or any real person.
