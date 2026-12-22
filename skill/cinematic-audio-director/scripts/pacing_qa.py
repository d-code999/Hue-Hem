#!/usr/bin/env python3
"""The audio gate. Measures pacing, pauses, delivery, balance, loudness and sync. Exit 1 on any FAIL.

  pacing_qa.py --audio build/audio [--mix build/audio/mix.wav] [--video final.mp4] [--lufs -14] [--json report.json]

FAIL = broken, fix it. WARN = a judgement call: change it or say why it is right. It cannot hear acting; a person still listens.
"""
import argparse, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audio_lib import SR, active_rms, db, load_json, loudness, read, save_json


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--audio", default="build/audio"); ap.add_argument("--mix"); ap.add_argument("--video")
    ap.add_argument("--lufs", type=float, default=-14); ap.add_argument("--json")
    a = ap.parse_args()
    T = load_json(os.path.join(a.audio, "timing.json")); L = T["lines"]; short = T["format"] == "short"
    res = []
    add = lambda level, name, val, note="": res.append((level, name, val, note))
    judge = lambda ok, name, val, note, bad="WARN": add("PASS" if ok else bad, name, val, "" if ok else note)

    # Pace
    hindi = T["lang"].startswith("hi")
    rate = [len(l["words"]) / max(l["end"] - l["start"], 0.1) * 60 for l in L if len(l["words"]) >= 4]
    if rate:
        lo, hi = (130, 205) if short else (105, 180)
        mean = float(np.mean(rate))
        judge(lo <= mean <= hi, "speaking pace", f"{mean:.0f} wpm", f"outside {lo}-{hi}: {'cut words, do not rush' if mean > hi else 'tighten the read'}")
        fast = [l["id"] for l in L if len(l["words"]) >= 4 and len(l["words"]) / (l["end"] - l["start"]) * 60 > (225 if short else 205)]
        judge(not fast, "rushed lines", ", ".join(fast) or "none", "slow these down or cut words")
    if len(rate) >= 4:
        spread = float(np.std(rate) / np.mean(rate))
        judge(spread >= 0.08, "pace variation", f"{spread:.0%}", "every line moves at the same speed: slow the reveal, lift the build")
    # Pauses
    P = [l["pause_after"] for l in L[:-1]]
    if P:
        cap = 1.2 if short else 2.5
        long_ = [f"{l['id']} {l['pause_after']:.1f}s" for l in L[:-1] if l["pause_after"] > cap]
        judge(not long_, "excessive pauses", ", ".join(long_) or "none", f"over {cap}s reads as a mistake unless picture or sound fills it")
        share = sum(P) / T["duration"]
        judge(share <= (0.22 if short else 0.32), "silence share", f"{share:.0%}", "too much air: retention will drop")
        if len(P) >= 4:
            v = float(np.std(P) / max(np.mean(P), 0.01))
            judge(v >= 0.25, "pause variation", f"{v:.0%}", "identical gaps sound machine-made: shorten the builds, lengthen before the reveal")
        rev = [(L[i - 1], L[i]) for i in range(1, len(L)) if L[i]["job"] == "reveal"]
        # Compare with ordinary gaps only: the pauses around reveals are meant to be long.
        plain = [L[i]["pause_after"] for i in range(len(L) - 1) if L[i]["job"] not in ("reveal", "land") and L[i + 1]["job"] != "reveal"]
        med = float(np.median(plain or P))
        flat = [r["id"] for p, r in rev if p["pause_after"] < med * 1.2]
        judge(not flat, "silence before reveals", ", ".join(flat) or ("none marked" if not rev else "ok"), "the line before a reveal needs a longer pause than usual")
    if not any(l["job"] in ("reveal", "turn") for l in L):
        add("WARN", "story shape", "no turn or reveal marked", "if nothing turns, the narration is a list")
    # Unplanned gaps inside lines
    v = read(os.path.join(a.audio, "narration.wav")); n = int(0.02 * SR); peak = np.abs(v).max()
    if peak < 1e-4:
        add("FAIL", "narration", "silent file", "re-run narrate.py")
    inner = []
    for l in L:
        f = v[int(l["start"] * SR): int(l["end"] * SR)]; f = f[: len(f) // n * n].reshape(-1, n)
        q = np.sqrt((f ** 2).mean(1)) < peak * 0.01; run = best = 0
        for z in q:
            run = run + 1 if z else 0; best = max(best, run)
        if best * 0.02 > 1.0:
            inner.append(f"{l['id']} {best * 0.02:.1f}s")
    judge(not inner, "dead air inside lines", ", ".join(inner) or "none", "trim the take, or split the line so the pause is deliberate")
    # Words
    if T["aligned"]:
        bad = [f"{l['id']} ({l['match']:.0%}): heard \"{l['heard']}\"" for l in L if l["match"] < (0.6 if hindi else 0.85)]
        judge(not bad, "pronunciation check", f"{len(L) - len(bad)}/{len(L)} lines heard as written", "; ".join(bad) + "  -> listen; respell in 'spoken' if wrong")
        W = [w for l in L for w in l["words"]]; est = sum(w.get("est", False) for w in W) / len(W)
        judge(est <= 0.2, "word timing", f"{1 - est:.0%} of words timed from audio", "pin visuals to line starts, not to estimated words")
    else:
        add("WARN", "word timing", "estimated", "run narrate.py without --no-align before captions or word-synced visuals")
    if T.get("target_seconds"):
        off = T["duration"] / T["target_seconds"] - 1
        judge(abs(off) <= 0.1, "duration", f"{T['duration']:.1f}s vs {T['target_seconds']}s", "cut or add words; never stretch the voice")
    # Balance, from stems
    sv, sm = (os.path.join(a.audio, f"stem-{k}.wav") for k in ("voice", "music"))
    if a.mix and os.path.exists(sm):
        V, M = read(sv), read(sm); gaps, silent = [], 0
        for l in L:
            i, j = int(l["start"] * SR), int(l["end"] * SR); m = active_rms(M[i:j])
            if db(m) < -65: silent += 1
            else: gaps.append((db(active_rms(V[i:j])) - db(m), l["id"]))
        if gaps:
            low = [f"{k} {g:.0f} dB" for g, k in gaps if g < 10]
            judge(not low, "voice over music", f"{np.median([g for g, _ in gaps]):.0f} dB clear", "music fights the voice at " + ", ".join(low), "FAIL")
            add("PASS" if silent or len(L) < 6 else "WARN", "voice-alone moments", f"{silent} line(s) without music", "" if silent or len(L) < 6 else "drop the music for the line that matters most")
    # Delivery files
    for path in filter(None, (a.mix, a.video)):
        q = loudness(path); name = os.path.basename(path)
        judge(abs(q["lufs"] - a.lufs) <= 1, f"loudness {name}", f"{q['lufs']:.1f} LUFS", f"target {a.lufs}", "FAIL")
        judge(q["true_peak"] <= -1.0 + 0.05, f"true peak {name}", f"{q['true_peak']:.1f} dBTP", "over -1 dBTP: will distort after upload", "FAIL")
        x = read(path); clipped = int((np.abs(x) >= 0.999).sum())
        judge(not clipped, f"clipping {name}", f"{clipped} samples", "distorted", "FAIL")
    if a.video:
        probe = lambda s, k: float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=" + k, "-of", "default=nw=1:nk=1", a.video], capture_output=True, text=True).stdout.split("\n")[0] or 0)
        dv, da = probe("v:0", "duration"), probe("a:0", "duration")
        # A player also honours a late start written in the file itself, which decoding alone would hide
        head = round((probe("a:0", "start_time") - probe("v:0", "start_time")) * 1000)
        judge(abs(dv - da) <= 0.15, "audio vs picture length", f"{da:.2f}s / {dv:.2f}s", "lengths differ", "FAIL")
        # Slide the narration envelope over the film's audio to find any offset
        env = lambda x: np.sqrt((x[: len(x) // 480 * 480].reshape(-1, 480) ** 2).mean(1))
        A, B = env(read(a.video)), env(read(sv) if os.path.exists(sv) else v); k = min(len(A), len(B)); A, B = A[:k] - A[:k].mean(), B[:k] - B[:k].mean()
        lag = max(range(-100, 101), key=lambda s: float(np.dot(A[max(0, s): k + min(0, s)], B[max(0, -s): k - max(0, s)])))
        off = lag * 10 + head
        judge(abs(off) <= 45, "voice sync in film", f"{off:+d} ms", "narration is shifted against its timing data", "FAIL")

    w = max(len(r[1]) for r in res)
    for lv, name, val, note in res:
        print(f"{lv:4}  {name:<{w}}  {val}{'   <- ' + note if note else ''}")
    fails, warns = (sum(r[0] == k for r in res) for k in ("FAIL", "WARN"))
    print(f"\n{'FAILED' if fails else 'PASSED'}: {fails} fail, {warns} warn. Now have a person listen once on a phone.")
    if a.json:
        save_json(a.json, [dict(zip(("level", "check", "value", "note"), r)) for r in res])
    sys.exit(bool(fails))


if __name__ == "__main__":
    main()
