#!/usr/bin/env python3
"""Perform a narration script: one directed take per line, exact pauses, word timings and captions. Free engines only.

  narrate.py performance.json --out build/audio [--no-align] [--whisper small] [--only l03]

performance.json
{ "lang": "en-gb", "engine": "kokoro", "voice": "bm_george", "speed": 0.95, "format": "long", "lead": 0.5, "tail": 1.2,
  "lines": [
    { "id": "l01", "text": "But something strange happened.",     caption text, required
      "spoken": "...",        what the voice says if it differs (numbers, names); [0.4] inside it is a held pause in seconds
      "job": "turn",          setup | build | turn | reveal | land | section   (sets the default pause after the line)
      "direction": "slower, curious, controlled",   note for humans; the numbers below are what the engine obeys
      "speed": 0.9, "pitch": -0.5, "gain": -1.0,    rate multiplier, semitones, dB
      "emphasis": ["strange"],                      words lifted about 2 dB (needs alignment)
      "pause": 0.7,           seconds of silence after the line; overrides the default
      "take": "takes/l01.wav" } ] }                 use a recorded take instead of a synthetic voice

Engines: kokoro (offline), edge (free Microsoft online service; sends the script text to Microsoft), take (own recording).
Writes narration.wav, timing.json, captions.srt and takes/. Unchanged lines are reused from cache.
"""
import argparse, asyncio, difflib, glob, hashlib, json, os, re, sys, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audio_lib import SR, active_rms, die, load_json, norm_word, read, run_filter, save_json, trim, write

KOKORO = os.environ.get("KOKORO_DIR", os.path.expanduser("~/.bkp/kokoro"))
VOICE_RMS = 10 ** (-20 / 20)
# Seconds of silence after a line, by what the line does. Starting points, not laws: set "pause" when the story needs it.
PAUSE = {"setup": 0.40, "build": 0.30, "turn": 0.60, "reveal": 1.00, "land": 1.20, "section": 1.40}
SHORT = 0.65  # Reels and Shorts keep the same shape, tighter


def default_pause(line, short):
    p = PAUSE.get(line.get("job", "setup"), 0.4)
    end = line["text"].rstrip()[-1:]
    if end in ",;:":
        p = min(p, 0.25)
    elif end == "…" or line["text"].rstrip().endswith("..."):
        p = max(p, 0.8)
    return round(p * (SHORT if short else 1), 3)


class Kokoro:
    model = None

    def say(self, text, voice, speed, lang):
        if Kokoro.model is None:
            try:
                from kokoro_onnx import Kokoro as K
            except ImportError:
                die("kokoro-onnx missing: run with ~/.bkp/py/bin/python")
            Kokoro.model = K(f"{KOKORO}/kokoro-v1.0.onnx", f"{KOKORO}/voices-v1.0.bin")
        if voice not in Kokoro.model.get_voices():
            die(f"Kokoro has no voice {voice!r}; choose from {', '.join(Kokoro.model.get_voices())}")
        a, sr = Kokoro.model.create(text, voice=voice, speed=float(np.clip(speed, 0.5, 2)), lang=lang)
        return run_filter(np.asarray(a, np.float32).reshape(-1), "anull", sr)


class Edge:
    def say(self, text, voice, speed, lang):
        try:
            import edge_tts
            from edge_tts import network
        except ImportError:
            die("edge-tts missing: uv pip install edge-tts (free; optional)")
        ca = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
        if ca:  # trust a corporate or cloud proxy's CA as well; verification stays on
            network.SSL_CTX.load_verify_locations(cafile=ca)
        with tempfile.NamedTemporaryFile(suffix=".mp3") as f:
            rate = f"{round((speed - 1) * 100):+d}%"
            asyncio.run(edge_tts.Communicate(text, voice, rate=rate).save(f.name))
            return read(f.name)


ENGINES = {"kokoro": Kokoro, "edge": Edge}


def perform(line, cfg, base):
    """One line -> trimmed, levelled audio."""
    if line.get("take"):
        x = trim(read(os.path.join(base, line["take"])))
    else:
        engine = ENGINES[line.get("engine", cfg.get("engine", "kokoro"))]()
        speed = cfg.get("speed", 1.0) * line.get("speed", 1.0)
        parts = re.split(r"\[(\d+(?:\.\d+)?)\]", line.get("spoken", line["text"]))
        x = np.zeros(0, np.float32)
        for i, part in enumerate(parts):
            if i % 2:
                x = np.concatenate([x, np.zeros(int(float(part) * SR), np.float32)])
            elif part.strip():
                y = engine.say(part.strip(), line.get("voice", cfg["voice"]), speed, line.get("lang", cfg.get("lang", "en-gb")))
                x = np.concatenate([x, trim(y)])
    if not len(x):
        die(f"{line['id']}: the engine returned no audio")
    if line.get("pitch"):
        x = run_filter(x, f"rubberband=pitch={2 ** (line['pitch'] / 12):.5f}:pitchq=quality:formant=preserved")
    x = x * (VOICE_RMS / max(active_rms(x), 1e-6)) * 10 ** (line.get("gain", 0) / 20)
    return x.astype(np.float32)


