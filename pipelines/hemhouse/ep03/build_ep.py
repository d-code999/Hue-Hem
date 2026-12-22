"""The Hem House Ep 3 "Midnight Visitor": one night-time bedroom, full-length Mr. Markdown tiptoeing in, a camera that cuts
and pushes, moonlight + phone glow, Rhubarb lip-sync, secret cards with sources in screen space."""
import sys, json, math, subprocess, os, numpy as np, soundfile as sf
from PIL import Image, ImageFilter, ImageEnhance, ImageChops, ImageDraw
sys.path.insert(0, '../lib'); import sfx
import mmfig
FPS, W, H = 30, 1080, 1920
B = 'build'; EL = B+'/el'; PO = B+'/poses'
LN = json.load(open(B+'/lines.json')); T = {l['id']: l for l in LN}
TOTAL = T['n2']['end']+2.2
SPLIT = float(open(EL+'/cap_n2.split').read()) if os.path.exists(EL+'/cap_n2.split') else .45
END = T['n2']['start']+(T['n2']['end']-T['n2']['start'])*SPLIT   # endcard from "Next time on…"
def ease(u): u = min(1, max(0, u)); return u*u*(3-2*u)
def back(u): u = min(1, max(0, u)); c = 1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
def lerp(a, b, u): return a+(b-a)*u
# ---------- lip-sync ----------
SHAPE = {'X': 0, 'A': 0, 'B': 1, 'G': 1, 'H': 1, 'C': 2, 'D': 2, 'E': 3, 'F': 3}
N = int(TOTAL*FPS)+2; MOUTH = {}
for l in LN:
    for c in l['cues']:
        a, b = int((l['start']+c['start'])*FPS), int((l['start']+c['end'])*FPS)
        for i in range(a, min(N, b+1)): MOUTH[(l['sp'], i)] = SHAPE[c['value']]
def mouth(ch, i): return MOUTH.get((ch, i), 0)
rb = np.random.default_rng(3); BLINK = np.cumsum(rb.uniform(2.2, 4.5, 120))
def blinking(t): return any(0 <= t-b < .13 for b in BLINK)
_c = {}
def img(name):
    if name not in _c: _c[name] = Image.open(name).convert('RGBA')
    return _c[name]
ROOM = img(EL+'/room_back.png'); BLANKET = img(EL+'/blanket.png'); TABLE = img(EL+'/table.png')
# ---------- Mr. Markdown's path ----------
DOOR, SPOT, OUT = (205, 1330, .40), (250, 1770, .58), (-330, 1800, .60)
EN0 = T['t1']['end']+.5; EN1 = T['m1']['start']-.25
EX0 = T['m11']['end']+.15; EX1 = EX0+3.4
PICK0 = T['m2']['start']+.9; PICK1 = PICK0+.7           # phone: table -> glove
BACK0 = T['m11']['start']+.3; BACK1 = BACK0+.6          # phone: glove -> table (lit, full of deals)
def mm_state(t):
    if t < EN0: return None
    if t < EN1: u = (t-EN0)/(EN1-EN0); a, b, walk = DOOR, SPOT, True; ph = (t-EN0)*.55
    elif t < EX0: u, a, b, walk, ph = 1, SPOT, SPOT, False, 0
    elif t < EX1: u = (t-EX0)/(EX1-EX0); a, b, walk = SPOT, OUT, True; ph = (t-EX0)*.7
    else: return None
    k = ease(u) if not walk else u
    return dict(x=lerp(a[0], b[0], k), y=lerp(a[1], b[1], k), s=lerp(a[2], b[2], k), walk=walk, ph=ph)
