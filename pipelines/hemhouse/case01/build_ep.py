"""Tia's Case Files #1: Dior. News-desk case-study format: wide desk shot, close-ups, full-screen evidence photos with credits,
fact cards, lower third, ticker, mood shift (warm -> cold) at the dark-truth half."""
import sys, json, math, subprocess, os, numpy as np, soundfile as sf
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
sys.path.insert(0, '../lib'); import sfx
FPS, W, H = 30, 1080, 1920
B = 'build'; EL = B+'/el'; PO = B+'/poses'; IM = B+'/img'
LN = json.load(open(B+'/lines.json')); T = {l['id']: l for l in LN}
END = T['c12']['end']+.6; TOTAL = END+2.6
def ease(u): u = min(1, max(0, u)); return u*u*(3-2*u)
def back(u): u = min(1, max(0, u)); c = 1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
SHAPE = {'X': 0, 'A': 0, 'B': 1, 'G': 1, 'H': 1, 'C': 2, 'D': 2, 'E': 3, 'F': 3}
N = int(TOTAL*FPS)+2; MOUTH = {}
for l in LN:
    for c in l['cues']:
        a, b = int((l['start']+c['start'])*FPS), int((l['start']+c['end'])*FPS)
        for i in range(a, min(N, b+1)): MOUTH[i] = SHAPE[c['value']]
rb = np.random.default_rng(3); BLINK = np.cumsum(rb.uniform(2.2, 4.5, 90))
def blinking(t): return any(0 <= t-b < .13 for b in BLINK)
_c = {}
def img(name, scale=None):
    k = (name, scale)
    if k not in _c:
        im = Image.open(name).convert('RGBA')
        if scale: im = im.resize((int(im.width*scale), int(im.height*scale)), Image.LANCZOS)
        _c[k] = im
    return _c[k]
ROOM, DESK, TV = img(EL+'/room.png'), img(EL+'/desk.png'), img(EL+'/tv.png')
def cover(path, w, h):
    k = ('cov', path, w, h)
    if k not in _c:
        im = Image.open(path).convert('RGBA'); s = max(w/im.width, h/im.height)
        im = im.resize((int(im.width*s)+1, int(im.height*s)+1), Image.LANCZOS); x, y = (im.width-w)//2, (im.height-h)//2
        _c[k] = im.crop((x, y, x+w, y+h))
    return _c[k]
LOGO = img(IM+'/logo.png'); _la = np.array(Image.open(IM+'/logo.png').convert('LA'))
_m = ((_la[..., 0] < 128) & (_la[..., 1] > 0)).astype(np.uint8)*255; LOGO_W = Image.new('RGBA', LOGO.size, (245, 240, 232, 255)); LOGO_W.putalpha(Image.fromarray(_m))
# beats: shot WIDE / CU / EVID(photo) ; ex = expression ; card ; tv = image on the wall screen
P = {
 'c1':  dict(shot='EVID', photo='store', card='f_price', ex='gasp'),
 'c2':  dict(shot='WIDE', ex='excited', strap=True, tv='logo'),
 'c3':  dict(shot='WIDE', ex='proud', card='f_1946', tv='logo'),
 'c4':  dict(shot='WIDE', ex='think', card='f_lady', tv='bag'),
 'c1b': dict(shot='CU', ex='plead', card='f_core', push=.05),
 'c5':  dict(shot='EVID', photo='bag', card='f_why', ex='side'),
 'c6':  dict(shot='WIDE', ex='think', card='f_lvmh', card2='f_ads', tv='logo'),
 'c6b': dict(shot='EVID', photo='store2', card='f_margin', ex='gasp'),
 'c7':  dict(shot='WIDE', ex='guilty', dark=True, tv='court'),
 'c8':  dict(shot='EVID', photo='court', card='f_court', ex='plead', dark=True),
 'c8b': dict(shot='CU', ex='plead', card='f_paid', dark=True, push=.06),
 'c9':  dict(shot='WIDE', ex='think', card='f_fair', dark=True, tv='court'),
 'c10': dict(shot='EVID', photo='croc', card='f_skin', ex='pout', dark=True),
 'c11': dict(shot='CU', ex='plead', card='f_core', dark=True, push=.08),
 'c12': dict(shot='WIDE', ex='proud', save=True),
}
BEATS = []
for k, l in enumerate(LN):
    s = l['start'] if k else 0; e = LN[k+1]['start'] if k+1 < len(LN) else END; BEATS.append((s, e, l['id']))
