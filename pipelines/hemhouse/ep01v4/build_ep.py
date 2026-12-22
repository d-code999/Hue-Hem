"""The Hem House Ep 1 v3: story-first 2D episode with lighting, daily-soap zooms and Rhubarb lip-sync."""
import sys, json, math, subprocess, os, numpy as np, soundfile as sf
from PIL import Image, ImageFilter, ImageEnhance, ImageChops
sys.path.insert(0, '../lib'); import sfx
FPS, W, H = 30, 1080, 1920
B = 'build'; EL = B+'/el'; PO = B+'/poses'
LN = json.load(open(B+'/lines.json')); T = {l['id']: l for l in LN}
END = T['n7']['start']-.2; TOTAL = T['n7']['end']+2.0
def ease(u): u = min(1, max(0, u)); return u*u*(3-2*u)
def back(u): u = min(1, max(0, u)); c = 1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
# ---------- lip-sync from Rhubarb ----------
SHAPE = {'X': 0, 'A': 0, 'B': 1, 'G': 1, 'H': 1, 'C': 2, 'D': 2, 'E': 3, 'F': 3}
N = int(TOTAL*FPS)+2; MOUTH = {}; WHO = ['']*N
for l in LN:
    for c in l['cues']:
        a, b = int((l['start']+c['start'])*FPS), int((l['start']+c['end'])*FPS)
        for i in range(a, min(N, b+1)): MOUTH[(l['sp'], i)] = SHAPE[c['value']]
    for i in range(int(l['start']*FPS), min(N, int(l['end']*FPS)+1)): WHO[i] = l['sp']
def mouth(ch, i): return MOUTH.get((ch, i), 0)
# ---------- images ----------
_c = {}
def img(name, h=None):
    k = (name, h)
    if k not in _c:
        im = Image.open(name).convert('RGBA')
        if h: im = im.resize((int(im.width*h/im.height), h), Image.LANCZOS)
        _c[k] = im
    return _c[k]