def mm_face(st): return st['x'], st['y']-(mmfig.GROUND-480)*st['s']
GLOVE = (790, 985)   # glove tip in the full-figure canvas
def glove(st): return st['x']+(GLOVE[0]-480)*st['s'], st['y']-(mmfig.GROUND-GLOVE[1])*st['s']
TABLE_PH = (452, 1138)
# ---------- beats ----------
# shot: WIDE / TIA / MM / MMCU / SEC (secret: MM medium, card on top) / PHONE (lock screen fills the frame) / SAVE
P = {
 'n1':  dict(shot='WIDE', push=.06, ov=[('title3', 540, 300, .3, 3.4)], zzz=True),
 't1':  dict(shot='TIA', after='WIDE', zzz=True),
 'm1':  dict(shot='MM', ex='smug', push=.05),
 'm2':  dict(shot='MM', ex='smug', after='PHONE'),
 'm3':  dict(shot='MMCU', ex='sneer', punch=.05, shake=8),
 'm4':  dict(shot='SEC', ex='sneer', k=1),
 'm4b': dict(shot='MMCU', ex='smug', k=1, punch=.06),
 'm5':  dict(shot='SEC', ex='sneer', k=2),
 'm6':  dict(shot='SEC', ex='smug', k=3, punch=.04),
 'm7':  dict(shot='SEC', ex='sneer', k=4),
 'm8':  dict(shot='SEC', ex='smug', k=5),
 'm9':  dict(shot='SEC', ex='sneer', k=6),
 'm10': dict(shot='SEC', ex='smug', k=7),
 't2':  dict(shot='TIA', after='MMFREEZE'),
 'm11': dict(shot='MM', ex='smug'),
 'n2':  dict(shot='SAVE'),
}
BEATS = []
for k, l in enumerate(LN):
    s = l['start'] if k else 0; e = LN[k+1]['start'] if k+1 < len(LN) else TOTAL+1; BEATS.append((s, e, l['id']))
def mm_pose(i, t, ex):
    m = mouth('MM', i); bl = m == 0 and blinking(t+.7)
    n = f'{PO}/MM_{ex}_{m}{"_b" if bl else ""}.png'
    return n if os.path.exists(n) else f'{PO}/MM_{ex}_{m}.png'
_fig = {}
def mm_fig(path, st):
    key = (path, round(st['ph']*12)/12 if st['walk'] else -1, round(st['s'], 3))
    if key not in _fig:
        if len(_fig) > 400: _fig.clear()
        f = mmfig.figure(path, st['ph'], st['walk'], 1.0)
        _fig[key] = f.resize((int(f.width*st['s']), int(f.height*st['s'])), Image.LANCZOS)
    return _fig[key]