def tia(i, t, ex, sc):
    m = MOUTH.get(i, 0); bl = m == 0 and blinking(t)
    n = f'{PO}/TIA_{ex}_{m}{"_b" if bl else ""}.png'
    if not os.path.exists(n): n = f'{PO}/TIA_{ex}_{m}.png'
    return img(n, sc)
TVR = (690, 330, 360, 250)
def tvimg(k):
    if k == 'logo':
        c = Image.new('RGBA', TVR[2:], (243, 235, 220, 255)); lg = LOGO.resize((300, 130)); c.alpha_composite(lg, (30, 60)); return c
    return cover(f'{IM}/{k}.jpg', *TVR[2:])
def put(fr, nm, x, y, u, a=1.0):
    if u < 0: return
    im = img(f'{EL}/{nm}.png'); sc = back(u/.22)
    w2, h2 = max(1, int(im.width*sc)), max(1, int(im.height*sc)); o = im.resize((w2, h2))
    if a < 1: o.putalpha(o.getchannel('A').point(lambda v: int(v*a)))
    fr.alpha_composite(o, (int(x-w2/2), int(y-h2/2)))
def grade(fr, dark, lt):
    if not dark: return fr
    k = ease(lt/1.2) if dark == 'in' else 1
    rgb = fr.convert('RGB'); d = ImageEnhance.Brightness(rgb).enhance(1-.32*k)
    d = Image.blend(d, Image.new('RGB', (W, H), (40, 70, 120)), .10*k)
    return d.convert('RGBA')
def frame(i):
    t = i/FPS
    if t >= END: return img(EL+'/endcard.png').crop((0, 0, W, H)).copy()
    s, e, lid = next(b for b in BEATS if b[0] <= t < b[1]); p = P[lid]; lt = t-s; d = e-s
    dark = p.get('dark') and ('in' if lid == 'c7' else True)
    if p['shot'] == 'EVID':
        z = 1.0+.07*ease(lt/max(1, d)); ph = cover(f"{IM}/{p['photo']}.jpg", int(W*1.08), int(H*1.08))
        cw, ch = int(W/z*1.0), int(H/z*1.0); x0 = (ph.width-cw)//2; y0 = (ph.height-ch)//2
        fr = ph.crop((x0, y0, x0+cw, y0+ch)).resize((W, H), Image.BICUBIC)
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(sh)
        for y in range(0, H, 8): dd.rectangle([0, y, W, y+8], fill=(8, 12, 18, int(200*max(0, (y-H*.45)/(H*.55))**1.2)))
        fr.alpha_composite(sh); fr = grade(fr, dark, lt)
        if p.get('logo'):
            top = Image.new('RGBA', (W, 420), (0, 0, 0, 0)); td = ImageDraw.Draw(top)
            for y in range(0, 420, 6): td.rectangle([0, y, W, y+6], fill=(8, 12, 18, int(210*(1-y/420))))
            fr.alpha_composite(top); fr.alpha_composite(LOGO_W.resize((360, 156)), (360, 130))
        put(fr, p['card'], 540, 1130, lt+.3 if lid == 'c1' else lt-.25)
        put(fr, 'cr_'+p['photo'], 540, 1400, 1)
    else:
        fr = ROOM.copy()
        if p.get('tv'):
            fr.alpha_composite(TV.resize((TVR[2]+16, TVR[3]+16)), (TVR[0]-8, TVR[1]-8)); fr.alpha_composite(tvimg(p['tv']), TVR[:2])
        br = math.sin(t*2.0)*3
        im = tia(i, t, p['ex'], .72); fr.alpha_composite(im, (int(530-im.width/2), int(470+br)))
        # laptop glow on her face
        fr.alpha_composite(DESK)
        fr = grade(fr, dark, lt)
        if p['shot'] == 'CU':
            z = 1.75*(1+p.get('push', .03)*ease(lt/max(.5, d))+p.get('punch', 0)*ease(lt/.12)); fx, fy = 530, 800
        else:
            z = 1.0+.04*ease(lt/max(.5, d)); fx, fy = 540, 900
        cw, ch = W/z, H/z; x0 = min(max(fx-cw/2, 0), W-cw); y0 = min(max(fy-ch*.45, 0), H-ch)
        fr = fr.crop((int(x0), int(y0), int(x0+cw), int(y0+ch))).resize((W, H), Image.BICUBIC)
        if p.get('card2') and os.path.exists(f'{EL}/cap_{lid}.split') and lt >= (T[lid]['end']-T[lid]['start'])*float(open(f'{EL}/cap_{lid}.split').read()):
            put(fr, p['card2'], 540, 108+img(f"{EL}/{p['card2']}.png").height/2, lt-(T[lid]['end']-T[lid]['start'])*float(open(f'{EL}/cap_{lid}.split').read()))
        elif p.get('card'): put(fr, p['card'], 540, 108+img(f"{EL}/{p['card']}.png").height/2, lt-.3)
        if p.get('strap'): put(fr, 'strap', 60+380, 1120, lt-.2)
        if p.get('save') and t > T['c12']['start']+.4: put(fr, 'savecard', 540, 330, lt-.4)
    # bug + ticker (all shots)
    fr.alpha_composite(img(EL+'/bug.png'), (24, 40))
    tk = img(EL+'/ticker.png'); tw = tk.width; strip = Image.new('RGBA', (tw*2+W, tk.height)); strip.alpha_composite(tk, (0, 0)); strip.alpha_composite(tk, (tw, 0)); strip.alpha_composite(tk, (2*tw, 0)) if 2*tw < strip.width else None
    off = int((t*120) % tw); fr.alpha_composite(strip.crop((off, 0, off+W, tk.height)), (0, 1786))
    # caption
    cp = f'{EL}/cap_{lid}.png'
    if os.path.exists(f'{EL}/cap_{lid}.split'):
        r = float(open(f'{EL}/cap_{lid}.split').read()); cp = f'{EL}/cap_{lid}_' + ('a' if lt < (T[lid]['end']-T[lid]['start'])*r else 'b') + '.png'
    if os.path.exists(cp) and lt < (T[lid]['end']-s)+.3:
        c = img(cp); sc = .9+.1*back(lt/.16); c2 = c.resize((int(c.width*sc), int(c.height*sc)))
        fr.alpha_composite(c2, (int(540-c2.width/2), int(1600-c2.height/2)))
    return fr
