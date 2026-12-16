"""Scene engine: renders a list of scenes (background + puppets + actions keyed to script lines) to one video.
Each character's mouth is driven by the voice track during that character's own lines."""
import sys, math, json, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageOps
sys.path.insert(0, '/home/user/parenting/puppet')
from puppet import Puppet
FPS, W, H = 30, 1920, 1080
def ease(u): u = min(1, max(0, u)); return u*u*(3-2*u)
class Voice:
    def __init__(self, ep):
        self.LL = json.load(open(f'{ep}/build/lines.json')); self.L = {l['id']: l for l in self.LL}
        vo, sr = sf.read(f'{ep}/build/vo.wav', dtype='float32'); self.vo = vo.mean(1) if vo.ndim > 1 else vo; self.sr = sr
        n = int((self.LL[-1]['end']+3)*FPS); hop = sr//FPS; self.op = np.zeros(n); self.rnd = np.zeros(n); self.who = ['']*n
        for i in range(n):
            x = self.vo[i*hop:(i+1)*hop+hop//2]
            if len(x) < 64: continue
            self.op[i] = np.sqrt((x**2).mean()); sp = np.abs(np.fft.rfft(x*np.hanning(len(x)))); f = np.fft.rfftfreq(len(x), 1/sr)
            b = (f > 150) & (f < 4000); self.rnd[i] = (sp[b]*f[b]).sum()/(sp[b].sum()+1e-9)
        for l in self.LL:
            for i in range(int(l['start']*FPS), min(n, int(l['end']*FPS)+1)): self.who[i] = l['sp']
        talk = np.array([w != '' for w in self.who]); self.op /= np.percentile(self.op[talk], 95)
        self.op = np.convolve(np.clip((self.op-.12)/.88, 0, 1)*talk, [.25, .5, .25], 'same'); self.rnd = np.clip((1700-self.rnd)/900, 0, 1)
    def t(self, lid, edge='start'): return self.L[lid][edge]
    def mouth(self, sp, i): return (float(self.op[i]), float(self.rnd[i])) if 0 <= i < len(self.who) and self.who[i] == sp else (0., 0.)
class Actor:
    """one character in a scene. track(t) -> dict(x, y, face(+1 right/-1 left), scale, extra pose params)"""
    def __init__(self, puppet, sp, track, seed=0):
        self.p, self.sp, self.track = puppet, sp, track; r = np.random.default_rng(seed); self.blinks = np.cumsum(r.uniform(2.5, 5, 200))
    def render(self, fr, t, i, V):
        S = self.track(t); P = dict(S.get('pose', {}))
        op, rnd = V.mouth(self.sp, i); P.setdefault('mouth', op); P.setdefault('round', rnd)
        P.setdefault('blink', any(0 <= t-b < .12 for b in self.blinks[:int(t/2)+3]))
        if op > 0 and 'head' not in S.get('pose', {}): P['head'] = 3*math.sin(t*3.1)
        lay = Image.new('RGBA', (W, H)); sc = S.get('scale', 1.0)
        self.p.draw(lay, W/2, H/2, P)
        if S.get('face', 1) < 0: lay = ImageOps.mirror(lay)
        if abs(sc-1) > 1e-3: lay = lay.resize((int(W*sc), int(H*sc)), Image.BICUBIC)
        sh = Image.new('RGBA', fr.size); ImageDraw.Draw(sh).ellipse([S['x']-140*sc, S['y']+270*sc, S['x']+140*sc, S['y']+305*sc], fill=(0, 0, 0, 100))
        fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        fr.alpha_composite(lay, (int(S['x']-lay.width/2), int(S['y']-lay.height/2)))
def walk_pose(t, speed=1.05, amp=1.0):
    ph = t*2*math.pi*speed
    return dict(legB=22*amp*math.sin(ph), legF=-22*amp*math.sin(ph), armB=-14*amp*math.sin(ph), armF=14*amp*math.sin(ph), bob=-9*amp*abs(math.cos(ph)))
def idle_pose(t, k=0):
    return dict(bob=-1.5*math.sin(t*1.6+k), armF=2*math.sin(t*1.3+k), armB=-2*math.sin(t*1.1+k), head=2.5*math.sin(t*.9+k))
def render(scenes, V, out, t_from=0, t_to=None, audio=None):
    """scenes: list of dict(start, end, bg(PIL RGB), actors[list], cam(t)->(zoom,cx,cy))"""
    t_to = t_to or scenes[-1]['end']; n0, n1 = int(t_from*FPS), int(t_to*FPS)
    aud = f'-ss {t_from} -t {t_to-t_from} -i {audio}' if audio else ''
    p = subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - {aud} -vf "vignette=PI/5,format=yuv420p" -c:v libx264 -crf 18 -preset veryfast {"-c:a aac -b:a 192k -shortest" if audio else ""} {out}', shell=True, stdin=subprocess.PIPE)
    for i in range(n0, n1):
        t = i/FPS; sc = next((s for s in scenes if s['start'] <= t < s['end']), scenes[-1]); lt = t-sc['start']
        bg = sc['bg']; fr = bg.copy().convert('RGBA')
        for a in sorted(sc['actors'], key=lambda a: a.track(lt).get('z', 0)): a.render(fr, lt, i, V)
        z, cx, cy = sc.get('cam', lambda lt: (1, bg.width/2, bg.height/2))(lt); cw, ch = W/z, H/z
        cx = min(max(cx, cw/2), bg.width-cw/2); cy = min(max(cy, ch/2), bg.height-ch/2)
        fr = fr.crop((int(cx-cw/2), int(cy-ch/2), int(cx-cw/2)+int(cw), int(cy-ch/2)+int(ch))).resize((W, H), Image.BICUBIC)
        p.stdin.write(fr.convert('RGB').tobytes())
    p.stdin.close(); p.wait()
