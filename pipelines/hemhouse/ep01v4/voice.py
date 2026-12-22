"""Chatterbox acted voices, cloned timbres, Whisper QA with retries -> build/vo.wav + build/lines.json"""
import os, sys, json, subprocess, difflib, re, asyncio, ssl
import numpy as np, soundfile as sf
sys.path.insert(0, '.'); from script import L, REF, POST, BOOT
os.makedirs('build/vo', exist_ok=True); os.makedirs('build/ref', exist_ok=True)
async def refs():
    import edge_tts, edge_tts.communicate as c
    c.SSL_CTX = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
    for k, (v, r, p, txt) in REF.items():
        if not os.path.exists(f'build/ref/{k}.wav'):
            await edge_tts.Communicate(txt, v, rate=r, pitch=p).save(f'build/ref/{k}.mp3')
            subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'build/ref/{k}.mp3', '-ar', '24000', '-ac', '1', f'build/ref/{k}.wav'], check=True)
asyncio.run(refs())
import torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
m = ChatterboxTTS.from_pretrained(device='cpu'); wm = WhisperModel('small', device='cpu', compute_type='int8')
NUM = {'14': 'fourteen', '20': 'twenty', '40': 'forty', '70': 'seventy', '200': 'two hundred', '300': 'three hundred', '400': 'four hundred', '4000': 'four thousand', '4,000': 'four thousand', '%': ' percent'}
def norm(s):
    s = s.lower().replace("'", '').replace('%', ' percent')
    s = re.sub(r'\d[\d,]*', lambda m: NUM.get(m.group(0).replace(',', ''), m.group(0)), s)
    return re.sub(r'[^a-z0-9 ]', ' ', s).split()
only = sys.argv[1:]
for k, txt in BOOT.items():   # expressive bootstrap take in each timbre -> new reference
    if not os.path.exists(f'build/ref/{k}_boot.wav'):
        torch.manual_seed(5); w = m.generate(txt, audio_prompt_path=f'build/ref/{k}.wav', exaggeration=.9, cfg_weight=.3, temperature=.85).squeeze(0).numpy()
        sf.write(f'build/ref/{k}_boot.wav', w, m.sr); print('boot', k, flush=True)
for lid, sp, txt, ex, cfg, gap in L:
    out = f'build/vo/{lid}.wav'
    if os.path.exists(out) and lid not in only: continue
    best = (-1, None)
    for attempt in range(3):
        torch.manual_seed(11+attempt*101)
        kw = dict(exaggeration=ex, cfg_weight=cfg, temperature=.8)
        if sp in REF: kw['audio_prompt_path'] = f'build/ref/{sp}_boot.wav'
        w = m.generate(txt, **kw).squeeze(0).numpy()
        seg, _ = wm.transcribe(w.astype(np.float32), language='en')
        heard = ' '.join(s.text for s in seg); score = difflib.SequenceMatcher(None, norm(txt), norm(heard)).ratio()
        if score > best[0]: best = (score, w, heard)
        if score >= .9: break
    sf.write('build/vo/raw.wav', best[1], m.sr)
    pi, te, eq = POST[sp]
    af = ([f'rubberband=pitch={pi}:tempo={te}:formant=preserved'] if (pi, te) != (1.0, 1.0) else []) + ([eq] if eq else []) + ['highpass=f=80']
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'build/vo/raw.wav', '-af', ','.join(af), '-ar', '24000', out], check=True)
    print(lid, round(best[0], 2), '|', best[2], flush=True)