def audio():
    SR = sfx.SR; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', B+'/vo.wav', '-ar', str(SR), '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=80', B+'/vo48.wav'], check=True)
    v, _ = sf.read(B+'/vo48.wav', dtype='float32'); n = int(TOTAL*SR); voice = np.zeros(n); voice[:min(n, len(v))] = v[:n]
    def load(f):
        a, _ = sf.read(f, dtype='float32'); return a.mean(1) if a.ndim > 1 else a
    fx = np.zeros(n); lib = {'typing': load(B+'/fx/typing.wav'), 'news': load(B+'/fx/news.wav'), 'pop': sfx.pop(), 'whoosh': sfx.whoosh(), 'sting': sfx.sting(), 'dhum': sfx.dhum()}
    def add(k, t0, g):
        j = max(0, int(t0*SR)); s_ = lib[k][:max(0, n-j)]; fx[j:j+len(s_)] += s_*g
    add('dhum', 0.0, .35)
    for lid, p in P.items():
        if p.get('card'): add('pop', T[lid]['start']+.3, .25)
        if p['shot'] == 'EVID': add('whoosh', T[lid]['start']-.05, .2)
    for k in range(len(LN)-1):   # typing in the pauses between lines
        a0, a1 = LN[k]['end'], LN[k+1]['start']
        if a1-a0 > .5: add('typing', a0+.1, .18)
    add('news', T['c2']['start']-.3, .35); add('sting', END-.1, .45)
    def track(f, a, b, lvl):
        mt = load(f); seg = np.zeros(n); j0, j1 = int(a*SR), min(n, int(b*SR)); L_ = j1-j0
        x = np.tile(mt, int(L_/len(mt))+1)[:L_]; x = x/(np.sqrt(np.mean(x**2))+1e-9)*lvl
        fi, fo = int(.8*SR), int(1.2*SR); x[:fi] *= np.linspace(0, 1, fi); x[-fo:] *= np.linspace(1, 0, fo); seg[j0:j1] = x; return seg
    mus = track(B+'/Thinking_Music.wav', 0, T['c7']['start']+.4, .03) + track(B+'/Heartbreaking.wav', T['c7']['start']-.2, TOTAL, .034)
    envv = np.convolve(np.abs(voice), np.ones(int(.2*SR))/int(.2*SR), 'same'); duck = 1-.55*np.clip(envv/.04, 0, 1)
    out = voice+fx+mus*duck; out /= max(1e-6, np.abs(out).max())/.92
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
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', B+'/chunks.txt', '-i', B+'/mix.wav', '-c:v', 'copy', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'out/TiasCaseFiles_01_Dior.mp4'], check=True)
        print('muxed', round(TOTAL, 1))
    elif sys.argv[1] == 'stills':
        for tt in sys.argv[2:]:
            frame(int(float(tt)*FPS)).convert('RGB').resize((360, 640)).save(f'/tmp/claude-0/s/493300492780/k_{tt}.png')
