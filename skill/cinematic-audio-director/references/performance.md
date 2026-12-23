# Directing the voice

> For any story, `tell-it-like-a-friend` comes first and outranks this page: record whole passages, few pauses. The table below suits documentary narration.

## Work out the thought first
For each line answer: who is speaking to whom, what do they know that the listener doesn't, and what should change in the listener's face? The answer decides the delivery. "Sad voice" is not a direction; "saying it quickly because they don't want to be asked about it" is.

## Jobs and starting values
| Job | How it is said | speed | pitch | Pause after (long / short form) |
|---|---|---|---|---|
| setup | plain, close, like telling one friend | 1.0 | 0 | 0.40 / 0.26 |
| build | quicker, each line leaning into the next | 1.05 to 1.12 | 0 | 0.30 / 0.20 |
| turn | slows, something is off | 0.90 to 0.95 | 0 | 0.60 / 0.39 |
| reveal | lower, simpler, no decoration | 0.82 to 0.90 | −0.5 to −1 | 1.00 / 0.65 |
| land | warm or dry, settles on the last word | 0.90 | −0.4 | 1.20 / 0.78 |
| section | closes a chapter | 0.95 | 0 | 1.40 / 0.91 |

These are starting points. If every line follows the table exactly, it will sound like a table.

## Rules that make synthetic voices human
- **Change speed between lines, not inside a word.** A build that accelerates into a slow reveal is the strongest effect available.
- **Quiet beats loud for shock.** Drop the reveal 0.5 to 1 dB and take the music away.
- **One stressed word a line,** and it is the new information. Never stress adjectives.
- **Write the breath in** once or twice a film, before the word that hurts. Never at commas or lists.
- **Pitch stays inside ±1.5 semitones.** Beyond that it sounds processed.
- **Whole passages, not single lines.** Record from one event to the next interruption in one take. (Changed 23 Dec 2026: line-by-line takes made every film sound read out.)
- **Numbers and names** are spelled as spoken in `spoken`; `text` keeps the caption form ("39" / "thirty-nine").
- **Three takes for the hook and the reveal** with different speed or voice. Keep the one that changes the meaning, not the smoothest.

## Hindi and Hinglish
- Kokoro voices: `hf_alpha`, `hf_beta` (female), `hm_omega`, `hm_psi` (male); set `lang` to `hi`.
- Write `spoken` in Devanagari, including English loanwords (ब्रांड, फैशन). Keep `text` in the script the caption should show.
- Hindi puts the verb last, so the emphasis and the pause usually sit just before it.
- Whisper matches Hindi less exactly than English: treat 80% and up as fine after reading the transcript.

## Using a real recording
Set `"take": "path.wav"` on each line. The tool trims, levels and times it like any other take. Keep breaths that carry feeling; cut only mouth noise and false starts. A real voice is never cloned without the speaker's clear consent.
