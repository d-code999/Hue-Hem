"""Trim + tighten each acted line, lay the conversation out, run Rhubarb for lip-sync."""
import sys, json, subprocess, os, numpy as np, soundfile as sf
sys.path.insert(0, '.'); from script import L
SR = 24000; RH = '/root/.bkp/rhubarb/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb'
HOLD = {'n2': 1.0, 'p1': .9, 't1': .9, 'm1': 1.1, 'n4': .9, 'n5': .5}
TEMPO = 1.08   # Chatterbox reads a little slow; this keeps the talk snappy   # extra beats for intros / soap zooms / doorbell
LEAD = .55   # black + light-switch before the first word
def squeeze(a, thr=.012, keep=.28):
    env = np.convolve((np.abs(a) > thr).astype(float), np.ones(int(.03*SR)), 'same') > 0; out = []; i = 0; n = len(a)
    while i < n:
        j = i
        if not env[i]:
            while j < n and not env[j]: j += 1
            out.append(a[i:i+min(j-i, int(keep*SR))])
        else:
            while j < n and env[j]: j += 1
            out.append(a[i:j])
        i = j
    return np.concatenate(out)
t = LEAD; segs = []; meta = []
os.makedirs('build/rh', exist_ok=True)
for lid, sp, txt, ex, cfg, gap in L:
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'build/vo/{lid}.wav', '-af', f'atempo={TEMPO}', '-ar', str(SR), f'build/rh/{lid}_t.wav'], check=True)
    a, sr = sf.read(f'build/rh/{lid}_t.wav', dtype='float32'); assert sr == SR
    nz = np.where(np.abs(a) > .015)[0]; a = a[max(0, nz[0]-300):nz[-1]+900]; a = squeeze(a)
    fade = np.ones(len(a)); k = int(.015*SR); fade[:k] = np.linspace(0, 1, k); fade[-k:] = np.linspace(1, 0, k); a = a*fade
    t += gap if meta else 0
    sf.write(f'build/rh/{lid}.wav', a, SR); open(f'build/rh/{lid}.txt', 'w').write(txt)
    if not os.path.exists(f'build/rh/{lid}.json'):
        subprocess.run([RH, '-q', '-f', 'json', '--extendedShapes', 'GHX', '-d', f'build/rh/{lid}.txt', '-o', f'build/rh/{lid}.json', f'build/rh/{lid}.wav'], check=True)
    cues = json.load(open(f'build/rh/{lid}.json'))['mouthCues']
    meta.append(dict(id=lid, sp=sp, text=txt, start=round(t, 3), end=round(t+len(a)/SR, 3), cues=cues))
    segs.append((t, a)); t += len(a)/SR + HOLD.get(lid, 0)
total = t+2.2
out = np.zeros(int(total*SR))
for t0, a in segs: j = int(t0*SR); out[j:j+len(a)] += a
sf.write('build/vo.wav', out, SR); json.dump(meta, open('build/lines.json', 'w'), indent=1)
print('voice timeline', round(total, 1), 's')
