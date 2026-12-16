"""Builds rig_<NAME>.json from extracted kit pieces (same piece order as the Arav kit)."""
import sys, json, numpy as np, cv2
from PIL import Image
def face(c):
    im = np.asarray(Image.open(f'parts/{c}/piece0.png').convert('RGBA')).astype(int)
    a = im[..., 3] > 200; a = cv2.erode(a.astype(np.uint8), np.ones((31, 31), np.uint8)) > 0
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    wh = a & (r > 215) & (g > 210) & (b > 200) & (np.abs(r-b) < 40)
    n, lab, st, ce = cv2.connectedComponentsWithStats(cv2.morphologyEx(wh.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), 8)
    comps = sorted([i for i in range(1, n) if st[i][4] > 150 and st[i][1] > im.shape[0]*.2], key=lambda i: -st[i][4])[:2]
    comps = sorted(comps, key=lambda i: st[i][0])
    eyes = []
    for i in comps:
        x, y, w, h, _ = st[i]; eyes.append([int(x+w/2), int(y+h/2), int(w*.62), int(h*.75)])
    ey = np.mean([e[1] for e in eyes]); d = abs(eyes[1][0]-eyes[0][0]); xm = (eyes[0][0]+eyes[1][0])/2
    sk = im[int(ey+.45*d), int(xm)-10:int(xm)+10, :3].reshape(-1, 3).mean(0)
    return eyes, ey, d, xm, [int(v) for v in sk]
def build(c, o):
    P = json.load(open(f'parts/{c}/pieces.json')); n = len(P)
    sz = lambda k: (P[k]['w']+8, P[k]['h']+8)
    eyes, ey, d, xm, sk = face(c)
    hw, hh = sz(0); tw, th = sz(1)
    parts = dict(head='piece0.png', torso='piece1.png', armB='piece2.png', armF='piece3.png', legB='piece4.png')
    if n == 8: parts.update(legF='piece5.png', head_side='piece6.png', blink='piece7.png')
    else: parts.update(head_side='piece5.png', blink='piece6.png')
    sh, hip = o.get('shoulder', (.14, .2)), o.get('hip', .9)
    R = dict(scale=o['scale'], head_scale=o.get('head_scale', .6), parts=parts,
        pivot=dict(head=[int(hw*o.get('neck_x', .5)), int(hh*.96)], torso=[tw//2, int(th*hip)],
                   armB=[sz(2)[0]//2, 30], armF=[sz(3)[0]//2, 30], legB=[sz(4)[0]//2, 18]),
        attach=dict(head=[int(tw*.5), int(th*o.get('neck_y', .1))], armB=[int(tw*(1-sh[0])), int(th*sh[1])], armF=[int(tw*sh[0]), int(th*sh[1])],
                    legB=[int(tw*o.get('legx', (.62, .38))[0]), int(th*hip)]),
        mouth=[int(xm+o.get('mx', .12)*d), int(ey+o.get('my', .95)*d)], mouth_w=int(d*o.get('mw', .42)),
        nose=[int(xm+.2*d), int(ey+.5*d)], skin=sk, eyes=eyes, no_nose=o.get('no_nose', False), smile_bias=o.get('smile', .3))
    if n == 8: R['pivot']['legF'] = [sz(5)[0]//2, 18]; R['attach']['legF'] = [int(tw*o.get('legx', (.62, .38))[1]), int(th*hip)]
    else: R['pivot']['legB'] = [sz(4)[0]//2, 10]; R['attach']['legB'] = [tw//2, int(th*hip)]
    json.dump(R, open(f'rig_{c}.json', 'w'), indent=1); return R
O = {  # per-character tuning; scale makes everyone the right height next to adult Arav (kit drawn at a different size)
 'MEERA': dict(scale=.5, hip=.8, shoulder=(.12, .2)),
 'DAD':   dict(scale=.52, hip=.93, shoulder=(.12, .2), my=1.18, no_nose=True, mw=.4),
 'MOM':   dict(scale=.52, hip=.93, shoulder=(.1, .22)),
 'BUA':   dict(scale=.52, hip=.62, shoulder=(.13, .2)),
 'LARAV': dict(scale=.34, head_scale=.74, hip=.92, shoulder=(.12, .2)),
 'PIHU':  dict(scale=.3, head_scale=.76, hip=.86, shoulder=(.17, .22), legx=(.6, .4)),
}
if __name__ == '__main__':
    for c in (sys.argv[1:] or O):
        R = build(c, O[c]); print(c, 'eyes', R['eyes'], 'mouth', R['mouth'], R['mouth_w'], 'skin', R['skin'])
