# Hem House episode pipeline (2D, free tools)
1. `ep01/script.py`: lines (TTS text in Devanagari for Hindi voices), pauses, captions (`CAP`), voices.
2. `ep01/voice.py`: edge-tts Indian voices. It trims each line, squeezes long pauses inside lines, and writes `build/vo.wav` and `build/lines.json`.
   Run it with `CA_BUNDLE=/root/.ccr/ca-bundle.crt` in the cloud container.
3. `lib/chars.py`: the expression system. It takes the brand SVGs and changes eyes (wide, lidded, closed, happy, pupil look), brows (raise and tilt), mouths (rest shapes plus 3 talk shapes for lip-sync) and Pinny's pins.
   `lib/poses.py` renders every pose to PNG.
4. `lib/render_els.js`: renders captions, name tags, props and backgrounds from HTML (`build/els.html`, `build/bg.html`).
5. `ep01/build_ep.py`: the beat sheet. Each line maps to a shot, the expressions, overlays, punch-ins, shakes and SFX.
   - Lip-sync is driven by the voice energy. Blinks, breathing and a talking bob are added on top.
   - `chunk k n` renders in parallel; `mux n` adds the mix.
6. `lib/sfx.py`: all SFX and the pizzicato music bed are synthesised (no licences needed).
7. Final pass: `loudnorm I=-14` gives `out/HemHouse_Ep01_The_Intern.mp4`.

To make Ep 2, copy `ep01/`, then rewrite `script.py` and the `P` beat sheet in `build_ep.py`.
