"""Scene toolkit for cut-out puppet films.
Char: a rigged puppet. Track: keyframed position/facing with auto walk cycle + timed pose layers.
Scene: background + tracks + camera keys + optional post effect. render_chunk(): frames -> mp4 (no audio)."""
import sys, math, json, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
sys.path.insert(0, '/home/user/parenting/puppet')
from puppet import Puppet
FPS, W, H = 30, 1920, 1080
PD = '/home/user/parenting/puppet'
def ease(u): u = min(1, max(0, u)); return u*u*(3-2*u)
def lerp(a, b, u): return a+(b-a)*u
def keyval(keys, t):
    """keys: [(t, value_or_tuple)], eased between keys"""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            u = ease((t-t0)/(t1-t0)) if t1 > t0 else 1
            return tuple(lerp(a, b, u) for a, b in zip(v0, v1)) if isinstance(v0, tuple) else lerp(v0, v1, u)
    return keys[-1][1]
class Voice:
    def __init__(self, ep):
        self.LL = json.load(open(f'{ep}/build/lines.json')); self.L = {l['id']: l for l in self.LL}
        vo, sr = sf.read(f'{ep}/build/vo.wav', dtype='float32'); vo = vo.mean(1) if vo.ndim > 1 else vo
        n = int((self.LL[-1]['end']+5)*FPS); hop = sr//FPS; self.op = np.zeros(n); self.rnd = np.zeros(n); self.who = ['']*n
        for i in range(n):
            x = vo[i*hop:(i+1)*hop+hop//2]
            if len(x) < 64: continue
            self.op[i] = np.sqrt((x**2).mean()); sp = np.abs(np.fft.rfft(x*np.hanning(len(x)))); f = np.fft.rfftfreq(len(x), 1/sr)
            b = (f > 150) & (f < 4000); self.rnd[i] = (sp[b]*f[b]).sum()/(sp[b].sum()+1e-9)
        for l in self.LL:
            for i in range(int(l['start']*FPS), min(n, int(l['end']*FPS)+1)): self.who[i] = l['sp']
        talk = np.array([w != '' for w in self.who]); self.op /= np.percentile(self.op[talk], 95)
        self.op = np.convolve(np.clip((self.op-.12)/.88, 0, 1)*talk, [.25, .5, .25], 'same'); self.rnd = np.clip((1700-self.rnd)/900, 0, 1)
    def s(self, lid): return self.L[lid]['start']
    def e(self, lid): return self.L[lid]['end']
    def mouth(self, sp, t):
        i = int(t*FPS)
        return (float(self.op[i]), float(self.rnd[i])) if 0 <= i < len(self.who) and self.who[i] == sp else (0., 0.)
class Char:
    CW, CH, HX, HY = 1500, 1700, 750, 900   # local canvas, hip point
    def __init__(self, name, sp):
        self.name, self.sp = name, sp; self.p = Puppet(f'{PD}/parts/{name}', f'{PD}/rig_{name}.json')
        lay = Image.new('RGBA', (self.CW, self.CH)); self.p.draw(lay, self.HX, self.HY, {}); self.feet = lay.getbbox()[3]-self.HY
        r = np.random.default_rng(hash(name) % 1000); self.blinks = np.cumsum(r.uniform(2.2, 5, 400))
    def hand(self, P, which='armF'):
        """hand point in local canvas coords (ignores lean)"""
        p = self.p; tpx, tpy = p.piv['torso']; ox, oy = self.HX-tpx, self.HY-tpy+P.get('bob', 0)
        ax, ay = ox+p.att[which][0], oy+p.att[which][1]; L = p.img[which].height-p.piv[which][1]-25
        a = math.radians(P.get(which, 0)); return ax+L*math.sin(a), ay+L*math.cos(a)
def walk_pose(t, speed=1.05, amp=1.0):
    ph = t*2*math.pi*speed
    return dict(legB=22*amp*math.sin(ph), legF=-22*amp*math.sin(ph), armB=-14*amp*math.sin(ph), armF=14*amp*math.sin(ph), bob=-9*amp*abs(math.cos(ph)))
def idle_pose(t, k=0):
    return dict(bob=-1.5*math.sin(t*1.6+k), armF=2*math.sin(t*1.3+k), armB=-2*math.sin(t*1.1+k), head=2*math.sin(t*.9+k))
class Track:
    """pos: [(t, x, feet_y)], face: [(t, +1/-1)] (else from motion), poses: [(t0, t1, fn(t)->dict or dict, fade)], scale, z"""
    def __init__(self, ch, pos, face=None, poses=(), scale=1.0, alpha=None, prop=None, walk_speed=1.05, z=None):
        self.ch, self.pos, self.face, self.poses, self.scale = ch, pos, face or [], list(poses), scale
        self.alpha, self.prop, self.ws, self.z = alpha, prop, walk_speed, z
    def at(self, t):
        x, y = keyval([(k[0], (k[1], k[2])) for k in self.pos], t)
        x2, _ = keyval([(k[0], (k[1], k[2])) for k in self.pos], t+.05); v = (x2-x)/.05
        face = 1
        for tk, f in self.face:
            if t >= tk: face = f
        if not self.face and abs(v) > 5: face = 1 if v > 0 else -1
        P = idle_pose(t, hash(self.ch.name) % 7)
        if abs(v) > 25: P.update(walk_pose(t, self.ws, min(1, abs(v)/220)))
        for t0, t1, fn, fd in self.poses:
            if t0-fd <= t <= t1+fd:
                w = min(1, (t-t0+fd)/fd if fd else 1, (t1+fd-t)/fd if fd else 1); w = ease(w)
                Q = fn(t) if callable(fn) else fn
                for k, val in Q.items():
                    if isinstance(val, (int, float)) and not isinstance(val, bool): P[k] = lerp(P.get(k, 0), val, w)
                    elif w > .5: P[k] = val
        return x, y, face, P
    def render(self, fr, t, V, freeze=None):
        tt = t if freeze is None else min(t, freeze)
        x, y, face, P = self.at(tt); ch = self.ch
        if freeze is None or t <= freeze:
            op, rnd = V.mouth(ch.sp, t); P.setdefault('mouth', op); P.setdefault('round', rnd)
            if op > .05 and 'head' not in P: P['head'] = 3*math.sin(t*3.1)
            P.setdefault('blink', any(0 <= t-b < .13 for b in ch.blinks[max(0, int(t/3.6)-3):int(t/2.2)+3]))
        lay = Image.new('RGBA', (ch.CW, ch.CH)); ch.p.draw(lay, ch.HX, ch.HY, P)
        if self.prop: self.prop(lay, ch, P, t)
        bb = lay.getbbox()
        if not bb: return
        lay = lay.crop(bb); hx, hy = ch.HX-bb[0], ch.HY-bb[1]
        if face < 0: lay = ImageOps.mirror(lay); hx = lay.width-hx
        sc = self.scale
        if abs(sc-1) > 1e-3: lay = lay.resize((max(1, int(lay.width*sc)), max(1, int(lay.height*sc))), Image.BICUBIC); hx, hy = hx*sc, hy*sc
        a = self.alpha(t) if self.alpha else 1
        if a < 1: lay.putalpha(lay.getchannel('A').point(lambda v: int(v*a)))
        if a > .3:
            sh = Image.new('RGBA', (int(330*sc)+40, int(60*sc)+40)); ImageDraw.Draw(sh).ellipse([20, 20, sh.width-20, sh.height-20], fill=(0, 0, 0, int(95*a)))
            fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)), (int(x-sh.width/2), int(y-sh.height/2)))
        fr.alpha_composite(lay, (int(x-hx), int(y-ch.feet*sc-hy)))
