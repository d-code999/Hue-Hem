#!/usr/bin/env python3
"""Mix narration, music and effects from a cue sheet: music ducks before each phrase, drops out where the story wants silence.

  mix.py mix.json --audio build/audio --out build/audio/mix.wav [--video film.mp4 --mux final.mp4]

mix.json (all parts optional; paths are relative to this file)
{ "music": { "file": "bed.wav", "under_voice_db": 15, "duck_db": 9, "fade_in": 1.5, "fade_out": 2.5, "loop": true,
             "cues": [ {"at": "l04.end-0.2", "do": "out", "fade": 0.15}, {"at": "l05.end+0.4", "do": "in", "fade": 1.5},
                       {"at": "l07.start", "do": "level", "db": 3, "fade": 2} ] },
  "ambience": { "file": "room.wav", "under_voice_db": 28 },
  "sfx": [ {"file": "thud.wav", "at": "l05:€53", "under_voice_db": 6, "align": "peak"} ],
  "target_lufs": -14, "true_peak": -1.5 }

Times: seconds, or l04.start / l04.end / l04:word (first match; l04:word#2 for the second), each with +/- seconds.
Writes the mix plus stem-voice.wav, stem-music.wav and stem-sfx.wav next to it, for pacing_qa.py.
"""
import argparse, os, re, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audio_lib import SR, active_rms, db, die, load_json, loudness, norm_word, read, run_filter, write

DOWN, HOLD, UP = 0.15, 0.20, 0.50  # start the duck before the word, don't snap back on a breath


def when(expr, timing):
    if isinstance(expr, (int, float)):
        return float(expr)
    m = re.fullmatch(r"(?P<id>[\w-]+?)(?:\.(?P<edge>start|end)|:(?P<word>.+?)(?:#(?P<n>\d+))?)(?P<off>[+-]\d+(?:\.\d+)?)?", expr.strip())
    line = m and next((l for l in timing["lines"] if l["id"] == m["id"]), None)
    if not line:
        die(f"cannot place cue {expr!r}: use seconds, line.start, line.end or line:word")
    if m["edge"]:
        t = line[m["edge"]]
    else:
        hits = [w for w in line["words"] if norm_word(w["w"]) == norm_word(m["word"])]
        n = int(m["n"] or 1)
        if len(hits) < n:
            die(f"cue {expr!r}: line {m['id']} has no such spoken word; it says: {' '.join(w['w'] for w in line['words'])}")
        t = hits[n - 1]["start"]
    return max(0.0, t + float(m["off"] or 0))


def duck(timing, n, depth):
    regions = []
    for l in timing["lines"]:
        if regions and l["start"] - regions[-1][1] < DOWN + HOLD + UP:
            regions[-1][1] = l["end"]
        else:
            regions.append([l["start"], l["end"]])
    t, g = [0.0], [0.0]
    for s, e in regions:
        t += [max(t[-1], s - DOWN), max(t[-1], s), e + HOLD, e + HOLD + UP]; g += [0.0, -depth, -depth, 0.0]
    return 10 ** (np.interp(np.arange(n) / SR, t, g) / 20)


def automation(cues, timing, n):
    """Story moves on the music: out, in, or a level change in dB. Between cues the last value holds."""
    env, cur = np.ones(n), 1.0
    for at, c in sorted(((when(c["at"], timing), c) for c in cues), key=lambda p: p[0]):
        if c["do"] not in ("out", "in", "level"):
            die(f"music cue 'do' must be out, in or level, got {c['do']!r}")
        to = {"out": 0.0, "in": 1.0}.get(c["do"], 10 ** (c.get("db", 0) / 20))
        i, k = min(n, int(at * SR)), max(1, int(c.get("fade", 0.3) * SR))
        ramp = np.linspace(cur, to, k)[: n - i]
        env[i: i + len(ramp)] = ramp; env[i + len(ramp):] = to
        cur = to
    return env


