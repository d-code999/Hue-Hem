"""Full-length Mr. Markdown: the tag-head pose (cut at the chest) + a jacket hem + thin stick legs that tiptoe.
figure(pose_png, phase, walking, lean) -> RGBA canvas 960x2300, feet at y≈2240. phase in cycles (1 = two steps)."""
import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
SUIT = (200, 218, 55); SUIT_D = (150, 166, 20); INK = (28, 22, 20); PINK = (255, 46, 147); PINK_D = (190, 20, 100)
HIP_Y = 1600; GROUND = 2240; CW, CH = 960, 2300
_up = {}
def upper(path):
    if path in _up: return _up[path]
    im = Image.open(path).convert('RGBA'); a = np.array(im)
    ext = 170; band = a[-24:].astype(np.float32); mean = band.mean(0, keepdims=True); mean[..., 3] = (band[..., 3] > 0).all(0)*255
    rng = np.random.default_rng(4); last = mean.repeat(ext, 0); n = rng.normal(0, 7, (ext, a.shape[1], 1))
    last[..., :3] = np.clip(last[..., :3]+n, 0, 255); last = last.astype(np.uint8)   # continue the suit with its own colours and grain
    out = np.zeros((CH, CW, 4), np.uint8); out[:1440] = a; out[1440:1440+ext] = last
    # rounded jacket hem: cut the corners and add a shadow line
    yy, xx = np.mgrid[1440:1440+ext, 0:CW]; cols = np.where(a[-1, :, 3] > 0)[0]; x0, x1 = cols.min(), cols.max()
    r = 70; cut = ((xx < x0+r) & ((xx-(x0+r))**2+(yy-(1440+ext-r))**2 > r*r) & (yy > 1440+ext-r)) | ((xx > x1-r) & ((xx-(x1-r))**2+(yy-(1440+ext-r))**2 > r*r) & (yy > 1440+ext-r))
    blk = out[1440:1440+ext]; blk[cut] = 0
    im2 = Image.fromarray(out); d = ImageDraw.Draw(im2)
    d.line([(x0+40, 1440+ext-6), (x1-40, 1440+ext-6)], fill=SUIT_D+(255,), width=8)
    _up[path] = (im2, (x0+x1)//2); return _up[path]
def leg(d, hip, foot, knee_out, lift):
    hx, hy = hip; fx, fy = foot
    mx, my = (hx+fx)/2, (hy+fy)/2; L = math.hypot(fx-hx, fy-hy); bend = max(0, 330-L/2)*.9+lift*.55
    kx, ky = mx+knee_out*bend, my-bend*.15
    d.line([(hx, hy), (kx, ky), (fx, fy)], fill=INK, width=20, joint='curve')
    d.ellipse([kx-13, ky-13, kx+13, ky+13], fill=INK)
    return kx, ky
def shoe(d, fx, fy, dirx, tilt):
    # pointy pink shoe with a curled toe; tilt>0 = tiptoe (heel up)
    S = 1.7
    pts = [(fx+(px-fx)*S, fy+(py-fy)*S) for px, py in [(fx-34*dirx, fy-8-tilt*.6), (fx-30*dirx, fy+8), (fx+70*dirx, fy+10+tilt*.2), (fx+108*dirx, fy-6+tilt*.3), (fx+96*dirx, fy-22+tilt*.3), (fx+40*dirx, fy-18)]]
    d.polygon(pts, fill=PINK, outline=PINK_D)
    tx, ty = fx+96*dirx*S, fy+(-25+tilt*.3)*S; d.ellipse([tx-14, ty-14, tx+14, ty+14], fill=PINK)
def figure(path, phase=0.0, walking=False, step=1.0, gesture=0):
    up, cx = upper(path); c = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    hips = [(cx-70, HIP_Y), (cx+70, HIP_Y)]
    bob = 0
    for k, (hx, hy) in enumerate(hips):
        dirx = -1 if k == 0 else 1
        if walking:
            ph = (phase*2*math.pi + k*math.pi)
            up_ = max(0, math.sin(ph))                              # this leg is in the air half the cycle
            fx = hx + dirx*30 + math.cos(ph)*90*step
            fy = GROUND - up_*230*step                              # big, slow, exaggerated knee lift
            kneeo = dirx*(1.0 if up_ > 0 else .35)
            leg(d, (hx, hy), (fx, fy), kneeo, up_*160*step); shoe(d, fx, fy, dirx, 18+up_*30)
            bob = -abs(math.sin(phase*2*math.pi))*30*step
        else:
            fx, fy = hx+dirx*60, GROUND
            leg(d, (hx, hy), (fx, fy), dirx*.25, 0); shoe(d, fx, fy, dirx, 10)
    shadow = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); ImageDraw.Draw(shadow).ellipse([cx-260, GROUND-10, cx+260, GROUND+50], fill=(0, 0, 0, 90))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    out = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); out.alpha_composite(shadow); out.alpha_composite(c)
    out.alpha_composite(up, (0, int(bob)))
    return out
if __name__ == '__main__':
    W = Image.new('RGB', (5*300, 720), '#777')
    for k, ph in enumerate([0, .15, .3, .5, .7]):
        f = figure('build/poses/MM_sneer_0.png', ph, True); f.thumbnail((300, 720)); W.paste(f, (k*300, 0), f)
    W.save('/tmp/claude-0/s/493300492780/mmwalk.jpg')
