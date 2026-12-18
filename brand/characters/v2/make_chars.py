"""Hue & Hem cast v2: big-head, big-eye style (Divya's street-survey reference, 18 Dec 2026).
Run: python3 make_chars.py  -> writes <char>_<expr>.svg (600x900) for every character and expression."""
import os, math
OUT = os.path.dirname(os.path.abspath(__file__))
EXPR = ['neutral', 'happy', 'smug', 'shocked', 'sceptical', 'angry', 'embarrassed', 'frozen']
# per expression: lid (0 open .. 1 closed), pupil dx, dy, pupil r, brow (l_angle, r_angle, lift), mouth, blush, extra
E = {
 'neutral':     dict(lid=.15, px=0,  py=2,  pr=17, bl=(-4, 4, 0),   mouth='flat',   blush=False, extra=None),
 'happy':       dict(lid=.05, px=0,  py=0,  pr=17, bl=(-8, 8, 10),  mouth='smile',  blush=True,  extra=None),
 'smug':        dict(lid=.55, px=10, py=4,  pr=15, bl=(6, -10, 4),  mouth='smirk',  blush=False, extra=None),
 'shocked':     dict(lid=0,   px=0,  py=0,  pr=10, bl=(-14, 14, 26),mouth='o',      blush=False, extra='lines'),
 'sceptical':   dict(lid=.35, px=-8, py=2,  pr=15, bl=(12, -16, 6), mouth='side',   blush=False, extra=None),
 'angry':       dict(lid=.3,  px=0,  py=6,  pr=14, bl=(24, -24, -10),mouth='grit',  blush=False, extra='vein'),
 'embarrassed': dict(lid=.25, px=-14,py=8,  pr=14, bl=(-14, 14, 8), mouth='wavy',   blush=True,  extra='sweat'),
 'frozen':      dict(lid=0,   px=0,  py=0,  pr=7,  bl=(0, 0, 18),   mouth='line',   blush=False, extra='sweat'),
}
C = {
 'tia':    dict(skin='#8D5A3B', shade='#74472D', ink='#2A1A10', hair='#2E1C12', top='#A88BD8', top2='#8C70C4', lips='#5A1420'),
 'ms_hem': dict(skin='#B5805A', shade='#986444', ink='#1E1410', hair='#5B3420', hair2='#7A4A2C', top='#8A1024', top2='#6E0C1C', lips='#C0102C'),
 'mr_markdown': dict(skin='#FF4FA0', shade='#D93A85', ink='#3A0A22', hair=None, top='#C9E33C', top2='#A9C224', lips='#3A0A22'),
 'shopper': dict(skin='#C99372', shade='#AE7A5B', ink='#2A1A10', hair='#3A2418', top='#1F2C4D', top2='#16203A', lips='#8C3A44'),
}
CX, CY, R = 300, 300, 190   # big head
GEO = {  # eye centres, eye size, eye y, mouth position/scale
 'tia': dict(ex=(222,378), ew=62, eh=74, ey=290, mx=300, my=410, ms=1.0),
 'ms_hem': dict(ex=(226,374), ew=58, eh=62, ey=290, mx=300, my=414, ms=0.9),
 'shopper': dict(ex=(222,378), ew=62, eh=74, ey=290, mx=300, my=410, ms=1.0),
 'mr_markdown': dict(ex=(256,344), ew=40, eh=48, ey=250, mx=300, my=380, ms=1.0),
}

def eye(cx, cy, e, c, side, w=62, h=74):
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{h}" fill="#FFFFFF" stroke="{c["ink"]}" stroke-width="5"/>'
    px, py = cx + e['px'], cy + e['py']
    s += f'<circle cx="{px}" cy="{py}" r="{(e["pr"]+9)*w/62:.0f}" fill="#4A2C1A"/><circle cx="{px}" cy="{py}" r="{e["pr"]*w/62:.0f}" fill="#120A06"/><circle cx="{px+6}" cy="{py-8}" r="5" fill="#fff"/>'
    if e['lid'] > 0:   # eyelid: skin shape from the top, clipped to the eye
        lh = 2*h*e['lid']
        cid = f'clip{side}'
        s += f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{h}"/></clipPath>'
        s += f'<g clip-path="url(#{cid})"><rect x="{cx-w-5}" y="{cy-h-5}" width="{2*w+10}" height="{lh+5}" fill="{c["skin"]}"/><line x1="{cx-w}" y1="{cy-h+lh}" x2="{cx+w}" y2="{cy-h+lh}" stroke="{c["ink"]}" stroke-width="6"/></g>'
        s = s.replace(f'<ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{h}" fill="#FFFFFF" stroke="{c["ink"]}" stroke-width="5"/>', '', 1)
        s = f'<clipPath id="w{cid}"><rect x="{cx-w-8}" y="{cy-h+lh}" width="{2*w+16}" height="{2*h+8}"/></clipPath><ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{h}" fill="#FFFFFF" clip-path="url(#w{cid})"/>' + s
        s += f'<clipPath id="o{cid}"><rect x="{cx-w-8}" y="{cy-h+lh}" width="{2*w+16}" height="{2*h+8}"/></clipPath><ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{h}" fill="none" stroke="{c["ink"]}" stroke-width="5" clip-path="url(#o{cid})"/>'
    return s

