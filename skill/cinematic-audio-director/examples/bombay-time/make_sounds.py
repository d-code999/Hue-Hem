"""Synthesises the demo's music bed, clock ticks and hits. Nothing downloaded, nothing to license.  make_sounds.py OUT_DIR"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../scripts"))
from audio_lib import SR, write

out = sys.argv[1]; os.makedirs(out, exist_ok=True); rng = np.random.default_rng(7)
def tone(f, t, h=5): return sum(np.sin(2 * np.pi * f * k * t + k) / k ** 1.7 for k in range(1, h + 1))
def env(n, a, r): e = np.ones(n); a, r = int(a * SR), int(r * SR); e[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2; e[-r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 2; return e
# Bed: slow D minor pads that open to F major, with a soft plucked pulse
D = 52; n = D * SR; bed = np.zeros(n)
chords = [[146.8, 220, 293.7, 349.2], [116.5, 174.6, 293.7, 349.2], [130.8, 196, 261.6, 329.6], [146.8, 220, 293.7, 440]] * 2 + [[174.6, 220, 261.6, 349.2]]
for i, ch in enumerate(chords):
    a = i * 6 * SR; m = min(int(8 * SR), n - a)
    if m <= 0: break
    t = np.arange(m) / SR; bed[a:a + m] += sum(tone(f * d, t) for f in ch for d in (0.998, 1.002)) * env(m, 2, min(2, m / SR / 2)) * 0.05
    for b in range(12):
        s = a + int(b * 0.5 * SR); k = min(SR, n - s)
        if k > 0: u = np.arange(k) / SR; bed[s:s + k] += tone(ch[[0, 2, 1, 3][b % 4]] * 2, u, 3) * np.exp(-u * 6) * 0.09
write(f"{out}/bed.wav", bed / np.abs(bed).max() * 0.6)
# Tick: wooden escapement, two alternating strikes
def strike(f, d=0.06): u = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * u) + 0.5 * np.sin(2 * np.pi * f * 2.7 * u) + 0.4 * rng.normal(0, 1, len(u)) * np.exp(-u * 300)) * np.exp(-u * 90)
tk = np.zeros(2 * SR)
for at, f in ((0, 2100), (1, 1700)): s = strike(f); tk[at * SR:at * SR + len(s)] += s
write(f"{out}/ticks.wav", tk * 0.4); write(f"{out}/tick.wav", strike(1900) * 0.5)
# Low thud with an audible knock, so phone speakers carry it too
u = np.arange(int(1.4 * SR)) / SR
write(f"{out}/thud.wav", (np.sin(2 * np.pi * (45 * u + 6 * (1 - np.exp(-u * 12)))) * np.exp(-u * 4) + 0.5 * np.sin(2 * np.pi * 190 * u) * np.exp(-u * 22) + 0.25 * rng.normal(0, 1, len(u)) * np.exp(-u * 70)) * 0.5)
# Bell for the last word
write(f"{out}/bell.wav", sum(a * np.sin(2 * np.pi * f * np.arange(3 * SR) / SR) * np.exp(-np.arange(3 * SR) / SR * r) for f, a, r in ((349.2, 1, 1.4), (698.5, .5, 2), (880, .35, 2.6), (1397, .2, 4))) * 0.25)
