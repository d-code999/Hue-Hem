# Free toolbox: what each tool is for and who uses it

Install everything with `bash tools/setup_free_tools.sh` (about 1-2 min; safe to re-run). `WITH_HEAVY=1` adds whisperX and demucs.
Every bot runs it at the start of its session. Checked 16-17 Dec 2026 (versions and licences from PyPI and npm); tested in a cloud container.

| Tool | Licence | Latest | What we use it for | Used by |
|---|---|---|---|---|
| **trendspyg** | MIT | 1.9.0, Oct 2026 | Google Trends: India daily trending searches (RSS) and interest-over-time for topic scoring. Replaces **pytrends**, which was archived in Apr 2025. Tested: returns India trends. | Head (research) |
| **yt-dlp** | Unlicense | 2026.12.12 | Downloads reference and competitor videos **for analysis only** (hooks, pacing, structure). Never re-upload anyone's footage. | Head, both bots |
| **PySceneDetect** | BSD-3 | 0.7.4, Dec 2026 | Finds the cuts in a reference video to measure pace (seconds per shot). | Head (art direction) |
| **youtube-comment-downloader** | MIT | 0.1.84 | Mines comments on our videos and competitors' for topic ideas, objections and audience language. | Head, YT bot |
| **faster-whisper** | MIT | 1.2.1 | Fast transcription with word timings, for captions and reference transcripts. Use the `large-v3` model for Hindi. | Both bots |
| whisperX (heavy) | BSD-2 | 3.8.6 | Sharper word-level alignment for karaoke-style captions. | Both bots |
| **auto-editor** | Unlicense | 31.12, Dec 2026 | Cuts silences and long pauses from Divya's voice recordings automatically (she asked for "remove long pauses, make it crisp"). | YT bot |
| **rembg** | MIT | 2.0.93, Dec 2026 | Cuts subjects out of photos for thumbnails and covers. | Both bots |
| demucs (heavy) | MIT | 4.1.0 | Separates voice from music and noise to clean recordings. | YT bot |
| **Manim Community** | MIT | 0.22.1, Oct 2026 | Precise animated diagrams, maps, counters and data for documentary explainers. Installed in a venv at /opt/manim. | Both bots |
| Kokoro / Chatterbox / Piper | Apache / MIT / MIT | already in pipelines | Free AI voices (Hindi via Kokoro). | Both bots |
| **cinematic-audio-director** (ours) | free parts only | 22 Dec 2026 | Directed narration, pauses, word timings, music ducking, mastering and the audio pacing check. | Both bots |
| edge-tts | LGPL-3.0 | 7.4.2 | Optional extra voices. Free, but unofficial, and sends the script to Microsoft; Kokoro comes first. | Optional |
| Remotion | Free for individuals and small teams (own licence) | 4.0.550 | Code-driven motion graphics; Remotion skills are installed. | Both bots |
| Motion Canvas | MIT | 3.17 (Dec 2024, slower updates) | Alternative code animation engine. Use only if Remotion can't do a shot. | Optional |

## Open-source "video studio" repos to evaluate before adopting
They are free, but the head checks each one first, and a bot attaches it with add_repo when needed.
- **OpenMontage** (github.com/calesthio/OpenMontage): an agentic video-production system with many pipelines and agent skills, made to run inside coding assistants.
  Mine it for pipelines and skills. Check its licence and the cost of each provider it calls before using it; some steps call paid APIs.
- **short-video-maker** (github.com/gyoridavid/short-video-maker, MIT): text → Short using Kokoro + Whisper + Pexels + Remotion, run as an MCP or REST server.
  Useful for fast stock-footage Shorts. Free Pexels key needed.
- **Not recommended:** mass "faceless auto-Shorts" generators (MoneyPrinter-style). YouTube's inauthentic and repetitive content rules can demonetise or limit a channel that posts template spam. Volume must still be original.

## Not free, so not used (unless Divya decides)
- vidIQ research credits, Apify paid actors, ElevenLabs, and paid image or video generators.
- GPU tools (ComfyUI or Stable Diffusion locally) need a GPU, and our cloud containers have none.
