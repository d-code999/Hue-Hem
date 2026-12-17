"""The Hem House Ep 1: compose frames + mix audio -> out/ep01_the_intern.mp4 (1080x1920, 30 fps)."""
import sys, json, math, subprocess, os, numpy as np, soundfile as sf
from PIL import Image, ImageFilter
sys.path.insert(0, '../lib'); import sfx
FPS, W, H = 30, 1080, 1920
B = 'build'; EL = B+'/el'; PO = B+'/poses'
LN = json.load(open(B+'/lines.json')); T = {l['id']: l for l in LN}
END = LN[-1]['end']+.45; TOTAL = END+3.2   # end card 3.2 s
def ease(u): u = min(1, max(0, u)); return u*u*(3-2*u)
def back(u):  # overshoot pop
    u = min(1, max(0, u)); c = 1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
# ---------- voice analysis (lip sync) ----------
vo, sr = sf.read(B+'/vo.wav', dtype='float32'); hop = sr//FPS; N = int(TOTAL*FPS)+1
op = np.zeros(N); rnd = np.zeros(N); who = ['']*N
for i in range(N):
    x = vo[i*hop:i*hop+hop+hop//2]
    if len(x) < 64: continue
    op[i] = np.sqrt((x**2).mean()); sp = np.abs(np.fft.rfft(x*np.hanning(len(x)))); f = np.fft.rfftfreq(len(x), 1/sr)
    b = (f > 150) & (f < 4000); rnd[i] = (sp[b]*f[b]).sum()/(sp[b].sum()+1e-9)
for l in LN:
    for i in range(int(l['start']*FPS), min(N, int(l['end']*FPS)+1)): who[i] = l['sp']
talk = np.array([w != '' for w in who]); op /= np.percentile(op[talk], 92); op = np.convolve(op*talk, [.3, .4, .3], 'same')
def mouth_state(ch, i):
    if i >= N or who[i] != ch: return 0
    o = op[i]
    if o < .14: return 0
    if rnd[i] < 1150 and o > .35: return 3
    return 1 if o < .5 else 2
# ---------- image cache ----------
_c = {}
def img(name, h=None, flip=False):
    k = (name, h, flip)
    if k not in _c:
        im = Image.open(name).convert('RGBA')
        if h: im = im.resize((int(im.width*h/im.height), h), Image.LANCZOS)
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        _c[k] = im
    return _c[k]
BG = img(EL+'/bg.png'); DESK = img(EL+'/desk.png'); MMBG = img(EL+'/mmbg.png')
# ---------- shots: (char, centre-x, top-y, height) ; desk True draws desk over seated characters ----------
SH = {
 'TWO':    dict(chars=[('TIA', 290, 620, 1280), ('HEM', 800, 580, 1300)], desk=True),
 'HEM_CU': dict(chars=[('HEM', 540, -200, 2900)], desk=False),
 'HEM_MED':dict(chars=[('HEM', 560, 200, 2000)], desk=True),
 'TIA_CU': dict(chars=[('TIA', 540, -120, 2700)], desk=False),
 'PIN_CU': dict(chars=[('PIN', 540, 640, 1000)], desk=True, pin_on_desk=True, back=[('HEM', 860, 260, 1500), ('TIA', 190, 330, 1450)]),
 'MM':     dict(chars=[('MM', 540, 150, 1750)], desk=False, bg='mm'),
}
# ---------- beat sheet: line -> shot, expressions, overlays, fx ----------
# overlays: (element, cx, cy, start_offset, dur or None=line end, anim)
P = {
 't1':  dict(shot='TWO', ex={'TIA': 'excited', 'HEM': 'bored'}, ov=[('tag_TIA', 250, 1200, .3, 2.6)], enter='TIA'),
 'h1':  dict(shot='HEM_CU', ex={'HEM': 'bored'}, ov=[('tag_HEM', 300, 1160, .05, 2.2)]),
 'h2':  dict(shot='HEM_CU', ex={'HEM': 'look'}, push=.04),
 'h3':  dict(shot='HEM_CU', ex={'HEM': 'brow'}, punch=.1, sfx=[('sting', 0)]),
 'p1':  dict(shot='PIN_CU', ex={'PIN': 'cheeky', 'HEM': 'bored', 'TIA': 'guilty'}, ov=[('breaking', 540, 330, 0, None), ('tag_PIN', 290, 560, .2, 2.4)], sfx=[('badum', 'end')]),
 'h4':  dict(shot='HEM_MED', ex={'HEM': 'smirk'}, ov=[('tag4000', 820, 820, .2, None)], sfx=[('pop', .2)]),
 't2':  dict(shot='TIA_CU', ex={'TIA': 'think'}),
 'h6':  dict(shot='HEM_CU', ex={'HEM': 'bored'}),
 't3':  dict(shot='TIA_CU', ex={'TIA': 'think'}, punch=.05),
 'h7':  dict(shot='HEM_CU', ex={'HEM': 'eyeroll'}),
 't4':  dict(shot='TIA_CU', ex={'TIA': 'plead'}, shake=8),
 'h8':  dict(shot='HEM_CU', ex={'HEM': 'smirk'}, punch=.12, sfx=[('whoosh', 0)]),
 'h9':  dict(shot='HEM_MED', ex={'HEM': 'almost'}, ov=[('math20', 540, 1070, 0, None)], sfx=[('pop', 0)]),
 't5':  dict(shot='TIA_CU', ex={'TIA': 'gasp'}, punch=.16, shake=22, sfx=[('hit', 0)]),
 'p2':  dict(shot='PIN_CU', ex={'PIN': 'excited', 'HEM': 'smirk', 'TIA': 'gasp'}, sfx=[('badum', 'end')]),
 't6':  dict(shot='TWO', ex={'TIA': 'excited', 'HEM': 'bored'}, ov=[('ph_top', 545, 860, 0, None), ('circle', 545, 720, .35, None)], sfx=[('pop', 0), ('pop', .35)]),
 'h10': dict(shot='HEM_CU', ex={'HEM': 'stare'}, punch=.08, sfx=[('sting', 0)]),
 't7':  dict(shot='TIA_CU', ex={'TIA': 'pout'}, shake=8),
 'h11': dict(shot='HEM_MED', ex={'HEM': 'bored'}, ov=[('math799', 540, 1070, .1, None)], sfx=[('pop', .1)]),
 'h12': dict(shot='HEM_CU', ex={'HEM': 'brow'}, punch=.08),
 't8':  dict(shot='TWO', ex={'TIA': 'excited', 'HEM': 'eyeroll'}, ov=[('ph_jeans', 545, 860, 0, None), ('circle', 545, 700, .3, None)], sfx=[('pop', 0)]),
 'h14': dict(shot='HEM_CU', ex={'HEM': 'smirk'}, ov=[('expires', 540, 1130, .5, None)], sfx=[('pop', .5)]),
 'p3':  dict(shot='PIN_CU', ex={'PIN': 'cheeky', 'HEM': 'eyeroll', 'TIA': 'excited'}, sfx=[('badum', 'end')]),
 't9':  dict(shot='TIA_CU', ex={'TIA': 'guilty'}, ov=[('hoodie', 790, 1150, .9, None)], push=.05, music_off=True),
 'h16': dict(shot='HEM_CU', ex={'HEM': 'look'}, ov=[('math3', 540, 1020, .1, None)], push=.05, music_off=True, sfx=[('pop', .1)]),
 'h17': dict(shot='HEM_CU', ex={'HEM': 'almost'}),
 'p4':  dict(shot='PIN_CU', ex={'PIN': 'excited', 'HEM': 'almost', 'TIA': 'proud'}),
 't10': dict(shot='TIA_CU', ex={'TIA': 'panic'}, shake=16, sfx=[('whoosh', 0)]),
 'p5':  dict(shot='PIN_CU', ex={'PIN': 'innocent', 'HEM': 'look', 'TIA': 'panic'}, ov=[('card', 730, 1215, 0, None)]),
 'p6':  dict(shot='PIN_CU', ex={'PIN': 'innocent', 'HEM': 'look', 'TIA': 'panic'}, ov=[('card', 730, 1215, 0, None)], sfx=[('badum', 'end')]),
 'm1':  dict(shot='MM', ex={'MM': 'smug'}, ov=[('neon', 540, 260, 0, None), ('tag_MM', 290, 1230, .4, 2.4)], shake=10, sfx=[('glitch', 0), ('kaching', .05)], music_off=True),
 'h18': dict(shot='HEM_CU', ex={'HEM': 'alarm'}, punch=.1, music_off=True, sfx=[('hit', 0)]),
 'h19': dict(shot='HEM_CU', ex={'HEM': 'alarm'}, punch=.2, music_off=True, sfx=[('sting', 0)]),
}
# each beat lasts from its line start to the next line's start
BEATS = []
for k, l in enumerate(LN):
    s = l['start'] if k else 0; e = LN[k+1]['start'] if k+1 < len(LN) else END
    BEATS.append((s, e, l['id']))
rngb = np.random.default_rng(3); BLINK = np.cumsum(rngb.uniform(2.2, 4.5, 80))
def blinking(t): return any(0 <= t-b < .13 for b in BLINK)
def place(fr, ch, cx, top, h, ex, i, t, lt, talking_ch, extra_dy=0):
    m = mouth_state(ch, i); bl = (m == 0 and blinking(t+hash(ch) % 7*.37))
    name = f'{PO}/{ch}_{ex}_{m}{"_b" if bl else ""}.png'
    if not os.path.exists(name): name = f'{PO}/{ch}_{ex}_{m}.png'
    im = img(name, h)
    breath = math.sin(t*2.1+len(ch))*4; bob = -abs(math.sin(t*7))*6*op[min(i, N-1)] if talking_ch == ch else 0
    fr.alpha_composite(im, (int(cx-im.width/2), int(top+breath+bob+extra_dy)))
def frame(i):
    t = i/FPS
    if t >= END: return img(EL+'/endcard.png').crop((0, 0, W, H)).copy()
    s, e, lid = next(b for b in BEATS if b[0] <= t < b[1]) if t >= 0 else BEATS[0]
    p = P[lid]; lt = t-s; spk = T[lid]['sp']; sh = SH[p['shot']]
    fr = (MMBG if sh.get('bg') == 'mm' else BG).copy()
    for ch, cx, top, h in sh.get('back', []):
        place(fr, ch, cx, top, h, p['ex'].get(ch, 'bored' if ch == 'HEM' else 'side'), i, t, lt, spk)
    for ch, cx, top, h in sh['chars']:
        if sh.get('pin_on_desk'): continue
        dx = 0
        if p.get('enter') == ch: dx = -700*(1-ease(lt/.4))
        place(fr, ch, cx+dx, top, h, p['ex'][ch], i, t, lt, spk)
    if sh.get('desk'): fr.alpha_composite(DESK, (0, 1400))
    if sh.get('pin_on_desk'):
        ch, cx, top, h = sh['chars'][0]; hop_ = -abs(math.sin(t*9))*14 if spk == 'PIN' and op[min(i, N-1)] > .2 else 0
        place(fr, ch, cx, top, h, p['ex'][ch], i, t, lt, spk, hop_)
    # overlays
    for nm, ox, oy, st, du in p.get('ov', []):
        u = lt-st
        if u < 0 or (du and u > du): continue
        im = img(f'{EL}/{nm}.png'); sc = back(u/.22); a = min(1, u/.1)
        if du and u > du-.2: a = max(0, (du-u)/.2)
        if nm == 'circle': sc = .9+.1*back(u/.3)
        w2, h2 = max(1, int(im.width*sc)), max(1, int(im.height*sc)); o = im.resize((w2, h2))
        if a < 1: o.putalpha(o.getchannel('A').point(lambda v: int(v*a)))
        fr.alpha_composite(o, (int(ox-w2/2), int(oy-h2/2)))
    if lid in ('t1', 'h1', 'h2', 'h3'):  # hook banner stays up through the hook
        bn = img(EL+'/banner.png'); fr.alpha_composite(bn, (int(540-bn.width/2), 90))
    # caption
    cp = f'{EL}/cap_{lid}.png'
    if os.path.exists(cp) and lt < (T[lid]['end']-s)+.25:
        c = img(cp); sc = .85+.15*back(lt/.16); c2 = c.resize((int(c.width*sc), int(c.height*sc)))
        fr.alpha_composite(c2, (int(540-c2.width/2), int(1395-c2.height/2)))
    # camera: push, punch, shake
    z = 1+p.get('push', .015)*ease(lt/max(.5, e-s)) + p.get('punch', 0)*ease(lt/.12)
    sx = sy = 0
    if p.get('shake') and lt < .45:
        k = p['shake']*(1-lt/.45); sx, sy = np.random.default_rng(i).uniform(-k, k, 2)
    if z != 1 or sx or sy:
        cw, ch_ = W/z, H/z; cx, cy = W/2+sx, H*.42+sy
        x0 = min(max(cx-cw*.5, 0), W-cw); y0 = min(max(cy-ch_*.42, 0), H-ch_)
        fr = fr.crop((int(x0), int(y0), int(x0+cw), int(y0+ch_))).resize((W, H), Image.BICUBIC)
    return fr
def audio():
    SR = sfx.SR; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', B+'/vo.wav', '-ar', str(SR), B+'/vo48.wav'], check=True)
    v, _ = sf.read(B+'/vo48.wav', dtype='float32'); n = int(TOTAL*SR); voice = np.zeros(n); voice[:min(n, len(v))] = v[:n]
    fx = np.zeros(n); lib = {k: getattr(sfx, k)() for k in ['sting', 'badum', 'pop', 'whoosh', 'hit', 'kaching', 'glitch']}
    gain = {'sting': .5, 'badum': .55, 'pop': .35, 'whoosh': .3, 'hit': .55, 'kaching': .5, 'glitch': .35}
    for lid, p in P.items():
        for k, at in p.get('sfx', []):
            t0 = (T[lid]['end']+.05) if at == 'end' else T[lid]['start']+at; j = int(t0*SR); s = lib[k][:n-j]; fx[j:j+len(s)] += s*gain[k]
    j = int((END+.1)*SR); s = lib['sting'][:n-j]; fx[j:j+len(s)] += s*.4
    mus = sfx.music(TOTAL)*.16
    # music off zones + duck under speech
    off = np.ones(n)
    for lid, p in P.items():
        if p.get('music_off'):
            k = LN.index(T[lid]); s0 = T[lid]['start']; e0 = LN[k+1]['start'] if k+1 < len(LN) else TOTAL
            off[int(s0*SR):int(e0*SR)] = .0
    off[int(END*SR):] = .8
    off = np.convolve(off, np.ones(int(.25*SR))/int(.25*SR), 'same')
    envv = np.convolve(np.abs(voice), np.ones(int(.2*SR))/int(.2*SR), 'same'); duck = 1-.55*np.clip(envv/.04, 0, 1)
    out = voice*1.0+fx+mus*off*duck
    out /= max(1e-6, np.abs(out).max())/.92
    sf.write(B+'/mix.wav', out.astype(np.float32), SR)
if __name__ == '__main__':
    t_from, t_to = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 and sys.argv[1] not in ('chunk', 'mux') else (0, TOTAL)
    os.makedirs('out', exist_ok=True)
    if sys.argv[1:2] == ['mux']:
        audio(); n = int(sys.argv[2])
        open(B+'/chunks.txt', 'w').write(''.join(f"file 'chunk{k}.mp4'\n" for k in range(n)))
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', B+'/chunks.txt', '-i', B+'/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'out/ep01_the_intern.mp4'], check=True)
        print('muxed', TOTAL); sys.exit()
    if sys.argv[1:2] == ['chunk']:
        k, n = int(sys.argv[2]), int(sys.argv[3]); nf = int(TOTAL*FPS); a, b = nf*k//n, nf*(k+1)//n
        pr = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', f'{B}/chunk{k}.mp4'], stdin=subprocess.PIPE)
        for i in range(a, b): pr.stdin.write(frame(i).convert('RGB').tobytes())
        pr.stdin.close(); pr.wait(); print('chunk', k); sys.exit()
    audio()
    out = sys.argv[3] if len(sys.argv) > 3 else 'out/ep01_the_intern.mp4'
    pr = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-ss', str(t_from), '-t', str(t_to-t_from), '-i', B+'/mix.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(int(t_from*FPS), int(t_to*FPS)):
        pr.stdin.write(frame(i).convert('RGB').tobytes())
    pr.stdin.close(); pr.wait(); print('done', out, round(TOTAL, 1))
