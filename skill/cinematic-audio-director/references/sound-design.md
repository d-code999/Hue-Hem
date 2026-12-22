# Sound design

Fewer sounds, better placed. Constant effects were called "irritating" by the owner, so every sound needs a visible or story reason.

## Order
1. **Silence:** mark where there will be no music. Always the reveal, and usually the line about a human cost.
2. **Music:** one idea that changes with the story, not wallpaper. Enter after the hook has landed, thin out for detail, stop dead before the reveal, return changed.
3. **Ambience:** a place (shop floor, street, room tone) when the picture shows one.
4. **Effects:** at most one per visible event, on the frame it happens.

## `mix.json`
See `examples/bombay-time/mix.json` and the header of `scripts/mix.py`. Times are written against words, so they survive re-recording:
`l04.start`, `l04.end+0.45`, `l06:no` (the word), `l04:word#2` (its second use).

## Levels
| Element | Level |
|---|---|
| Music under voice | 14 to 18 dB below it; `duck_db` 6 to 10 on top when it plays alone |
| Duck | down before the word arrives, held through short gaps, back up over about half a second |
| Ambience | 20 to 26 dB below |
| Effects | 6 to 10 dB below; a reveal hit may match the voice if nobody is speaking |
| Master | −14 LUFS, true peak −1.5 dB (mix.py does this) |

## Where sounds come from
Make them first (`earshot`, `sound-design` foley, or a few lines of numpy as in `make_sounds.py`): nothing to license. Otherwise CC0 or free-for-commercial-use only (Pixabay, Freesound CC0, Mixkit). Never non-commercial licences, and never a platform's in-app music inside the file. Write source, author and licence of each file in `assets_ledger.md`.

## Clichés to avoid
Whoosh on every cut, riser before every fact, a boom under every number, sad piano for sympathy, a heartbeat for tension.