def brow(cx, cy, ang, lift, c, thick=14, off=100, half=48):
    y = cy - off - lift
    dx = half*math.cos(math.radians(ang)); dy = half*math.sin(math.radians(ang))
    return f'<line x1="{cx-dx:.0f}" y1="{y-dy:.0f}" x2="{cx+dx:.0f}" y2="{y+dy:.0f}" stroke="{c["ink"]}" stroke-width="{thick}" stroke-linecap="round"/>'

def mouth(kind, c, x=300, y=410):
    k = c['ink']
    if kind == 'flat':  return f'<path d="M{x-34},{y} Q{x},{y+8} {x+34},{y}" stroke="{k}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    if kind == 'smile': return f'<path d="M{x-52},{y-8} Q{x},{y+52} {x+52},{y-8} Q{x},{y+14} {x-52},{y-8}Z" fill="#5A1420" stroke="{k}" stroke-width="6"/><path d="M{x-30},{y+18} Q{x},{y+34} {x+30},{y+18}" fill="#E0566E"/>'
    if kind == 'smirk': return f'<path d="M{x-30},{y+6} Q{x+10},{y+14} {x+44},{y-14}" stroke="{k}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    if kind == 'o':     return f'<ellipse cx="{x}" cy="{y+16}" rx="30" ry="40" fill="#5A1420" stroke="{k}" stroke-width="6"/><ellipse cx="{x}" cy="{y+36}" rx="18" ry="12" fill="#E0566E"/>'
    if kind == 'side':  return f'<path d="M{x-36},{y+8} L{x+30},{y-2}" stroke="{k}" stroke-width="8" stroke-linecap="round"/>'
    if kind == 'grit':  return f'<path d="M{x-48},{y+20} Q{x},{y-10} {x+48},{y+20} Z" fill="#fff" stroke="{k}" stroke-width="6"/><path d="M{x-24},{y+2} V{y+18} M{x},{y-2} V{y+16} M{x+24},{y+2} V{y+18}" stroke="{k}" stroke-width="3"/>'
    if kind == 'wavy':  return f'<path d="M{x-40},{y+6} q10,-12 20,0 t20,0 t20,0 t20,0" stroke="{k}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    if kind == 'line':  return f'<path d="M{x-40},{y+6} H{x+40}" stroke="{k}" stroke-width="8" stroke-linecap="round"/>'
    return ''

def teeth(x, y, w, h, n, k):
    return ''.join(f'<path d="M{x-w/2+i*w/n:.0f},{y-h/2:.0f} V{y+h/2:.0f}" stroke="{k}" stroke-width="3"/>' for i in range(1, n))