MOON = None
def night(fr, glow, t, phone_lit_at=None):
    """moonlight grade: cool and dim, a soft beam from the window, a phone glow where the screen is."""
    global MOON
    if MOON is None:
        w, h = W//4, H//4; yy, xx = np.mgrid[0:h, 0:w].astype(float)
        beam = np.clip(1-np.abs((xx-150)+(yy-100)*.55)/70, 0, 1)*np.clip(1-yy/(h*.95), 0, 1)
        vig = 1-.5*(((xx-w/2)/(w/2))**2+((yy-h*.48)/(h/2))**2)**1.2
        MOON = (np.clip(.40+.34*beam, 0, 1)*np.clip(vig, .3, 1))
    m = MOON.copy()
    if glow:
        w, h = W//4, H//4; yy, xx = np.mgrid[0:h, 0:w].astype(float)
        gx, gy, r, k = glow; m = m+k*np.exp(-(((xx-gx/4)**2+((yy-gy/4))**2)/(2*(r/4)**2)))
    L = Image.fromarray((np.clip(m, 0, 1.2)/1.2*255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
    rgb = fr.convert('RGB'); lit = ImageChops.multiply(rgb, Image.merge('RGB', [L, L, L])); lit = ImageEnhance.Brightness(lit).enhance(1.2)
    r, g, b = lit.split(); lit = Image.merge('RGB', [r.point(lambda v: int(v*.80)), g.point(lambda v: int(v*.88)), b.point(lambda v: min(255, int(v*1.12)))])
    if glow:   # pink-white screen light on whatever it falls on
        gx, gy, r, k = glow; gl = Image.new('L', (W//4, H//4), 0); ImageDraw.Draw(gl).ellipse([gx/4-r/4, gy/4-r/4, gx/4+r/4, gy/4+r/4], fill=int(110*k))
        gl = gl.filter(ImageFilter.GaussianBlur(r/10)).resize((W, H), Image.BILINEAR)
        lit = Image.composite(Image.blend(lit, Image.new('RGB', (W, H), (255, 140, 200)), .45), lit, gl)
    return lit.convert('RGBA')
def scene(i, t, ex, freeze=False):
    """the room in world coordinates (1080x1920) with Tia, Mr. Markdown and the phone; returns (frame, mm_state, glow)"""
    fr = ROOM.copy()
    tm = mouth('TIA', i); head = img(EL+('/tia_mumble.png' if tm else '/tia_sleep.png'))
    br = math.sin(t*1.3)*3; fr.alpha_composite(head, (900-head.width//2, int(755+br)))
    fr.alpha_composite(BLANKET, (0, int(br*.4))); fr.alpha_composite(TABLE)
    st = mm_state(t); glow = None
    # phone
    held = PICK1 <= t < BACK0; ph_lit = t >= PICK0
    if st and (PICK0 <= t < PICK1 or BACK0 <= t < BACK1 or held):
        g = glove(st)
        if t < PICK1: u = ease((t-PICK0)/(PICK1-PICK0)); a, b = TABLE_PH, g
        elif t >= BACK0: u = ease((t-BACK0)/(BACK1-BACK0)); a, b = g, TABLE_PH
        else: u, a, b = 1, g, g
        px, py = lerp(a[0], b[0], u), lerp(a[1], b[1], u)-math.sin(u*math.pi)*90; flat = False
    else: px, py = TABLE_PH; flat = True
    ph = img(EL+('/phone_lit.png' if ph_lit else '/phone_dark.png'))
    phone = ph.resize((66, 120)).rotate(78, expand=True) if flat else ph.resize((int(ph.width*.9), int(ph.height*.9)))
    if st:
        path = mm_pose(i, t, ex); f = mm_fig(path, st)
        if freeze: f = f   # held still: no walk, eyes on Tia
        fx, fy = st['x']-480*st['s'], st['y']-mmfig.GROUND*st['s']
        fr.alpha_composite(f, (int(fx), int(fy)))
        if ph_lit and not flat:
            fcx, fcy = mm_face(st); glow = ((px+fcx)/2, (py+fcy)/2, 380*st['s']/.58, .55)
    fr.alpha_composite(phone, (int(px-phone.width/2), int(py-phone.height/2)))
    if ph_lit and flat and t > PICK0: glow = (px, py-40, 170, .45)
    return fr, st, glow
def cam(shot, st, lt, d, p):
    if shot == 'WIDE': z, fx, fy = 1.0, 540, 960
    elif shot == 'TIA': z, fx, fy = 2.1, 905, 1000
    elif shot in ('MM', 'MMFREEZE'): f = mm_face(st) if st else (250, 740); z, fx, fy = 1.55, f[0]+120, f[1]+170
    elif shot == 'MMCU': f = mm_face(st) if st else (250, 740); z, fx, fy = 2.3, f[0]+60, f[1]+120
    elif shot == 'SEC': f = mm_face(st) if st else (250, 740); z, fx, fy = 1.3, f[0]+170, f[1]+120
    else: z, fx, fy = 1.0, 540, 960
    z *= 1+p.get('push', .025)*ease(lt/max(.5, d))+p.get('punch', 0)*ease(lt/.12)
    return z, fx, fy
def apply_cam(fr, z, fx, fy, sx=0, sy=0):
    cw, ch = W/z, H/z; x0 = min(max(fx+sx-cw/2, 0), W-cw); y0 = min(max(fy+sy-ch*.45, 0), H-ch)
    return fr.crop((int(x0), int(y0), int(x0+cw), int(y0+ch))).resize((W, H), Image.BICUBIC)
def put(fr, nm, x, y, u, a=1.0):
    im = img(f'{EL}/{nm}.png'); sc = back(u/.22)
    w2, h2 = max(1, int(im.width*sc)), max(1, int(im.height*sc)); o = im.resize((w2, h2))
    if a < 1: o.putalpha(o.getchannel('A').point(lambda v: int(v*a)))
    fr.alpha_composite(o, (int(x-w2/2), int(y-h2/2)))
def caption(fr, lid, lt, s, spk):
    cp = f'{EL}/cap_{lid}.png'
    if os.path.exists(f'{EL}/cap_{lid}.split'):
        r = float(open(f'{EL}/cap_{lid}.split').read()); cp = f'{EL}/cap_{lid}_' + ('a' if lt < (T[lid]['end']-T[lid]['start'])*r else 'b') + '.png'
    if os.path.exists(cp) and lt < (T[lid]['end']-s)+.3:
        c = img(cp); sc = .88+.12*back(lt/.16); c2 = c.resize((int(c.width*sc), int(c.height*sc)))
        fr.alpha_composite(c2, (int(540-c2.width/2), int((1500 if spk != 'NAR' else 1560)-c2.height/2)))
def frame(i):
    t = i/FPS
    if t >= END-.1: return img(EL+'/endcard.png').crop((0, 0, W, H)).copy()
    s, e, lid = next(b for b in BEATS if b[0] <= t < b[1]); p = P[lid]; lt = t-s; spk = T[lid]['sp']; d = e-s
    shot = p['shot']
    if p.get('after') and t > T[lid]['end']+.15: shot = p['after']
    ex = p.get('ex', 'sneer')
    if lid in ('t1', 't2') or (lid == 'n1'): ex = 'sneer'
    fr, st, glow = scene(i, t, ex)
    if shot == 'PHONE':   # his gloved hand on her lock screen: deals pop in one by one
        u = t-(T[lid]['end']+.15); base = night(fr, glow, t).filter(ImageFilter.GaussianBlur(10))
        out = ImageEnhance.Brightness(base).enhance(.55)
        ph = img(EL+'/ph_lock.png'); k = back(u/.3); w2 = int(ph.width*.95*k); h2 = int(ph.height*.95*k)
        out.alpha_composite(ph.resize((max(1, w2), max(1, h2))), (int(540-w2/2), int(900-h2/2)))
        for j in range(4):
            v = u-.45-j*.55
            if v > 0: put(out, f'nt{j+1}', 540, 760+j*175, v)
        if u > 2.75: put(out, 'badge47', 540, 1530, u-2.75)
        return out
    if shot == 'SAVE':
        out = night(fr, glow, t)
        out = ImageEnhance.Brightness(out.filter(ImageFilter.GaussianBlur(6))).enhance(.6)
        put(out, 'savecard', 540, 820, lt); caption(out, lid, lt, s, spk); return out
    z, fx, fy = cam(shot, st, lt, d, p)
    out = night(fr, glow, t)
    if p.get('zzz') and not mouth('TIA', i):
        zz = img(EL+'/zzz.png'); a = .5+.5*math.sin(t*2)
        o = zz.copy(); o.putalpha(o.getchannel('A').point(lambda v: int(v*a))); out.alpha_composite(o, (int(960-zz.width/2+math.sin(t)*10), int(820-(t*20 % 60))))
    sx = sy = 0
    if p.get('shake') and lt < .45: kk = p['shake']*(1-lt/.45); sx, sy = np.random.default_rng(i).uniform(-kk, kk, 2)
    if shot == 'MMFREEZE':
        u = t-(T[lid]['end']+.15); z *= 1+.12*ease(u/.12)
        if u < .4: sx, sy = np.random.default_rng(i).uniform(-14, 14, 2)
    out = apply_cam(out, z, fx, fy, sx, sy)
    if shot == 'MMFREEZE' and t-(T[lid]['end']+.15) < .08:
        out = Image.blend(out.convert('RGB'), Image.new('RGB', (W, H), (255, 240, 250)), .5).convert('RGBA')
    for nm, ox, oy, st_, du in p.get('ov', []):
        u = lt-st_
        if 0 <= u and (not du or u < du): put(out, nm, ox, oy, u, 1 if not du or u < du-.3 else max(0, (du-u)/.3))
    if shot == 'SEC' or (lid == 'm4b'):
        k = p['k']; put(out, f'secret{k}', 540, 250, lt if lid != 'm4b' else 1)
        put(out, f'src{k}', 540, 1340 if shot == 'SEC' else 1340, lt-.6 if lid != 'm4b' else 1)
    caption(out, lid, lt, s, spk)
    return out
def audio():
    SR = sfx.SR; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', B+'/vo.wav', '-ar', str(SR), '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=80', B+'/vo48.wav'], check=True)
    v, _ = sf.read(B+'/vo48.wav', dtype='float32'); n = int(TOTAL*SR); voice = np.zeros(n); voice[:min(n, len(v))] = v[:n]
    fx = np.zeros(n)
    def load(f):
        a, _ = sf.read(f, dtype='float32'); return a.mean(1) if a.ndim > 1 else a
    lib = {k: load(f'{B}/fx/{k}.wav') for k in ('creak', 'tiptoe', 'buzz', 'notif', 'crickets')}
    lib.update(hit=sfx.hit(), glitch=sfx.glitch(), whoosh=sfx.whoosh(), shimmer=sfx.shimmer(), dhum=sfx.dhum(), sting=sfx.sting())
    def add(k, t0, g):
        j = max(0, int(t0*SR)); s = lib[k][:max(0, n-j)]; fx[j:j+len(s)] += s*g
    add('creak', EN0-1.0, .45)                              # the door, as he slips in
    for a0, a1, rate in ((EN0, EN1, .55), (EX0, EX1, .7)):   # one soft step each time a foot lands
        k = 0
        while True:
            tt = a0+(k+.5)/(2*rate)
            if tt > a1: break
            add('tiptoe', tt, .28); k += 1
    add('whoosh', PICK0, .18); add('buzz', PICK1+.1, .3)
    for j in range(4): add('notif', T['m2']['end']+.15+.45+j*.55, .32)
    add('shimmer', T['m2']['end']+.15+2.75, .25)
    add('glitch', T['m3']['start'], .25)
    for k in range(1, 8):
        lid = ['m4', 'm5', 'm6', 'm7', 'm8', 'm9', 'm10'][k-1]; add('dhum', T[lid]['start']-.05, .45)
    add('hit', T['t2']['end']+.15, .6)
    add('sting', END-.1, .5)
    # crickets bed through the whole night (looped), and music: Sneaky Snitch for the creep, Hitman under the secrets
    cr = lib['crickets']; bed = np.tile(cr, int(n/len(cr))+1)[:n]; bed = bed/(np.sqrt(np.mean(bed**2))+1e-9)*.012
    def track(f, a, b, lvl):
        mt = load(f); seg = np.zeros(n); j0, j1 = int(a*SR), min(n, int(b*SR)); L_ = j1-j0
        x = np.tile(mt, int(L_/len(mt))+1)[:L_]; x = x/(np.sqrt(np.mean(x**2))+1e-9)*lvl
        fi, fo = int(1.2*SR), int(1.5*SR); x[:fi] *= np.linspace(0, 1, fi); x[-fo:] *= np.linspace(1, 0, fo); seg[j0:j1] = x; return seg
    mus = track(B+'/music_a.wav', EN0-1.2, T['m3']['start']+.3, .03) + track(B+'/music_b.wav', T['m3']['start'], T['t2']['start']+.4, .028) \
        + track(B+'/music_a.wav', T['m11']['start']-.3, TOTAL, .03)
    envv = np.convolve(np.abs(voice), np.ones(int(.2*SR))/int(.2*SR), 'same'); duck = 1-.55*np.clip(envv/.04, 0, 1)
    out = voice+fx+mus*duck+bed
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
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', B+'/chunks.txt', '-i', B+'/mix.wav', '-c:v', 'copy', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'out/HemHouse_Ep03_Midnight_Visitor.mp4'], check=True)
        print('muxed', round(TOTAL, 1))
    elif sys.argv[1] == 'stills':
        for tt in sys.argv[2:]:
            frame(int(float(tt)*FPS)).convert('RGB').resize((360, 640)).save(f'/tmp/claude-0/s/493300492780/e3_{tt}.png')
