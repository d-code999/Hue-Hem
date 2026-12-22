"""Shared helpers. All audio is mono/stereo float32 at 48 kHz; every read goes through ffmpeg (any format in)."""
import json, os, re, subprocess, sys
import numpy as np

SR = 48000


def die(msg):
    sys.exit(f"error: {msg}")


def load_json(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError) as e:
        die(f"{path}: {e}")


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)


def read(path, sr=SR):
    if not os.path.isfile(path):
        die(f"audio file not found: {path}")
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True)
    if r.returncode or not r.stdout:
        die(f"ffmpeg could not read {path}: {r.stderr.decode()[-300:]}")
    return np.frombuffer(r.stdout, np.float32).copy()


def run_filter(x, af, sr=SR):
    """Pipe mono float audio through an ffmpeg -af chain."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", af,
                        "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True)
    if r.returncode:
        die(f"ffmpeg filter failed ({af}): {r.stderr.decode()[-300:]}")
    return np.frombuffer(r.stdout, np.float32).copy()


def write(path, x):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-c:a", "pcm_s24le", path], input=x.astype(np.float32).tobytes(), capture_output=True)
    if r.returncode:
        die(f"could not write {path}: {r.stderr.decode()[-300:]}")


def loudness(path):
    """Integrated LUFS, true peak dBTP and loudness range of any audio or video file."""
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    tail = err[err.rfind("Summary:"):]
    get = lambda pat: float(m.group(1)) if (m := re.search(pat, tail)) else float("-inf")
    return {"lufs": get(r"I:\s+(-?[\d.]+|-inf) LUFS"), "true_peak": get(r"Peak:\s+(-?[\d.]+|-inf) dBFS"), "lra": get(r"LRA:\s+(-?[\d.]+) LU")}


def db(x):
    return 20 * np.log10(max(float(x), 1e-9))


def rms(x):
    return float(np.sqrt(np.mean(np.square(x)))) if len(x) else 0.0


def active_rms(x, win=0.02):
    """RMS over the frames where something is happening, so pauses don't drag the level down."""
    n = max(1, int(win * SR))
    f = x[: len(x) // n * n].reshape(-1, n)
    if not len(f):
        return rms(x)
    e = np.sqrt((f ** 2).mean(1))
    e = e[e > e.max() * 0.05]
    return float(np.sqrt((e ** 2).mean())) if len(e) else 0.0


def trim(x, thresh_db=-42, pad=0.02):
    """Cut leading and trailing silence, so the pauses we add are the pauses you hear."""
    n = int(0.005 * SR)
    f = x[: len(x) // n * n].reshape(-1, n)
    if not len(f):
        return x
    e = np.sqrt((f ** 2).mean(1))
    on = np.flatnonzero(e > e.max() * 10 ** (thresh_db / 20))
    if not len(on):
        return x
    a, b = max(0, on[0] * n - int(pad * SR)), min(len(x), (on[-1] + 1) * n + int(pad * SR))
    y = x[a:b].copy()
    k = min(len(y) // 2, int(0.008 * SR))
    if k:
        y[:k] *= np.linspace(0, 1, k)
        y[-k:] *= np.linspace(1, 0, k)
    return y


def norm_word(w):
    # Keep combining marks: Devanagari matras are category M, which \w drops.
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFC", w).lower() if unicodedata.category(c)[0] in "LNM")