def mouth_markdown(kind, c, x, y):
    k = c['ink']
    gp = f'M{x-92},{y-22} Q{x-10},{y+74} {x+92},{y-34} Q{x+10},{y+6} {x-92},{y-22}Z'
    grin = f'<clipPath id="grin"><path d="{gp}"/></clipPath><path d="{gp}" fill="#FFFDF6"/>'
    grin += '<g clip-path="url(#grin)">' + ''.join(f'<path d="M{x-90+i*15},{y-40} V{y+60}" stroke="{k}" stroke-width="3"/>' for i in range(13)) + f'<path d="M{x-92},{y+4} Q{x},{y+26} {x+92},{y-12}" stroke="{k}" stroke-width="3" fill="none"/></g>'
    grin += f'<path d="{gp}" fill="none" stroke="{k}" stroke-width="5"/><path d="M{x+92},{y-34} l10,-8 M{x-92},{y-22} l-10,-6" stroke="{k}" stroke-width="5" stroke-linecap="round"/>'
    if kind in ('flat', 'smile', 'smirk', 'side', 'embarrassed', 'wavy'):
        return grin
    if kind == 'o':
        return f'<ellipse cx="{x}" cy="{y+12}" rx="40" ry="44" fill="#3A0A22" stroke="{k}" stroke-width="5"/><path d="M{x-34},{y-12} Q{x},{y-26} {x+34},{y-12} L{x+30},{y} Q{x},{y-10} {x-30},{y}Z" fill="#FFFDF6" stroke="{k}" stroke-width="3"/>' + teeth(x, y-10, 64, 16, 6, k)
    if kind in ('grit', 'line'):
        return f'<rect x="{x-66}" y="{y-14}" width="132" height="34" rx="12" fill="#FFFDF6" stroke="{k}" stroke-width="5"/><path d="M{x-66},{y+3} H{x+66}" stroke="{k}" stroke-width="3"/>' + teeth(x, y+3, 132, 34, 10, k)
    return grin

def mouth_lips(kind, c, x, y):
    L, k = c['lips'], c['ink']
    if kind in ('flat', 'line'):
        return f'<path d="M{x-36},{y} Q{x-16},{y-14} {x},{y-6} Q{x+16},{y-14} {x+36},{y} Q{x},{y+22} {x-36},{y}Z" fill="{L}" stroke="{k}" stroke-width="3"/><path d="M{x-34},{y} Q{x},{y+5} {x+34},{y}" stroke="#5A0614" stroke-width="3" fill="none"/>'
    if kind == 'smile':
        return f'<path d="M{x-50},{y-10} Q{x},{y+48} {x+50},{y-10} Q{x},{y+4} {x-50},{y-10}Z" fill="{L}" stroke="{k}" stroke-width="3"/><path d="M{x-38},{y-2} Q{x},{y+22} {x+38},{y-2} Q{x},{y+8} {x-38},{y-2}Z" fill="#FFFFFF"/>'
    if kind == 'smirk':
        return f'<path d="M{x-30},{y+4} Q{x-10},{y-8} {x+4},{y-2} Q{x+26},{y-16} {x+44},{y-14} Q{x+20},{y+18} {x-30},{y+4}Z" fill="{L}" stroke="{k}" stroke-width="3"/>'
    if kind == 'o':
        return f'<ellipse cx="{x}" cy="{y+12}" rx="28" ry="36" fill="{L}" stroke="{k}" stroke-width="3"/><ellipse cx="{x}" cy="{y+14}" rx="15" ry="22" fill="#3A0610"/>'
    if kind == 'side':
        return f'<path d="M{x-34},{y+8} Q{x},{y-6} {x+30},{y-4} Q{x+4},{y+14} {x-34},{y+8}Z" fill="{L}" stroke="{k}" stroke-width="3"/>'
    if kind == 'grit':
        return f'<path d="M{x-46},{y+16} Q{x},{y-16} {x+46},{y+16} Q{x},{y+30} {x-46},{y+16}Z" fill="{L}" stroke="{k}" stroke-width="3"/><path d="M{x-36},{y+10} Q{x},{y-4} {x+36},{y+10} L{x+30},{y+18} Q{x},{y+10} {x-30},{y+18}Z" fill="#FFFFFF"/>'
    if kind == 'wavy':
        return f'<path d="M{x-36},{y+4} q9,-10 18,0 t18,0 t18,0 t18,0 q-36,16 -72,0Z" fill="{L}" stroke="{k}" stroke-width="3"/>'
    return ''

