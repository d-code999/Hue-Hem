# Test film: "The city that refused the time" (47 s, 16:9)
A test of the skill, not a post for either channel. Everything is made by code: no stock, no paid service.

```bash
PY=~/.bkp/py/bin/python; S=../../scripts
$PY make_sounds.py sounds
$PY $S/narrate.py performance.json --out audio
$PY $S/mix.py mix.json --audio audio --out audio/mix.wav
# picture: copy Film.tsx and audio/timing.json into a Remotion 4 project with @remotion/google-fonts, then
npx remotion render Film.tsx BombayTime film.mp4 --muted
$PY $S/mix.py mix.json --audio audio --out audio/mix.wav --video film.mp4 --mux final.mp4
$PY $S/pacing_qa.py --audio audio --mix audio/mix.wav --video final.mp4
```

## Facts
| Claim | Source | Note |
|---|---|---|
| India's standard time took effect on 1 January 1906 | [Live History India](https://livehistoryindia.com/story/eras/indian-standard-time) | |
| Bombay Time ran 39 minutes behind it, and leaders opposed the change because the public hadn't been consulted | [Wikipedia: Bombay Time](https://en.wikipedia.org/wiki/Bombay_Time) | |
| It outlasted British rule | same | Sources disagree on the end (1950 or 1955), so the film says "into the 1950s" and "more than forty years" |