class Aligner:
    def __init__(self, size, lang):
        self.size, self.lang, self.m = size, lang[:2], None

    def load(self):
        try:
            from faster_whisper import WhisperModel
        except ImportError:
            die("faster-whisper missing: run with ~/.bkp/py/bin/python, or pass --no-align")
        self.m = WhisperModel(self.size, device="cpu", compute_type="int8")

    def cached(self, take, x, spoken, text):
        """Word times for a take, remembered beside it so a pause or mix change never re-transcribes."""
        path = f"{take[:-4]}.{self.size}.json"
        if not os.path.exists(path):
            save_json(path, self.words(x, spoken, text))
        return load_json(path)

    def words(self, x, spoken, text):
        """Script words with heard times, plus what the recogniser heard. Audio goes in as an array: no file decoding."""
        if self.m is None:
            self.load()
        y = run_filter(np.concatenate([np.zeros(SR // 5, np.float32), x, np.zeros(SR // 5, np.float32)]), "anull")
        y = np.interp(np.arange(0, len(y), 3), np.arange(len(y)), y).astype(np.float32)  # 48k -> 16k
        segs, _ = self.m.transcribe(y, language=self.lang, word_timestamps=True, beam_size=5)
        heard = [(w.word.strip(), max(0, w.start - 0.2), max(0, w.end - 0.2)) for s in segs for w in s.words]
        script = spoken.split()
        a, b = [norm_word(w) for w in script], [norm_word(w[0]) for w in heard]
        t = [None] * len(script)
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
                for k in range(i2 - i1):
                    t[i1 + k] = (heard[j1 + k][1], heard[j1 + k][2])
        # The recogniser writes numbers as digits, so the caption text is an equally fair reference.
        score = max(difflib.SequenceMatcher(None, r, "".join(b), autojunk=False).ratio()
                    for r in ("".join(a), "".join(norm_word(w) for w in text.split())))
        return t, " ".join(h[0] for h in heard), score


def fill(words, times, dur):
    """Give unmatched words a share of the gap between matched neighbours, by length. Marked est."""
    times = list(times) if times else [None] * len(words)
    out, i = [], 0
    while i < len(words):
        if times[i]:
            s, e = times[i]
            s = max(s, out[-1]["end"] if out else 0)
            out.append({"w": words[i], "start": min(s, dur), "end": min(max(e, s + 0.03), dur)})
            i += 1
            continue
        j = i
        while j < len(words) and not times[j]:
            j += 1
        lo, hi = (out[-1]["end"] if out else 0.0), (times[j][0] if j < len(words) else dur)
        hi = max(hi, lo)
        size = [len(w) + 1 for w in words[i:j]]
        for k, w in enumerate(words[i:j]):
            s, e = lo + (hi - lo) * sum(size[:k]) / sum(size), lo + (hi - lo) * sum(size[: k + 1]) / sum(size)
            out.append({"w": w, "start": s, "end": e, "est": True})
        i = j
    return out


def srt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def captions(lines, max_chars):
    cues = []
    for l in lines:
        disp, words = l["text"].split(), l["words"]
        same = len(disp) == len(words)
        cur, cues_l = [], []
        for w in disp:
            if cur and len(" ".join(cur + [w])) > max_chars:
                cues_l.append(cur); cur = []
            cur.append(w)
        cues_l.append(cur)
        k = 0
        for c in cues_l:
            if same:
                s, e = words[k]["start"], words[k + len(c) - 1]["end"]
            else:  # caption and spoken text differ: share the line by length
                span = l["end"] - l["start"]
                s, e = l["start"] + span * k / len(disp), l["start"] + span * (k + len(c)) / len(disp)
            k += len(c)
            cues.append([s, e, " ".join(c)])
    for i, c in enumerate(cues):  # hold briefly, never overlap
        c[1] = min(c[1] + 0.25, cues[i + 1][0] if i + 1 < len(cues) else c[1] + 0.25)
    return "\n".join(f"{i}\n{srt_time(s)} --> {srt_time(e)}\n{t}\n" for i, (s, e, t) in enumerate(cues, 1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script"); ap.add_argument("--out", default="build/audio")
    ap.add_argument("--no-align", action="store_true", help="skip Whisper; word times are estimated")
    ap.add_argument("--whisper", default="small", help="faster-whisper size (Hindi: large-v3 is far better, slower)")
    ap.add_argument("--only", nargs="+", help="re-perform just these line ids")
    ap.add_argument("--caption-chars", type=int, default=42)
    a = ap.parse_args()
    cfg = load_json(a.script); base = os.path.dirname(os.path.abspath(a.script))
    lines = cfg.get("lines") or die("no lines in the script")
    ids = [l.get("id") for l in lines]
    if None in ids or len(set(ids)) != len(ids):
        die("every line needs a unique id")
    for l in lines:
        if not l.get("text", "").strip():
            die(f"{l['id']}: empty text")
        if l.get("job", "setup") not in PAUSE:
            die(f"{l['id']}: job must be one of {', '.join(PAUSE)}")
        if l.get("engine", cfg.get("engine", "kokoro")) not in ENGINES:
            die(f"{l['id']}: engine must be kokoro or edge (paid engines are not supported)")
        if not l.get("take") and not l.get("voice", cfg.get("voice")):
            die(f"{l['id']}: no voice set")
    short = cfg.get("format", "long") == "short"
    takes = os.path.join(a.out, "takes"); os.makedirs(takes, exist_ok=True)
    aligner = None if a.no_align else Aligner(a.whisper, cfg.get("lang", "en"))

    pos = cfg.get("lead", 0.3 if short else 0.5)
    pieces, out = [], []
    for n, l in enumerate(lines):
        take = l.get("take") and os.path.join(base, l["take"])
        sig = [cfg.get(k) for k in ("lang", "engine", "voice", "speed")] + [
            l.get(k) for k in ("text", "spoken", "lang", "engine", "voice", "speed", "pitch", "gain", "take")] + [
            os.path.getmtime(take) if take and os.path.exists(take) else 0]
        cache = os.path.join(takes, f"{l['id']}-{hashlib.sha1(json.dumps(sig).encode()).hexdigest()[:10]}.wav")
        if not os.path.exists(cache) or (a.only and l["id"] in a.only):
            write(cache, perform(l, cfg, base))
            for old in glob.glob(f"{cache[:-4]}.*.json"):
                os.remove(old)
        x = read(cache)
        spoken = re.sub(r"\s*\[\d+(?:\.\d+)?\]\s*", " ", l.get("spoken", l["text"])).strip()
        t, heard, match = aligner.cached(cache, x, spoken, l["text"]) if aligner else (None, None, None)
        words = fill(spoken.split(), t, len(x) / SR)
        for want in {norm_word(w) for w in l.get("emphasis", [])}:
            hit = [w for w in words if norm_word(w["w"]) == want]
            if not hit:
                die(f"{l['id']}: emphasis word {want!r} is not in the spoken line")
            for w in hit:  # smooth 2 dB lift
                g = np.ones(len(x)); g[int(w["start"] * SR): int(w["end"] * SR)] = 10 ** (2 / 20)
                k = int(0.03 * SR); x = (x * np.convolve(g, np.ones(k) / k, "same") if len(x) > k else x).astype(np.float32)
        last = n == len(lines) - 1
        pause = cfg.get("tail", 1.0) if last else l.get("pause", default_pause(l, short))
        dur = len(x) / SR
        out.append({"id": l["id"], "job": l.get("job", "setup"), "text": l["text"], "start": round(pos, 4), "end": round(pos + dur, 4),
                    "pause_after": pause, "direction": l.get("direction", ""), "heard": heard, "match": match and round(match, 3),
                    "words": [{**w, "start": round(w["start"] + pos, 3), "end": round(w["end"] + pos, 3)} for w in words]})
        pieces.append((pos, x)); pos += dur + pause
        print(f"{l['id']:>6} {out[-1]['start']:7.2f}s  {dur:5.2f}s  pause {pause:.2f}  {'match %.0f%%' % (match * 100) if match is not None else ''}  {l['text'][:60]}")
    y = np.zeros(int(pos * SR) + 1, np.float32)
    for p, x in pieces:
        i = int(round(p * SR)); y[i: i + len(x)] += x[: len(y) - i]
    write(os.path.join(a.out, "narration.wav"), y)
    save_json(os.path.join(a.out, "timing.json"), {"duration": round(len(y) / SR, 4), "format": cfg.get("format", "long"),
              "lang": cfg.get("lang", "en"), "target_seconds": cfg.get("target_seconds"), "aligned": not a.no_align, "lines": out})
    with open(os.path.join(a.out, "captions.srt"), "w", encoding="utf-8") as fh:
        fh.write(captions(out, a.caption_chars))
    print(f"narration {len(y) / SR:.2f}s -> {a.out}/narration.wav, timing.json, captions.srt")


if __name__ == "__main__":
    main()