BG = img(EL+'/bg.png').crop((0, 0, W, H)); BGB = BG.filter(ImageFilter.GaussianBlur(9)); DESK = img(EL+'/desk.png'); MMBG = img(EL+'/mmbg.png').crop((0, 0, W, H))
def rays():
    r = Image.new('L', (W//4, H//4), 0); px = r.load()
    for y in range(H//4):
        for x in range(W//4):
            d = (x*.8 - y*.35 + 10) % 60; v = max(0, 1-abs(d-30)/14) * max(0, 1 - y/(H//4*.75)) * (1 if x < W//4*.7 else .3)
            px[x, y] = int(255*v*.5)
    return r.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(14))
RAYS = rays(); WARM = Image.new('RGB', (W, H), (255, 226, 170))
DUST = np.random.default_rng(5).uniform(0, 1, (36, 4))
# ---------- shots ----------
SH = {
 'TWO':    dict(chars=[('TIA', 290, 620, 1280), ('HEM', 800, 580, 1300)], desk=True),
 'HEM_CU': dict(chars=[('HEM', 540, -200, 2900)], blur=True),
 'HEM_MED':dict(chars=[('HEM', 560, 200, 2000)], desk=True),
 'TIA_CU': dict(chars=[('TIA', 540, -120, 2700)], blur=True),
 'PIN_CU': dict(chars=[('PIN', 540, 640, 1000)], desk=True, pin=True, back=[('HEM', 860, 260, 1500)]),
 'WIDE':   dict(chars=[('HEM', 760, 560, 1250)], desk=True, pin_small=True),
 'MM':     dict(chars=[('MM', 540, 150, 1750)], bg='mm'),
}
FACE = {'HEM': .22, 'TIA': .24, 'PIN': .5, 'MM': .17}   # face height as a fraction of the figure, for spotlights and zooms
# light: (ambient, spotlight gain, tint) ; spotlight follows the speaker
P = {
 'n1': dict(shot='HEM_MED', ex={'HEM': 'bored'}, light='dark', sil=1, sfx=[('click', -.3), ('drone', -.2)]),
 'n2': dict(shot='HEM_MED', ex={'HEM': 'look'}, light='dark', sil='fade', zoom=('HEM', 'end'), card=('HEM', 'end')),
 'n3': dict(shot='HEM_MED', ex={'HEM': 'stare'}, light='soft', push=.07),
 'n4': dict(shot='WIDE', ex={'HEM': 'bored', 'PIN': 'cheeky'}, light='lightson', ov=[('title', 540, 640, .25, 3.4)], sfx=[('click', 0), ('shimmer', .2)], music=1),
 'p1': dict(shot='PIN_CU', ex={'PIN': 'excited', 'HEM': 'bored'}, light='warm', popup='PIN', sfx=[('boing', 0)], zoom=('PIN', 'end'), card=('PIN', 'end'), music=1),
 'n5': dict(shot='WIDE', ex={'HEM': 'bored', 'PIN': 'cheeky'}, light='warm', sfx=[('doorbell', 'end')], music=1),
 't1': dict(shot='TWO', ex={'TIA': 'excited', 'HEM': 'bored'}, light='warm', enter='TIA', sfx=[('whoosh', 0)], zoom=('TIA', 'end'), card=('TIA', 'end'), music=1),
 'h1': dict(shot='HEM_CU', ex={'HEM': 'bored'}, light='spot', music=1),
 't2': dict(shot='TIA_CU', ex={'TIA': 'guilty'}, light='spot', music=1),
 'h2': dict(shot='HEM_CU', ex={'HEM': 'eyeroll'}, light='spot', push=.05, music=0),
 'h3': dict(shot='HEM_CU', ex={'HEM': 'brow'}, light='spot', punch=.09, sfx=[('sting', 0)], music=0),
 'p2': dict(shot='PIN_CU', ex={'PIN': 'innocent', 'HEM': 'stare'}, light='warm', sfx=[('badum', 'end')], music=1),
 'h4': dict(shot='HEM_MED', ex={'HEM': 'smirk'}, light='spot', music=1),
 't3': dict(shot='TIA_CU', ex={'TIA': 'excited'}, light='spot', music=1),
 'h5': dict(shot='HEM_MED', ex={'HEM': 'look'}, light='spot', ov=[('q1', 540, 330, .2, None)], sfx=[('whoosh', .15)], music=1),
 't4': dict(shot='TIA_CU', ex={'TIA': 'think'}, light='spot', ov=[('q1', 540, 330, -1, None)], music=1),
 'h6': dict(shot='HEM_CU', ex={'HEM': 'bored'}, light='spot', ov=[('wrong', 540, 1120, 0, None)], sfx=[('hit', 0)], music=0),
 'p3': dict(shot='PIN_CU', ex={'PIN': 'cheeky', 'HEM': 'eyeroll'}, light='warm', sfx=[('badum', 'end')], music=1),
 'h7': dict(shot='HEM_MED', ex={'HEM': 'brow'}, light='spot', ov=[('q2', 540, 330, .2, None)], sfx=[('whoosh', .15)], music=1),
 't5': dict(shot='TIA_CU', ex={'TIA': 'think'}, light='spot', ov=[('q2', 540, 330, -1, None)], music=1),
 'h8': dict(shot='HEM_MED', ex={'HEM': 'smirk'}, light='spot', ov=[('outfits', 830, 1050, .1, None)], sfx=[('pop', .1)], music=1),
 't6': dict(shot='TIA_CU', ex={'TIA': 'gasp'}, light='spot', punch=.14, shake=18, sfx=[('hit', 0)], music=0),
 'h9': dict(shot='HEM_MED', ex={'HEM': 'look'}, light='spot', ov=[('q3', 540, 330, .2, None)], sfx=[('whoosh', .15)], music=1),
 't7': dict(shot='TIA_CU', ex={'TIA': 'excited'}, light='spot', ov=[('q3', 540, 330, -1, None)], shake=8, music=1),
 'h10': dict(shot='HEM_CU', ex={'HEM': 'smirk'}, light='spot', punch=.08, ov=[('wrong', 540, 1120, .5, None)], sfx=[('hit', .5)], music=0),
 'p4': dict(shot='PIN_CU', ex={'PIN': 'excited', 'HEM': 'bored'}, light='warm', ov=[('score', 540, 330, 0, None)], sfx=[('badum', 'end')], music=1),
 't8': dict(shot='TIA_CU', ex={'TIA': 'plead'}, light='soft', music=1),
 'h11': dict(shot='HEM_MED', ex={'HEM': 'smirk'}, light='spot', ov=[('tag4000', 850, 1170, 1.5, None)], sfx=[('pop', 1.5)], music=1),
 't9': dict(shot='TIA_CU', ex={'TIA': 'think'}, light='spot', music=1),
 'h12': dict(shot='HEM_CU', ex={'HEM': 'bored'}, light='spot', music=1),
 't10': dict(shot='TIA_CU', ex={'TIA': 'plead'}, light='spot', shake=8, music=1),
 'h13': dict(shot='HEM_CU', ex={'HEM': 'smirk'}, light='spot', punch=.12, sfx=[('whoosh', -.05)], music=0),
 't11': dict(shot='TIA_CU', ex={'TIA': 'gasp'}, light='spot', punch=.16, shake=22, sfx=[('hit', 0)], music=0),
 'h14': dict(shot='HEM_MED', ex={'HEM': 'almost'}, light='spot', ov=[('math20', 540, 1170, .2, None), ('cpw', 540, 330, 'cpw', None)], sfx=[('pop', .2), ('shimmer', 'cpw')], music=1),
 't12': dict(shot='TIA_CU', ex={'TIA': 'guilty'}, light='soft', ov=[('hoodie', 850, 1110, 1.2, None)], push=.05, music=0),
 'h15': dict(shot='HEM_CU', ex={'HEM': 'almost'}, light='soft', push=.05, sfx=[('shimmer', .3)], music=0),
 't13': dict(shot='TIA_CU', ex={'TIA': 'excited'}, ex2=('panic', .55), light='spot', sfx=[('whoosh', 'mid')], music=1),
 'p5': dict(shot='PIN_CU', ex={'PIN': 'innocent', 'HEM': 'look'}, light='warm', ov=[('card', 730, 1215, 0, None)], sfx=[('badum', 'end')], music=1),
 'n6': dict(shot='WIDE', ex={'HEM': 'look', 'PIN': 'shock'}, light='flicker', sfx=[('heartbeat', 0), ('drone', 0)]),
 'm1': dict(shot='MM', ex={'MM': 'smug'}, light='pink', ov=[('neon', 540, 260, 0, 'line')], shake=10, sfx=[('kaching', 0)], zoom=('MM', 'end'), card=('MM', 'end')),
 'h16': dict(shot='HEM_CU', ex={'HEM': 'alarm'}, light='cold', punch=.14, sfx=[('hit', 0)]),
 'n7': dict(shot='END'),
}
BEATS = []
for k, l in enumerate(LN):
    s = l['start'] if k else 0; e = LN[k+1]['start'] if k+1 < len(LN) else TOTAL+1; BEATS.append((s, e, l['id']))
rb = np.random.default_rng(3); BLINK = np.cumsum(rb.uniform(2.2, 4.5, 90))
def blinking(t): return any(0 <= t-b < .13 for b in BLINK)
def silhouette(im, k):
    if k <= 0: return im
    dark = Image.new('RGBA', im.size, (12, 16, 14, 255)); dark.putalpha(im.getchannel('A'))
    return Image.blend(im, dark, k)
def figure(ch, ex, i, t, h, sil=0):
    m = mouth(ch, i); bl = m == 0 and blinking(t+len(ch)*.37)
    n = f'{PO}/{ch}_{ex}_{m}{"_b" if bl else ""}.png'
    if not os.path.exists(n): n = f'{PO}/{ch}_{ex}_{m}.png'
    im = img(n, h); return silhouette(im, sil) if sil else im
def light_map(mode, spots, t, lt):
    """returns (L image 'L' mode brightness map at quarter res, tint rgb)"""
    w, h = W//4, H//4; yy, xx = np.mgrid[0:h, 0:w]
    amb, gain, tint = {'dark': (.06, 1.05, (1, .95, .85)), 'warm': (.86, .22, (1, .96, .88)), 'spot': (.7, .4, (1, .97, .9)),
                       'soft': (.62, .5, (1, .93, .84)), 'lightson': (.86, .22, (1, .96, .88)), 'flicker': (.4, .3, (.95, .85, 1)),
                       'pink': (.55, .5, (1, .75, .9)), 'cold': (.5, .55, (.82, .9, 1.05))}[mode]
    if mode == 'lightson': amb = .1+.76*ease(lt/.25)
    if mode == 'dark' and lt < .05 and spots and spots[0][3] == 'first': amb, gain = 0.0, 0.0
    if mode == 'flicker': amb *= (.35 if (int(t*13) % 5 == 0 or int(t*7) % 4 == 0) else 1)
    m = np.full((h, w), float(amb))
    for cx, cy, r, _ in spots:
        m += gain*np.exp(-(((xx-cx/4)**2+((yy-cy/4)*.8)**2)/(2*(r/4)**2)))
    vig = 1-.45*(((xx-w/2)/(w/2))**2+((yy-h*.45)/(h/2))**2)**1.3
    m = np.clip(m*np.clip(vig, .25, 1), 0, 1.25)
    return m, tint
def frame(i):
    t = i/FPS
    if t >= T['n7']['start']-.15:
        e = img(EL+'/endcard.png').crop((0, 0, W, H)).copy(); return e
    s, e, lid = next(b for b in BEATS if b[0] <= t < b[1]); p = P[lid]; lt = t-s; spk = T[lid]['sp']; sh = SH[p['shot']]
    # --- zoom hold (daily-soap triple zoom after the line) ---
    zh = p.get('zoom'); zt = t-T[lid]['end'] if zh else -1
    fr = (MMBG if sh.get('bg') == 'mm' else (BGB if sh.get('blur') else BG)).copy()
    spots = []
    for ch, cx, top, hgt in sh.get('back', []):
        im = figure(ch, p['ex'].get(ch, 'bored'), i, t, hgt); fr.alpha_composite(im, (int(cx-im.width/2), int(top)))
    for ch, cx, top, hgt in sh['chars']:
        if sh.get('pin'): continue
        sil = p.get('sil', 0)
        if sil == 'fade': sil = 1-ease(lt/1.4)
        dx = -760*(1-ease(lt/.45)) if p.get('enter') == ch else 0
        br = math.sin(t*2.1+len(ch))*4; bob = -abs(math.sin(t*7))*7 if WHO[min(i, N-1)] == ch and mouth(ch, i) else 0
        exn = p['ex2'][0] if p.get('ex2') and lt > (T[lid]['end']-s)*p['ex2'][1] else p['ex'][ch]
        im = figure(ch, exn, i, t, hgt, sil); fr.alpha_composite(im, (int(cx+dx-im.width/2), int(top+br+bob)))
        spots.append((cx+dx, top+hgt*FACE[ch], hgt*(.13 if p.get('light') == 'dark' else .28), 'first' if lid == 'n1' else ''))
    if sh.get('desk'): fr.alpha_composite(DESK, (0, 1400))
    if sh.get('pin') or sh.get('pin_small'):
        ch, cx, top, hgt = ('PIN', 540, 640, 1000) if sh.get('pin') else ('PIN', 330, 1060, 420)
        if sh.get('pin_small') and lid == 'n4': pass
        else:
            dy = 520*(1-back(lt/.35)) if p.get('popup') == 'PIN' else 0
            hop = -abs(math.sin(t*9))*14 if spk == 'PIN' and mouth('PIN', i) else 0
            im = figure('PIN', p['ex'].get('PIN', 'cheeky'), i, t, hgt); fr.alpha_composite(im, (int(cx-im.width/2), int(top+dy+hop)))
            if sh.get('pin'): spots.append((cx, top+hgt*.5, hgt*.4, ''))
    # --- lighting ---
    mode = p.get('light', 'warm'); m, tint = light_map(mode, spots, t, lt)
    L = Image.fromarray((np.clip(m, 0, 1.25)/1.25*255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
    rgb = fr.convert('RGB'); boost = 1.25
    lit = ImageChops.multiply(rgb, Image.merge('RGB', [L, L, L])); lit = ImageEnhance.Brightness(lit).enhance(boost)
    r, g, b = lit.split(); lit = Image.merge('RGB', [r.point(lambda v: min(255, int(v*tint[0]))), g.point(lambda v: min(255, int(v*tint[1]))), b.point(lambda v: min(255, int(v*tint[2])))])
    if mode in ('warm', 'spot', 'soft', 'lightson') and sh.get('bg') != 'mm':
        ra = RAYS.point(lambda v: int(v*(.55 if mode != 'lightson' else .55*ease(lt/.4))))
        lit = Image.composite(Image.blend(lit, WARM, .35), lit, ra)
    if mode == 'pink':
        glow = Image.new('RGB', (W, H), (255, 46, 147)); lit = Image.blend(lit, glow, .08+.05*math.sin(t*20))
    fr = lit.convert('RGBA')
    # dust in the light
    if mode in ('warm', 'spot', 'soft', 'dark'):
        from PIL import ImageDraw
        d = ImageDraw.Draw(fr, 'RGBA')
        for x0, y0, sp_, sz in DUST:
            x = (x0*W + t*30*sp_) % W; y = (y0*H*.7 + t*12*(sp_-.5)) % (H*.7); a = int(45+35*math.sin(t*2+x0*9))
            d.ellipse([x, y, x+2+sz*3, y+2+sz*3], fill=(255, 240, 200, a))
    # overlays (props)
    for nm, ox, oy, st, du in p.get('ov', []):
        if st == 'cpw': st = (T[lid]['end']-s)*.55
        u = lt-st
        if du == 'line': du = T[lid]['end']-s+.3
        if u < 0 or (du and u > du): continue
        im = img(f'{EL}/{nm}.png'); sc = back(u/.22) if nm != 'circle' else .9+.1*back(u/.3); a = min(1, u/.1)
        if du and u > du-.3: a = max(0, (du-u)/.3)
        w2, h2 = max(1, int(im.width*sc)), max(1, int(im.height*sc)); o = im.resize((w2, h2))
        if a < 1: o.putalpha(o.getchannel('A').point(lambda v: int(v*a)))
        fr.alpha_composite(o, (int(ox-w2/2), int(oy-h2/2)))
    # caption (only while the line is spoken, plus a short tail)
    cp = f'{EL}/cap_{lid}.png'
    if os.path.exists(f'{EL}/cap_{lid}.split'):
        fr_ = float(open(f'{EL}/cap_{lid}.split').read()); cp = f'{EL}/cap_{lid}_' + ('a' if lt < (T[lid]['end']-T[lid]['start'])*fr_ else 'b') + '.png'
    if os.path.exists(cp) and lt < (T[lid]['end']-s)+.3 and not (zh and zt > 0):
        c = img(cp); sc = .88+.12*back(lt/.16); c2 = c.resize((int(c.width*sc), int(c.height*sc)))
        fr.alpha_composite(c2, (int(540-c2.width/2), int((1440 if spk != 'NAR' else 1500)-c2.height/2)))
    # camera
    z = 1+p.get('push', .02)*ease(lt/max(.5, e-s))+p.get('punch', 0)*ease(lt/.12); fx, fy = W/2, H*.42
    if zh and zt > 0:
        ch = zh[0]; c0 = next(c for c in sh['chars'] if c[0] == ch) if not sh.get('pin') else ('PIN', 540, 640, 1000)
        fx, fy = c0[1], c0[2]+c0[3]*FACE[ch]
        steps = [1.12, 1.3, 1.5]; k = min(2, int(zt/.32)); z = steps[k] if zt < 1.0 else 1.5+.03*(zt-1)
    sx = sy = 0
    if p.get('shake') and lt < .45:
        kk = p['shake']*(1-lt/.45); sx, sy = np.random.default_rng(i).uniform(-kk, kk, 2)
    if z != 1 or sx or sy:
        cw, ch_ = W/z, H/z; x0 = min(max(fx+sx-cw/2, 0), W-cw); y0 = min(max(fy+sy-ch_*.45, 0), H-ch_)
        fr = fr.crop((int(x0), int(y0), int(x0+cw), int(y0+ch_))).resize((W, H), Image.BICUBIC)
    if zh and zt > 0:
        if any(0 <= zt-q < .07 for q in (0, .32, .64)):   # white flash on each hit
            fr = Image.blend(fr.convert('RGB'), Image.new('RGB', (W, H), (255, 250, 240)), .55).convert('RGBA')
    for zl, zp in P.items():   # soap name card slides in after the zoom and stays 2.2 s
        if 'card' not in zp or zl not in T: continue
        u = t-(T[zl]['end']+.55)
        if 0 <= u < 2.2:
            cd = img(f'{EL}/card_{zp['card'][0]}.png'); k = ease(u/.3) if u < 1.9 else 1-ease((u-1.9)/.3)
            fr.alpha_composite(cd, (int(-cd.width+(cd.width+40)*k), 150))
    return fr
def audio():
    SR = sfx.SR; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', B+'/vo.wav', '-ar', str(SR), '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=80', B+'/vo48.wav'], check=True)
    v, _ = sf.read(B+'/vo48.wav', dtype='float32'); n = int(TOTAL*SR); voice = np.zeros(n); voice[:min(n, len(v))] = v[:n]
    fx = np.zeros(n); names = ['sting', 'badum', 'pop', 'whoosh', 'hit', 'kaching', 'glitch', 'dhum', 'click', 'doorbell', 'heartbeat', 'riser', 'shimmer', 'boing']
    lib = {k: getattr(sfx, k)() for k in names}; lib['drone'] = sfx.drone(7)
    gain = dict(sting=.5, badum=.55, pop=.3, whoosh=.3, hit=.55, kaching=.45, glitch=.3, dhum=.75, click=.6, doorbell=.5, heartbeat=.7, riser=.35, shimmer=.35, boing=.45, drone=.35)
    def put(k, t0, g=None):
        j = max(0, int(t0*SR)); s = lib[k][:n-j]; fx[j:j+len(s)] += s*(g or gain[k])
    for lid, p in P.items():
        if lid not in T: continue
        for k, at in p.get('sfx', []):
            d = T[lid]['end']-T[lid]['start']; put(k, T[lid]['end']+.05 if at == 'end' else T[lid]['start']+(d*.55 if at == 'cpw' else d*.5 if at == 'mid' else at))
        if p.get('zoom'):
            for q in (0, .32, .64): put('dhum', T[lid]['end']+q, .75 if q < .6 else .95)
            put('riser', T[lid]['end']-1.2, .25)
    put('sting', T['n7']['start']-.1, .5); put('dhum', T['n7']['start']-.15, .6)
    mus = sfx.music(TOTAL)*.17; on = np.zeros(n)
    for lid, p in P.items():
        if lid in T and p.get('music'):
            k = LN.index(T[lid]); a = T[lid]['start']-.2; b = LN[k+1]['start'] if k+1 < len(LN) else a+2
            on[int(a*SR):int(b*SR)] = 1
    on = np.convolve(on, np.ones(int(.4*SR))/int(.4*SR), 'same')
    envv = np.convolve(np.abs(voice), np.ones(int(.2*SR))/int(.2*SR), 'same'); duck = 1-.6*np.clip(envv/.04, 0, 1)
    out = voice*1.0+fx+mus*on*duck
    out /= max(1e-6, np.abs(out).max())/.92
    sf.write(B+'/mix.wav', out.astype(np.float32), SR)
if __name__ == '__main__':
    os.makedirs('out', exist_ok=True)
    if sys.argv[1] == 'chunk':
        k, n = int(sys.argv[2]), int(sys.argv[3]); nf = int(TOTAL*FPS); a, b = nf*k//n, nf*(k+1)//n
        pr = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', f'{B}/chunk{k}.mp4'], stdin=subprocess.PIPE)
        for i in range(a, b): pr.stdin.write(frame(i).convert('RGB').tobytes())
        pr.stdin.close(); pr.wait(); print('chunk', k)
    elif sys.argv[1] == 'mux':
        audio(); n = int(sys.argv[2]); open(B+'/chunks.txt', 'w').write(''.join(f"file 'chunk{k}.mp4'\n" for k in range(n)))
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', B+'/chunks.txt', '-i', B+'/mix.wav', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'out/HemHouse_Ep01_The_Intern_v3.mp4'], check=True)
        print('muxed', round(TOTAL, 1))
    elif sys.argv[1] == 'stills':
        for tt in sys.argv[2:]:
            frame(int(float(tt)*FPS)).convert('RGB').resize((360, 640)).save(f'/tmp/claude-0/s/493300492780/scratchpad/v3_{tt}.png')