def fit(x, n, loop):
    if len(x) >= n:
        return x[:n]
    if not loop:
        return np.pad(x, (0, n - len(x)))
    k = min(SR, len(x) // 4)  # equal-power crossfade at the loop point
    up = np.sin(np.linspace(0, np.pi / 2, k)); y = x.copy()
    while len(y) < n:
        y = np.concatenate([y[:-k], y[-k:] * up[::-1] + x[:k] * up, x[k:]])
    return y[:n]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mix"); ap.add_argument("--audio", default="build/audio"); ap.add_argument("--out", default="build/audio/mix.wav")
    ap.add_argument("--video"); ap.add_argument("--mux")
    a = ap.parse_args()
    if bool(a.video) != bool(a.mux):
        die("--video and --mux go together")
    cfg = load_json(a.mix); base = os.path.dirname(os.path.abspath(a.mix))
    timing = load_json(os.path.join(a.audio, "timing.json"))
    voice = read(os.path.join(a.audio, "narration.wav")); n = len(voice)
    voice = run_filter(voice, "highpass=f=75,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:makeup=1.5")
    voice = np.pad(voice, (0, max(0, n - len(voice))))[:n]
    ref = active_rms(voice)
    path = lambda f: os.path.join(base, f)
    music, sfx = np.zeros(n), np.zeros(n)
    if m := cfg.get("music"):
        depth = m.get("duck_db", 9)
        x = fit(read(path(m["file"])), n, m.get("loop", True))
        x = x / max(active_rms(x), 1e-6) * ref * 10 ** ((depth - m.get("under_voice_db", 15)) / 20)
        x = x * duck(timing, n, depth) * automation(m.get("cues", []), timing, n)
        fi, fo = min(n, int(m.get("fade_in", 1.0) * SR)), min(n, int(m.get("fade_out", 2.0) * SR))
        if fi: x[:fi] *= np.linspace(0, 1, fi)
        if fo: x[-fo:] *= np.linspace(1, 0, fo)
        music += x
    if m := cfg.get("ambience"):
        x = fit(read(path(m["file"])), n, True)
        sfx += x / max(active_rms(x), 1e-6) * ref * 10 ** (-m.get("under_voice_db", 28) / 20)
    for c in cfg.get("sfx", []):
        x = read(path(c["file"]))
        x = x / max(active_rms(x), 1e-6) * ref * 10 ** (-c.get("under_voice_db", 8) / 20)
        lead = int(np.abs(x).argmax()) if c.get("align", "peak") == "peak" else 0
        i = int(when(c["at"], timing) * SR) - lead
        if i >= n:
            die(f"sfx {c['file']} lands after the end of the narration")
        x = x[-i:] if i < 0 else x; i = max(0, i)
        x = x[: n - i]; sfx[i: i + len(x)] += x
    d = os.path.dirname(os.path.abspath(a.out)); os.makedirs(d, exist_ok=True)
    mix = voice + music + sfx
    want, tp = cfg.get("target_lufs", -14), cfg.get("true_peak", -1.5)
    gain = 0.0
    for _ in range(4):  # gain into a 4x-oversampled limiter, then re-measure: the limiter costs a little loudness
        y = run_filter(mix * 10 ** (gain / 20), f"aresample=192000,alimiter=limit={10 ** ((tp - 0.3) / 20):.5f}:attack=2:release=60:level=0:latency=1,aresample={SR}")
        write(a.out, y); got = loudness(a.out)
        if abs(got["lufs"] - want) < 0.2:
            break
        gain += want - got["lufs"]
    for name, s in (("voice", voice), ("music", music), ("sfx", sfx)):
        write(os.path.join(d, f"stem-{name}.wav"), s * 10 ** (gain / 20) * 0.5)  # -6 dB headroom, same balance
    print(f"mix {got['lufs']:.1f} LUFS, true peak {got['true_peak']:.1f} dBTP, {len(y) / SR:.2f}s -> {a.out}")
    if a.mux:
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-i", a.out, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                            "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", a.mux], capture_output=True, text=True)
        if r.returncode:
            die(r.stderr[-400:])
        print(f"muxed -> {a.mux}")


if __name__ == "__main__":
    main()