def extras(kind, c):
    if kind == 'lines': return ''.join(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{c["ink"]}" stroke-width="6" stroke-linecap="round"/>' for x1,y1,x2,y2 in [(90,120,60,90),(80,180,44,170),(510,120,540,90),(520,180,556,170)])
    if kind == 'sweat': return '<path d="M486,170 q22,34 0,50 q-22,-16 0,-50Z" fill="#9FD3F0" stroke="#3E7FA6" stroke-width="3"/>'
    if kind == 'vein':  return f'<path d="M462,140 l14,14 m0,-14 l-14,14 M470,132 v30 M455,147 h30" stroke="#C0182E" stroke-width="6" stroke-linecap="round"/>'
    return ''

def hair_back(name, c):
    if name == 'tia':
        return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["hair"]}"/>' for x,y,r in [(300,110,110),(170,170,90),(430,170,90),(130,280,80),(470,280,80),(150,380,70),(450,380,70),(230,90,70),(370,90,70)])
    if name == 'ms_hem':
        pts = [(300,70,110),(190,100,95),(410,100,95),(110,190,95),(490,190,95),(84,300,90),(516,300,90),(96,410,84),(504,410,84),(130,500,72),(470,500,72),(240,60,80),(360,60,80)]
        return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["hair"]}"/>' for x,y,r in pts) + ''.join(f'<path d="M{x-r*.5:.0f},{y+r*.1:.0f} a{r*.5:.0f},{r*.5:.0f} 0 1 1 {r*.6:.0f},{r*.35:.0f}" stroke="{c["hair2"]}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x,y,r in pts)
    if name == 'shopper':
        return f'<path d="M110,320 Q100,110 300,96 Q500,110 490,320 Q470,430 440,520 L160,520 Q130,430 110,320Z" fill="{c["hair"]}"/>'
    return ''

def hair_front(name, c):
    if name == 'tia':
        return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["hair"]}"/>' for x,y,r in [(222,112,46),(300,98,50),(378,112,46)]) + '<rect x="262" y="40" width="76" height="24" rx="10" fill="#E0A63A"/>'
    if name == 'ms_hem':
        pts = [(178,138,50),(250,110,54),(330,106,56),(410,132,52)]
        return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["hair"]}"/>' for x,y,r in pts) + ''.join(f'<path d="M{x-r*.5:.0f},{y+r*.1:.0f} a{r*.5:.0f},{r*.5:.0f} 0 1 1 {r*.6:.0f},{r*.35:.0f}" stroke="{c["hair2"]}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x,y,r in pts)
    if name == 'shopper':
        return f'<path d="M116,250 Q140,100 300,98 Q460,100 484,250 Q460,170 420,152 Q300,132 180,152 Q140,170 116,250Z" fill="{c["hair"]}"/><g transform="translate(300,92)"><rect x="-120" y="-22" width="100" height="44" rx="20" fill="#111"/><rect x="20" y="-22" width="100" height="44" rx="20" fill="#111"/><rect x="-22" y="-6" width="44" height="10" fill="#111"/></g>'
    return ''

def body(name, c):
    s = f'<path d="M270,470 L270,560 L330,560 L330,470Z" fill="{c["shade"]}"/>' if name != 'mr_markdown' else '<rect x="290" y="470" width="20" height="90" fill="#444"/>'
    s += f'<path d="M150,900 C140,700 190,580 300,560 C410,580 460,700 450,900Z" fill="{c["top"]}"/>'
    if name == 'tia':  s += '<path d="M276,580 C272,640 270,690 274,720 M324,580 C328,640 330,690 326,720" stroke="#F3EBDC" stroke-width="5" fill="none"/>'
    if name == 'ms_hem': s += '<path d="M120,900 C110,720 130,620 220,590 L300,580 L380,590 C470,620 490,720 480,900Z" fill="#8A1024"/><path d="M262,575 L300,700 L338,575Z" fill="#F3EBDC"/><path d="M240,580 L290,720 M360,580 L310,720" stroke="#6E0C1C" stroke-width="8"/>'
    if name == 'mr_markdown': s += '<path d="M262,575 L300,690 L338,575Z" fill="#FFFFFF"/><path d="M292,600 L308,600 L314,700 L300,720 L286,700Z" fill="#FF4FA0"/>'
    if name == 'shopper': s += ''.join(f'<rect x="{x}" y="{y}" width="110" height="130" rx="10" fill="{f}" stroke="#1C1A17" stroke-width="4"/><path d="M{x+30},{y} q25,-40 50,0" stroke="#1C1A17" stroke-width="6" fill="none"/>' for x,y,f in [(40,720,'#8A1024'),(450,700,'#F1D27C'),(470,760,'#3E5B49')])
    return s

