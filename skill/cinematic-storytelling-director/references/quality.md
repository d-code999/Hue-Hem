# Quality control

Watch the final file, not the project. Pull a still at every beat plus frame 0 and the last frame, and strips around each fast move. Write `qc.md` with a verdict and evidence for each line.

| Check | Fails when |
|---|---|
| Opening | frame 0 doesn't show the conflict; the voice or movement starts late; it could open any other video |
| Story | a beat changes nothing; the turn is missing or arrives in the last seconds |
| Words | a sentence can be removed without loss; the voice says what the picture shows |
| Picture | muted, a stranger can't tell what it is about |
| Slideshow test | more than a quarter of the shots are text on a background or a still with a zoom; three shots alike in a row |
| Pacing | the film holds past the thought, or cuts before the text can be read |
| Transitions | a cut jars without meaning to; a transition calls attention to itself |
| Sync | a reveal shows before its word; `pacing_qa.py --video` reports drift |
| Audio | `pacing_qa.py` has a FAIL, or an unexplained WARN |
| Consistency | colour, type, line weight or character changes between shots |
| Legibility | text sits over a busy area, a face or the phone app's buttons; small on a phone |
| Facts | any spoken or on-screen claim, date, map or number isn't in `facts.md` |
| Rights | a file is missing from `assets_ledger.md` |
| Ending | it summarises, moralises or trails off |
| Playbook | any Gate line (section 9) is unanswered |

Score it out of 10 against the best video of its kind. Fix anything under 9, then re-render and check again: a fix often breaks its neighbour.

Say what you couldn't check. You can measure sound but not hear it, and see frames but not watch at speed, so ask for one human viewing on a phone before it is posted.