def ball_prop(lay, ch, P, t, hold=True):
    hx, hy = ch.hand(P, 'armF'); r = 52
    if not hold: return
    d = ImageDraw.Draw(lay); cx, cy = hx+10, hy-25
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(214, 40, 48, 255), outline=(255, 255, 255, 255), width=5)
    d.ellipse([cx-r*.45, cy-r*.6, cx-r*.05, cy-r*.25], fill=(255, 150, 150, 255))
    d.arc([cx-r, cy-r*.4, cx+r, cy+r*.4], 0, 180, fill=(250, 210, 60, 255), width=6)
def phone_prop(lay, ch, P, t):
    if P.get('armF', 0) < 60: return
    hx, hy = ch.hand(P, 'armF'); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([hx-22, hy-58, hx+26, hy+30], 9, fill=(25, 25, 35, 255), outline=(255, 255, 255, 255), width=4)
    d.rectangle([hx-15, hy-48, hx+19, hy+18], fill=(120, 200, 255, 255))
class Scene:
    def __init__(self, start, end, bg, tracks, cam, post=None, freeze=None, xfade=.35):
        self.start, self.end, self.tracks, self.cam, self.post, self.freeze, self.xfade = start, end, tracks, cam, post, freeze, xfade
        self.bg = Image.open(bg).convert('RGBA') if isinstance(bg, str) else bg
    def frame(self, t, V):
        fr = self.bg.copy()
        for tr in sorted(self.tracks, key=lambda tr: tr.z if tr.z is not None else tr.at(min(t, self.freeze or 1e9))[1]):
            tr.render(fr, t, V, self.freeze)
        z, cx, cy = keyval([(k[0], (k[1], k[2], k[3])) for k in self.cam], t) if isinstance(self.cam, list) else self.cam(t)
        bw, bh = fr.size; cw = bw/z; ch = cw*H/W
        cx = min(max(cx, cw/2), bw-cw/2); cy = min(max(cy, ch/2), bh-ch/2)
        img = fr.crop((int(cx-cw/2), int(cy-ch/2), int(cx+cw/2), int(cy+ch/2))).resize((W, H), Image.BICUBIC).convert('RGB')
        if self.post: img = self.post(img, t)
        return img
def render_chunk(scenes, V, t0, t1, out):
    p = subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p {out}', shell=True, stdin=subprocess.PIPE)
    for i in range(int(round(t0*FPS)), int(round(t1*FPS))):
        t = i/FPS; k = next((j for j, s in enumerate(scenes) if s.start <= t < s.end), len(scenes)-1); sc = scenes[k]
        img = sc.frame(t, V)
        if k > 0 and sc.xfade and t-sc.start < sc.xfade:
            img = Image.blend(scenes[k-1].frame(t, V), img, ease((t-sc.start)/sc.xfade))
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()
# post effects
def desat(img, amt, dark=0):
    g = ImageOps.grayscale(img).convert('RGB'); img = Image.blend(img, g, amt)
    return ImageEnhance.Brightness(img).enhance(1-dark) if dark else img
def grade(img, rgb, amt):
    return Image.blend(img, Image.new('RGB', img.size, rgb), amt)