def head(name, c):
    if name == 'mr_markdown':
        return (f'<path d="M300,40 L420,150 L420,500 Q420,528 392,528 L208,528 Q180,528 180,500 L180,150 Z" fill="{c["skin"]}" stroke="{c["ink"]}" stroke-width="6"/>'
                f'<circle cx="300" cy="118" r="16" fill="#F3EBDC" stroke="{c["ink"]}" stroke-width="5"/><path d="M300,102 Q282,52 312,8" stroke="#C9A66B" stroke-width="5" fill="none"/>'
                f'<path d="M300,318 C284,308 262,314 252,330 C262,322 276,324 284,330 C290,334 296,330 300,324 C304,330 310,334 316,330 C324,324 338,322 348,330 C338,314 316,308 300,318 Z" fill="{c["ink"]}"/>'
                '<text x="300" y="500" text-anchor="middle" font-family="Manrope, sans-serif" font-weight="800" font-size="22" fill="#E6FF3B" letter-spacing="2">ENDS TONIGHT</text>')
    if name == 'ms_hem':   # snatched: high cheekbones, narrow V jaw
        return (f'<path d="M300,104 C398,104 470,170 470,276 C470,330 452,368 420,412 C384,462 340,500 300,504 C260,500 216,462 180,412 C148,368 130,330 130,276 C130,170 202,104 300,104Z" fill="{c["skin"]}" stroke="{c["ink"]}" stroke-width="6"/>'
                f'<path d="M156,360 Q196,392 222,382 M444,360 Q404,392 378,382" stroke="{c["shade"]}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>')
    return f'<ellipse cx="{CX}" cy="{CY}" rx="{R}" ry="{R*1.0:.0f}" fill="{c["skin"]}" stroke="{c["ink"]}" stroke-width="6"/>'

def earrings(name, c):
    if name == 'tia': return '<circle cx="118" cy="350" r="16" fill="none" stroke="#E0A63A" stroke-width="6"/><circle cx="482" cy="350" r="16" fill="none" stroke="#E0A63A" stroke-width="6"/>'
    if name == 'ms_hem': return '<path d="M114,340 l-14,40 l14,26 l14,-26Z M486,340 l-14,40 l14,26 l14,-26Z" fill="#E0A63A"/>'
    return ''

def make(name, ex):
    c, e = C[name], E[ex]
    g = GEO[name]; ey = g['ey']
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 900" id="{name}_{ex}">']
    s.append(body(name, c)); s.append(hair_back(name, c)); s.append(head(name, c)); s.append(earrings(name, c))
    (xl, xr), ew, eh = g['ex'], g['ew'], g['eh']
    s.append(eye(xl, ey, e, c, 'L', ew, eh) + eye(xr, ey, e, c, 'R', ew, eh))
    if name == 'ms_hem':   # winged liner + lashes
        top = ey - eh + 2*eh*e['lid']
        for x0, sgn in ((xl, -1), (xr, 1)):
            s.append(f'<path d="M{x0-ew},{top+eh*0.4:.0f} Q{x0},{top-6:.0f} {x0+ew},{top+eh*0.4:.0f} L{x0+sgn*(ew+26)},{top-10:.0f}" stroke="#120A06" stroke-width="9" fill="none" stroke-linejoin="round"/>')
            s.append(''.join(f'<path d="M{x0+dx},{top+2+abs(dx)/6:.0f} l{sgn*4+dx/6:.0f},-20" stroke="#120A06" stroke-width="5" stroke-linecap="round"/>' for dx in (-30,-12,8,26)))
    thick = 18 if name == 'ms_hem' else 14
    l, r, lift = e['bl']
    if e['blush']: s.append('<ellipse cx="160" cy="380" rx="34" ry="18" fill="#E0566E" opacity=".45"/><ellipse cx="440" cy="380" rx="34" ry="18" fill="#E0566E" opacity=".45"/>')
    if name == 'ms_hem': s.append('<circle cx="350" cy="430" r="7" fill="#1E1410"/>')
    m = mouth_markdown if name == 'mr_markdown' else mouth_lips if name == 'ms_hem' else (lambda k, c, x, y: mouth(k, c, x, y))
    mm = m(e['mouth'], c, g['mx'], g['my'])
    if name == 'ms_hem': mm = f'<g transform="translate({g["mx"]},{g["my"]}) scale(1.35) translate({-g["mx"]},{-g["my"]})">{mm}</g>'
    s.append(mm)
    off, half = (78, 34) if name == 'mr_markdown' else (96 if name == 'ms_hem' else 100, 48)
    s.append(hair_front(name, c)); s.append(brow(xl, ey, l, lift, c, thick, off, half) + brow(xr, ey, r, lift, c, thick, off, half)); s.append(extras(e['extra'], c))
    s.append('</svg>')
    return ''.join(s)

if __name__ == '__main__':
    for n in C:
        for ex in EXPR:
            open(os.path.join(OUT, f'{n}_{ex}.svg'), 'w').write(make(n, ex))
    print('ok', len(C) * len(EXPR))
