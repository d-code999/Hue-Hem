import json, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
class Puppet:
    def __init__(self, partdir, rigfile):
        R = json.load(open(rigfile)); self.R = R; s = R['scale']; hs = R['head_scale']
        self.img = {}; self.piv = {}; self.att = {}
        for k, f in R['parts'].items():
            im = Image.open(f'{partdir}/{f}').convert('RGBA')
            sc = s*hs if k in ('head', 'head_side', 'blink') else s
            if k == 'blink': sc *= R.get('blink_scale', 1)
            self.img[k] = im.resize((max(1, int(im.width*sc)), max(1, int(im.height*sc))), Image.LANCZOS); self.sc_k = None
        self.s, self.hs = s, hs
        for k, p in R['pivot'].items():
            sc = s*hs if k == 'head' else s; self.piv[k] = (p[0]*sc, p[1]*sc)
        for k, p in R['attach'].items(): self.att[k] = (p[0]*s, p[1]*s)   # in torso coords
    @staticmethod
    def place(canvas, im, pivot, target, ang):
        # rotate im about pivot by ang degrees (counter-clockwise positive) and paste so pivot lands at target
        w, h = im.size; px, py = pivot; r = int(math.hypot(max(px, w-px), max(py, h-py)))+2
        sq = Image.new('RGBA', (2*r, 2*r)); sq.paste(im, (int(r-px), int(r-py)))
        if abs(ang) > 0.01: sq = sq.rotate(ang, resample=Image.BICUBIC, center=(r, r))
        canvas.alpha_composite(sq, (int(target[0]-r), int(target[1]-r)))
    def mouth(self, op, rnd, smile=0.3):
        R = self.R; hs = self.s*self.hs; w = R['mouth_w']*hs*(1-.35*rnd)*(1+.1*smile); W = int(R['mouth_w']*hs*1.6)+8
        m = Image.new('RGBA', (W, W)); d = ImageDraw.Draw(m); cx = cy = W/2
        h = max(2, op*R['mouth_w']*hs*.75)
        if op < .08:
            d.arc([cx-w/2, cy-w*.25-smile*w*.15, cx+w/2, cy+w*.25+smile*w*.15], 20, 160, fill=(90, 40, 35, 255), width=max(2, int(4*hs*1.6)))
        else:
            d.ellipse([cx-w/2, cy-h*.35, cx+w/2, cy+h*.65], fill=(95, 25, 30, 255))
            if op > .25: d.rectangle([cx-w*.32, cy-h*.35, cx+w*.32, cy-h*.35+h*.18], fill=(250, 248, 240, 255))
            if op > .45: d.ellipse([cx-w*.25, cy+h*.2, cx+w*.25, cy+h*.62], fill=(205, 90, 95, 255))
            d.arc([cx-w/2, cy-h*.35, cx+w/2, cy+h*.65], 0, 360, fill=(120, 55, 50, 255), width=max(1, int(2*hs*1.6)))
        return m
    def head_image(self, op, rnd, blink, smile):
        R = self.R; hs = self.s*self.hs; h = self.img['head'].copy(); d = ImageDraw.Draw(h)
        nx, ny = R['nose'][0]*hs, R['nose'][1]*hs
        if not R.get('no_nose'): d.arc([nx-14*hs*1.6, ny-10*hs*1.6, nx+6*hs*1.6, ny+14*hs*1.6], 300, 100, fill=tuple(max(0,v-50) for v in R['skin'])+(255,), width=max(2, int(3*hs*1.6)))
        m = self.mouth(op, rnd, smile); mx, my = R['mouth'][0]*hs, R['mouth'][1]*hs
        h.alpha_composite(m, (int(mx-m.width/2), int(my-m.height/2)))
        if blink:
            sk = tuple(R['skin'])+(255,)
            for ex, ey, rx, ry in R['eyes']:
                ex, ey, rx, ry = ex*hs, ey*hs, rx*hs, ry*hs
                d.ellipse([ex-rx, ey-ry, ex+rx, ey+ry], fill=sk)
                d.arc([ex-rx*.9, ey-ry*.6, ex+rx*.9, ey+ry*.5], 20, 160, fill=(45, 30, 28, 255), width=max(2, int(5*hs*1.6)))
        return h
    def draw(self, canvas, x, y, P):
        """x,y = hip point on canvas. P: dict of angles + mouth/blink."""
        tw, th = self.img['torso'].size; tpx, tpy = self.piv['torso']
        ox, oy = x-tpx, y-tpy+P.get('bob', 0)       # torso top-left
        T = lambda k: (ox+self.att[k][0], oy+self.att[k][1])
        lean = P.get('lean', 0)
        def rot(pt):  # rotate torso-space point around hip by lean
            a = math.radians(-lean); dx, dy = pt[0]-x, pt[1]-(y+P.get('bob', 0))
            return (x+dx*math.cos(a)-dy*math.sin(a), y+P.get('bob', 0)+dx*math.sin(a)+dy*math.cos(a))
        self.place(canvas, self.img['legB'], self.piv['legB'], T('legB'), P.get('legB', 0))
        if 'legF' in self.img: self.place(canvas, self.img['legF'], self.piv['legF'], T('legF'), P.get('legF', 0))
        self.place(canvas, self.img['armB'], self.piv['armB'], rot(T('armB')), P.get('armB', 0)+lean)
        self.place(canvas, self.img['torso'], (tpx, tpy), (x, y+P.get('bob', 0)), lean)
        hd = self.head_image(P.get('mouth', 0), P.get('round', 0), P.get('blink', False), P.get('smile', .3))
        self.place(canvas, hd, self.piv['head'], rot(T('head')), P.get('head', 0)+lean)
        self.place(canvas, self.img['armF'], self.piv['armF'], rot(T('armF')), P.get('armF', 0)+lean)
