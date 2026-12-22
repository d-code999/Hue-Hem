import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
W, H = 2400, 1350; rng = np.random.default_rng(4)
y = np.linspace(0, 1, H)[:, None]
top, bot = np.array([14, 18, 48]), np.array([70, 40, 90])
sky = (top*(1-y)+bot*y)[:, None, :].repeat(W, 1)[:, :, :].reshape(H, W, 3) if False else np.broadcast_to((top*(1-y)+bot*y)[:, None, :], (H, W, 3)).copy()
im = Image.fromarray(sky.astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
for _ in range(60): x, yy = rng.uniform(0, W), rng.uniform(0, 380); d.ellipse([x-1.5, yy-1.5, x+1.5, yy+1.5], fill=(255, 255, 230, 180))
city = Image.new('RGBA', (W, H)); c = ImageDraw.Draw(city); x = 0
while x < W:
    w = rng.uniform(60, 170); h = rng.uniform(150, 420); col = tuple(int(v) for v in rng.uniform([18, 18, 40], [34, 30, 62])) + (255,)
    c.rectangle([x, 760-h, x+w, 760], fill=col)
    for wx in np.arange(x+10, x+w-12, 22):
        for wy in np.arange(760-h+14, 750, 28):
            if rng.random() < .35: c.rectangle([wx, wy, wx+9, wy+12], fill=(255, 214, 140, int(rng.uniform(120, 230))))
    x += w+rng.uniform(0, 12)
im.alpha_composite(city.filter(ImageFilter.GaussianBlur(2.5)))
crowd = Image.new('RGBA', (W, H)); cr = ImageDraw.Draw(crowd)
for _ in range(0):
    x = rng.uniform(0, W); s = rng.uniform(.8, 1.2); col = tuple(int(v) for v in rng.uniform([40, 30, 60], [90, 60, 110])) + (255,)
    cr.ellipse([x-26*s, 640-260*s, x+26*s, 640-205*s], fill=col); cr.rounded_rectangle([x-42*s, 640-212*s, x+42*s, 800], 30, fill=col)
im.alpha_composite(crowd.filter(ImageFilter.GaussianBlur(7)))
d = ImageDraw.Draw(im)
d.rectangle([0, 780, W, H], fill=(58, 40, 52, 255))
for k in range(0, W, 120): d.line([(k, 780), (k-300, H)], fill=(70, 50, 62, 255), width=3)
d.rectangle([0, 760, W, 790], fill=(40, 30, 45, 255))
glow = Image.new('RGBA', (W, H)); g = ImageDraw.Draw(glow); lights = Image.new('RGBA', (W, H)); l = ImageDraw.Draw(lights)
for (x0, x1, y0, sag) in [(-100, 1300, 120, 140), (1100, 2500, 90, 160), (300, 2000, 300, 120)]:
    pts = [(x, y0+sag*(1-((x-(x0+x1)/2)/((x1-x0)/2))**2)) for x in np.linspace(x0, x1, 60)]
    l.line(pts, fill=(30, 25, 30, 255), width=3)
    for i in range(2, 60, 3):
        px, py = pts[i]; colr = [(255, 210, 120), (255, 160, 200), (180, 220, 255)][i % 3]
        g.ellipse([px-26, py-20, px+26, py+32], fill=colr+(120,)); l.ellipse([px-7, py+2, px+7, py+18], fill=colr+(255,))
im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14))); im.alpha_composite(lights)
bok = Image.new('RGBA', (W, H)); b = ImageDraw.Draw(bok)
for _ in range(25):
    x, yy, r = rng.uniform(0, W), rng.uniform(200, 760), rng.uniform(20, 60); colr = [(255, 200, 120), (255, 140, 200), (150, 200, 255)][rng.integers(3)]
    b.ellipse([x-r, yy-r, x+r, yy+r], fill=colr+(45,))
im.alpha_composite(bok.filter(ImageFilter.GaussianBlur(4)))
im.convert('RGB').save('bg_party.png'); print('ok')
