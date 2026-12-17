"""Editorial 'case file' art: real photo -> painterly duotone square, with one red accent."""
import numpy as np, sys
from PIL import Image, ImageFilter, ImageOps
IM = '../../case01/build/img/'
def paint(path, size=1000, lo=(8,14,40), mid=(38,96,230), hi=(200,220,255), crop=None):
    im = Image.open(path).convert('RGB')
    if crop: im = im.crop(crop)
    im = ImageOps.fit(im, (size, size), Image.LANCZOS)
    g = im.convert('L').filter(ImageFilter.ModeFilter(7)).filter(ImageFilter.SMOOTH_MORE)
    g = ImageOps.autocontrast(g, cutoff=1)
    a = np.asarray(g, dtype=np.float32)/255
    rng = np.random.default_rng(1)
    streak = rng.normal(0, 1, (size, size)).astype(np.float32)
    streak = np.asarray(Image.fromarray(((streak*40)+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.BoxBlur(0)).resize((size, size)), np.float32)
    # brush texture: directional blur of noise
    br = Image.fromarray((rng.random((size, size))*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6))
    br = np.asarray(br.resize((size//6, size)).resize((size, size), Image.BICUBIC), np.float32)/255-.5
    a = np.clip(a + br*.12 + rng.normal(0,.03,(size,size)), 0, 1)
    lo, mid, hi = [np.array(c, np.float32) for c in (lo, mid, hi)]
    t = a[..., None]
    out = np.where(t < .5, lo + (mid-lo)*(t/.5), mid + (hi-mid)*((t-.5)/.5))
    return Image.fromarray(out.clip(0,255).astype(np.uint8))
if __name__ == '__main__':
    paint(IM+'bag.jpg').save('art_bag.png')
    paint(IM+'court.jpg', lo=(20,8,10), mid=(120,40,40), hi=(240,214,190)).save('art_court.png')
    paint(IM+'store.jpg', lo=(6,20,16), mid=(30,110,90), hi=(215,235,220)).save('art_store.png')
    paint(IM+'store.jpg').save('art_store_blue.png')
    print('ok')
from PIL import ImageDraw
def red_rays(base, ox, oy, x_split, n=900, seed=4):
    """Dark right panel with fine red rays fanning out of a point: the price draining away."""
    W, H = base.size; im = base.convert('RGBA')
    dark = Image.new('RGBA', (W-x_split, H), (10, 12, 26, 255)); im.alpha_composite(dark, (x_split, 0))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = np.random.default_rng(seed)
    for _ in range(n):
        y2 = oy + r.normal(0, 1)*H*.16; x0 = ox + r.uniform(-10, 40)
        a = int(r.uniform(60, 230)); c = (int(r.uniform(190, 255)), int(r.uniform(10, 50)), int(r.uniform(20, 40)), a)
        d.line([(x0, oy + r.normal(0, 6)), (W, y2)], fill=c, width=1)
    lay = lay.filter(ImageFilter.GaussianBlur(.4)); im.alpha_composite(lay)
    return im.convert('RGB')
def bez(p, n=400):
    p = np.array(p, np.float32); t = np.linspace(0, 1, n)[:, None]
    return ((1-t)**3)*p[0] + 3*((1-t)**2)*t*p[1] + 3*(1-t)*t*t*p[2] + t**3*p[3]
def red_thread(base, pts, seed=2, tag=None):
    """One red thread pulled loose: the labour inside the price. Fibrous: many jittered strands."""
    im = base.convert('RGBA'); W, H = im.size
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = np.random.default_rng(seed)
    for seg in pts:
        c = bez(seg)
        for k in range(26):
            j = r.normal(0, 1.6, c.shape) + r.normal(0, 4.5, 2)
            d.line([tuple(q) for q in (c + j)], fill=(int(r.uniform(200, 255)), int(r.uniform(15, 45)), 30, int(r.uniform(90, 220))), width=int(r.choice([2, 3, 4])))
        for _ in range(60):  # frayed fibres
            q = c[int(r.uniform(0, len(c)))]; a = r.uniform(0, 6.28); L = r.uniform(6, 22)
            d.line([tuple(q), (q[0]+np.cos(a)*L, q[1]+np.sin(a)*L)], fill=(230, 30, 40, 150), width=1)
    lay = lay.filter(ImageFilter.GaussianBlur(.5))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(lay.getchannel('A').point(lambda v: v//2)); sh = sh.filter(ImageFilter.GaussianBlur(6))
    im.alpha_composite(sh, (6, 8)); im.alpha_composite(lay)
    return im.convert('RGB')
