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
 'ms_hem': dict(skin='#B5805A', shade='#986444', ink='#1E1410', hair='#15110F', top='#8A1024', top2='#6E0C1C', lips='#B0182E'),
 'mr_markdown': dict(skin='#FF4FA0', shade='#D93A85', ink='#3A0A22', hair=None, top='#C9E33C', top2='#A9C224', lips='#3A0A22'),
 'shopper': dict(skin='#C99372', shade='#AE7A5B', ink='#2A1A10', hair='#3A2418', top='#1F2C4D', top2='#16203A', lips='#8C3A44'),
}
CX, CY, R = 300, 300, 190   # big head

def eye(cx, cy, e, c, side):
    w, h = 62, 74
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{h}" fill="#FFFFFF" stroke="{c["ink"]}" stroke-width="5"/>'
    px, py = cx + e['px'], cy + e['py']
    s += f'<circle cx="{px}" cy="{py}" r="{e["pr"]+9}" fill="#4A2C1A"/><circle cx="{px}" cy="{py}" r="{e["pr"]}" fill="#120A06"/><circle cx="{px+6}" cy="{py-8}" r="5" fill="#fff"/>'
    if e['lid'] > 0:   # eyelid: skin shape from the top, clipped to the eye
        lh = 2*h*e['lid']
        cid = f'clip{side}'
        s += f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{h}"/></clipPath>'
        s += f'<g clip-path="url(#{cid})"><rect x="{cx-w-5}" y="{cy-h-5}" width="{2*w+10}" height="{lh+5}" fill="{c["skin"]}"/><line x1="{cx-w}" y1="{cy-h+lh}" x2="{cx+w}" y2="{cy-h+lh}" stroke="{c["ink"]}" stroke-width="6"/></g>'
        s += f'<ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{h}" fill="none" stroke="{c["ink"]}" stroke-width="5"/>'
    return s

def brow(cx, cy, ang, lift, c, thick=14):
    y = cy - 100 - lift
    dx = 48*math.cos(math.radians(ang)); dy = 48*math.sin(math.radians(ang))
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

def extras(kind, c):
    if kind == 'lines': return ''.join(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{c["ink"]}" stroke-width="6" stroke-linecap="round"/>' for x1,y1,x2,y2 in [(90,120,60,90),(80,180,44,170),(510,120,540,90),(520,180,556,170)])
    if kind == 'sweat': return '<path d="M486,170 q22,34 0,50 q-22,-16 0,-50Z" fill="#9FD3F0" stroke="#3E7FA6" stroke-width="3"/>'
    if kind == 'vein':  return f'<path d="M462,140 l14,14 m0,-14 l-14,14 M470,132 v30 M455,147 h30" stroke="#C0182E" stroke-width="6" stroke-linecap="round"/>'
    return ''

def hair_back(name, c):
    if name == 'tia':
        return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["hair"]}"/>' for x,y,r in [(300,110,110),(170,170,90),(430,170,90),(130,280,80),(470,280,80),(150,380,70),(450,380,70),(230,90,70),(370,90,70)])
    if name == 'ms_hem':
        return f'<path d="M100,300 Q90,110 300,90 Q510,110 500,300 L510,470 Q460,500 420,470 L420,300 Q300,200 180,300 L180,470 Q140,500 90,470 Z" fill="{c["hair"]}"/>'
    if name == 'shopper':
        return f'<path d="M110,320 Q100,110 300,96 Q500,110 490,320 Q470,430 440,520 L160,520 Q130,430 110,320Z" fill="{c["hair"]}"/>'
    return ''

def hair_front(name, c):
    if name == 'tia':
        return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["hair"]}"/>' for x,y,r in [(222,112,46),(300,98,50),(378,112,46)]) + '<rect x="262" y="40" width="76" height="24" rx="10" fill="#E0A63A"/>'
    if name == 'ms_hem':
        return f'<path d="M114,250 Q130,100 300,96 Q470,100 486,250 Q470,170 420,150 Q300,128 180,150 Q130,170 114,250Z" fill="{c["hair"]}"/><path d="M300,98 Q328,126 316,146" stroke="#B9BEC4" stroke-width="18" fill="none" stroke-linecap="round"/>'
    if name == 'shopper':
        return f'<path d="M116,250 Q140,100 300,98 Q460,100 484,250 Q460,170 420,152 Q300,132 180,152 Q140,170 116,250Z" fill="{c["hair"]}"/><g transform="translate(300,92)"><rect x="-120" y="-22" width="100" height="44" rx="20" fill="#111"/><rect x="20" y="-22" width="100" height="44" rx="20" fill="#111"/><rect x="-22" y="-6" width="44" height="10" fill="#111"/></g>'
    return ''

