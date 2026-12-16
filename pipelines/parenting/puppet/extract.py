import sys, numpy as np, cv2, json, os
from PIL import Image
src, outdir = sys.argv[1], sys.argv[2]; os.makedirs(outdir, exist_ok=True)
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
r, g, b = im[..., 0], im[..., 1], im[..., 2]
greenness = g - np.maximum(r, b)                     # >0 means green
alpha = np.clip(1 - (greenness - 40) / 80, 0, 1)      # soft key
# despill: pull green down to max(r,b) on edges
im[..., 1] = np.where(greenness > 0, np.maximum(r, b) + np.clip(greenness, 0, 1e9) * (alpha), g)
mask = (alpha > .5).astype(np.uint8)
n, lab, stats, cent = cv2.connectedComponentsWithStats(cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), 8)
pieces = []
for i in range(1, n):
    x, y, w, h, a = stats[i]
    if a < 3000: continue
    pad = 4; x0, y0 = max(0, x-pad), max(0, y-pad); x1, y1 = min(im.shape[1], x+w+pad), min(im.shape[0], y+h+pad)
    m = (lab[y0:y1, x0:x1] == i)
    rgba = np.dstack([im[y0:y1, x0:x1], alpha[y0:y1, x0:x1]*255*m]).clip(0, 255).astype(np.uint8)
    pieces.append(dict(x=int(x), y=int(y), w=int(w), h=int(h), rgba=rgba))
pieces.sort(key=lambda p: (p['y'] > im.shape[0]*0.5, p['x']))
meta = []
for k, p in enumerate(pieces):
    Image.fromarray(p['rgba']).save(f'{outdir}/piece{k}.png'); meta.append({kk: p[kk] for kk in 'xywh'})
json.dump(meta, open(f'{outdir}/pieces.json', 'w'), indent=1); print(len(pieces), meta)
