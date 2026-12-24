Third-party Claude skills (MIT licensed), reviewed and installed 16 Dec 2026:
- Jakeschincariol/instagram-agent-skill: ig-* skills (reel hooks + hook scorer, captions, carousels, viral, plan, audit, DMs, comments)
- coreyhaines31/marketingskills: 53 marketing skills (social, content-strategy, copywriting, marketing-psychology, influencer-marketing, launch ...)
- Remocn/remocn plugin skills, renamed remocn, remocn-add, remocn-setup, remocn-video, remocn-changelog to avoid name clashes
Install: cp -r skill/third_party/* ~/.claude/skills/

Added 22 Dec 2026 for the two director skills. Each was read in full (instructions, scripts, network calls, hidden characters) before copying; no install script was run. SkillSpector has not been run on them.
| Skill | From (commit) | Licence | Changed here |
|---|---|---|---|
| video-director, scriptwriting, voice-direction, sound-design | salomonMuriel/media-production-skills (6ba4284) | MIT | description narrowed, studio note added |
| storyboard | Chefy3x/storyboard-skill (b99722c) | MIT | same |
| brainkit-story, brainkit-voice | novincode/brainkit (f5e6a4b) | MIT | same |
| audio-ducking | vidmoat/skills (ec2c2a9), Buzz Innovations Ltd and Vidmoat Skills contributors | text CC BY 4.0, scripts Apache 2.0 | studio note added |

`voice-direction`'s recording scripts and `video-director/scripts/media_judge.py` call paid services. They do nothing without a key; don't run them without Divya's yes.
Left out: image-generation (paid only), the rest of Vidmoat (needs its editor), Motion Studio (duplicates Remotion, its installer deletes an existing copy, prefers ElevenLabs), Video Gaga (ideas used, nothing copied), Piper (Kokoro already covers offline voices).

Added 24 Dec 2026, chosen by Divya. Checked for network calls, install hooks and hidden instructions before use. SkillSpector was not run.
| Skill | From (commit) | Licence | Changed here |
|---|---|---|---|
| 2d-animation | piyalbasak/2d-animation-skill (a484c7a) | MIT | folders moved to match its links, studio note |
| animation-styles | deenukhan/animation-styles (7f7afbd) | MIT | sample videos left out, studio note. Needs `npm install --ignore-scripts` |
| documentary-video | developer-shanawar/documentary-video-skill (e480abe) | MIT | studio note |
| creative-writing | pavelkudrna83/creative-writing-skill (c60a5a0) | MIT | studio note |
| motion-director | dev-bello/motion-design-director (2894ec8) | MIT | studio note; browser starts when run as root |

Installed as plugins, not copied: screenwriting (jtydhr88/screenwriting-skills 8111087, MIT, but its book and script quotes are not) and speech (melodic-software/claude-code-plugins 71213fb6, MIT).