def body(name, c):
    s = f'<path d="M270,470 L270,560 L330,560 L330,470Z" fill="{c["shade"]}"/>' if name != 'mr_markdown' else '<rect x="290" y="470" width="20" height="90" fill="#444"/>'
    s += f'<path d="M150,900 C140,700 190,580 300,560 C410,580 460,700 450,900Z" fill="{c["top"]}"/>'
    if name == 'tia':  s += '<path d="M276,580 C272,640 270,690 274,720 M324,580 C328,640 330,690 326,720" stroke="#F3EBDC" stroke-width="5" fill="none"/>'
    if name == 'ms_hem': s += '<path d="M262,575 L300,700 L338,575Z" fill="#F3EBDC"/><path d="M240,580 L290,720 M360,580 L310,720" stroke="#6E0C1C" stroke-width="8"/>'
    if name == 'mr_markdown': s += '<path d="M262,575 L300,690 L338,575Z" fill="#FFFFFF"/><path d="M292,600 L308,600 L314,700 L300,720 L286,700Z" fill="#FF4FA0"/>'
    if name == 'shopper': s += ''.join(f'<rect x="{x}" y="{y}" width="110" height="130" rx="10" fill="{f}" stroke="#1C1A17" stroke-width="4"/><path d="M{x+30},{y} q25,-40 50,0" stroke="#1C1A17" stroke-width="6" fill="none"/>' for x,y,f in [(40,720,'#8A1024'),(450,700,'#F1D27C'),(470,760,'#3E5B49')])
    return s

def head(name, c):
    if name == 'mr_markdown':
        return (f'<path d="M110,150 L300,70 L490,150 L490,450 Q490,480 460,480 L140,480 Q110,480 110,450Z" fill="{c["skin"]}" stroke="{c["ink"]}" stroke-width="6"/>'
                f'<circle cx="300" cy="120" r="16" fill="#F3EBDC" stroke="{c["ink"]}" stroke-width="5"/><path d="M300,104 Q280,40 320,10" stroke="#C9A66B" stroke-width="5" fill="none"/>')
    return f'<ellipse cx="{CX}" cy="{CY}" rx="{R}" ry="{R*1.0:.0f}" fill="{c["skin"]}" stroke="{c["ink"]}" stroke-width="6"/>'

def earrings(name, c):
    if name == 'tia': return '<circle cx="118" cy="350" r="16" fill="none" stroke="#E0A63A" stroke-width="6"/><circle cx="482" cy="350" r="16" fill="none" stroke="#E0A63A" stroke-width="6"/>'
    if name == 'ms_hem': return '<path d="M114,340 l-14,40 l14,26 l14,-26Z M486,340 l-14,40 l14,26 l14,-26Z" fill="#E0A63A"/>'
    return ''

def make(name, ex):
    c, e = C[name], E[ex]
    ey = 290
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 900" id="{name}_{ex}">']
    s.append(body(name, c)); s.append(hair_back(name, c)); s.append(head(name, c)); s.append(earrings(name, c))
    s.append(eye(222, ey, e, c, 'L') + eye(378, ey, e, c, 'R'))
    thick = 18 if name == 'ms_hem' else 14
    l, r, lift = e['bl']
    if e['blush']: s.append('<ellipse cx="160" cy="380" rx="34" ry="18" fill="#E0566E" opacity=".45"/><ellipse cx="440" cy="380" rx="34" ry="18" fill="#E0566E" opacity=".45"/>')
    if name == 'ms_hem': s.append('<circle cx="420" cy="420" r="6" fill="#1E1410"/>')
    s.append(mouth(e['mouth'], c))
    s.append(hair_front(name, c)); s.append(brow(222, ey, l, lift, c, thick) + brow(378, ey, r, lift, c, thick)); s.append(extras(e['extra'], c))
    s.append('</svg>')
    return ''.join(s)

if __name__ == '__main__':
    for n in C:
        for ex in EXPR:
            open(os.path.join(OUT, f'{n}_{ex}.svg'), 'w').write(make(n, ex))
    print('ok', len(C) * len(EXPR))
