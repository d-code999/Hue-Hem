"""Hem House character expression system.
Takes the brand SVGs in brand/characters/ and produces posed variants:
pose(char, expr, mouth) -> SVG text. mouth: 0 = the expression's rest mouth, 1/2 = talking (small/big), 3 = talking round (o/u sounds)."""
import re, os
CH = os.path.join(os.path.dirname(__file__), '../../../brand/characters')
SRC = {'HEM': 'ms_hem.svg', 'TIA': 'tia.svg', 'PIN': 'pinny_v2.svg', 'MM': 'mr_markdown.svg'}
# geometry in each SVG's local coordinates
G = {
 'HEM': dict(eye={'L': (262, 222), 'R': (338, 222)}, brow={'L': (262, 180), 'R': (340, 164)}, m=(300, 302, 64),
             lip='url(#lip)', inner='#3A0A12', teeth='#FBF5EA', tongue='#C24A5A', lidmark='id="lid_'),
 'TIA': dict(eye={'L': (262, 262), 'R': (338, 262)}, brow={'L': (263, 222), 'R': (337, 218)}, m=(302, 338, 58),
             lip='#9E4B52', inner='#4A1018', teeth='#FFFBF3', tongue='#D0566A', lidmark=None),
 'PIN': dict(eye={'L': (200, 335), 'R': (300, 335)}, brow={'L': (199, 256), 'R': (302, 244)}, m=(250, 414, 96),
             lip='#5A0816', inner='#2A050B', teeth='#FBF5EA', tongue='#E0566C', lidmark='fill="#A3152D"'),
 'MM':  dict(eye={'L': (261, 226), 'R': (339, 226)}, brow={'L': (263, 193), 'R': (340, 184)}, m=(303, 326, 0),
             lidmark='fill="#B30F5E"'),
}
# expression presets: eyes(mode, pupil dx, dy), brows (dy, rot) per side, mouth rest shape, pins (Pinny)
E = {
 'HEM': {
  'bored':   dict(eyes=('lid', 0, 2),  bL=(3, 0),    bR=(3, 0),     m='pout'),
  'brow':    dict(eyes=('lid', 0, 0),  bL=(4, 4),    bR=(-20, -10), m='smirk'),
  'smirk':   dict(eyes=('lid', 2, 0),  bL=(0, 0),    bR=(-8, -4),   m='smirk'),
  'stare':   dict(eyes=('n', 0, 0),    bL=(8, 10),   bR=(8, -10),   m='flat'),
  'alarm':   dict(eyes=('wide', 0, 0), bL=(10, 14),  bR=(10, -14),  m='flat'),
  'almost':  dict(eyes=('lid', 0, 0),  bL=(-6, 0),   bR=(-6, 0),    m='smile'),
  'eyeroll': dict(eyes=('n', 0, -10),  bL=(-8, 0),   bR=(-8, 0),    m='flat'),
  'look':    dict(eyes=('n', -8, 4),   bL=(-4, 0),   bR=(-12, -6),  m='pout'),
 },
 'TIA': {
  'excited': dict(eyes=('wide', 0, 0), bL=(-12, 0),  bR=(-12, 0),   m='grin'),
  'gasp':    dict(eyes=('wide2', 0, 0), bL=(-22, 0), bR=(-22, 0),   m='O'),
  'think':   dict(eyes=('n', -7, -7),  bL=(-12, -8), bR=(0, 0),     m='oo'),
  'plead':   dict(eyes=('wide', 0, -2), bL=(-8, -14), bR=(-8, 14),  m='smile'),
  'guilty':  dict(eyes=('n', 9, 1),    bL=(-6, -12), bR=(-6, 12),   m='grimace'),
  'panic':   dict(eyes=('wide2', 0, 0), bL=(-16, -14), bR=(-16, 14), m='O'),
  'pout':    dict(eyes=('n', 0, 0),    bL=(-4, -12), bR=(-4, 12),   m='frown'),
  'proud':   dict(eyes=('happy', 0, 0), bL=(-10, 0), bR=(-10, 0),   m='grin'),
  'side':    dict(eyes=('n', 9, 3),    bL=(0, 0),    bR=(-4, 0),    m='smile'),
 },
 'PIN': {
  'cheeky':  dict(eyes=('n', 4, 0),    bL=(2, 4),    bR=(-14, -10), m='grin', pins='up'),
  'excited': dict(eyes=('wide', 0, 0), bL=(-14, 0),  bR=(-14, 0),   m='grin', pins='bristle'),
  'deadpan': dict(eyes=('lid2', 0, 0), bL=(6, 0),    bR=(6, 0),     m='flat', pins='droop'),
  'innocent':dict(eyes=('happy', 0, 0), bL=(-10, 0), bR=(-10, 0),   m='smile', pins='up'),
  'shock':   dict(eyes=('wide', 0, 0), bL=(-18, 0),  bR=(-18, 0),   m='O', pins='bristle'),
 },
 'MM': {
  'smug':    dict(eyes=('n', 0, 0),    bL=(0, 0),    bR=(-10, -6),  m='orig'),
  'sneer':   dict(eyes=('lid2', 6, 0), bL=(6, 8),    bR=(-14, -8),  m='orig'),
 },
}
def _mouth(ch, shape, k=0):
    g = G[ch]; cx, cy, w = g['m']; l, r = cx-w/2, cx+w/2; L, I, T, TG = g['lip'], g['inner'], g['teeth'], g['tongue']
    sw = 4 if ch != 'PIN' else 5
    if shape == 'talk':
        h = w*[0, .16, .3, .26][k]; rx = w*[0, .44, .46, .3][k]
        s = f'<ellipse cx="{cx}" cy="{cy+h/2}" rx="{rx}" ry="{h/2+5}" fill="{L}"/>'
        s += f'<ellipse cx="{cx}" cy="{cy+h/2}" rx="{rx*.78}" ry="{h/2}" fill="{I}"/>'
        if k != 3: s += f'<path d="M{cx-rx*.62},{cy+1} Q{cx},{cy+h*.28} {cx+rx*.62},{cy+1} Q{cx},{cy-3} {cx-rx*.62},{cy+1} Z" fill="{T}"/>'
        s += f'<ellipse cx="{cx}" cy="{cy+h*.82}" rx="{rx*.4}" ry="{max(2,h*.16)}" fill="{TG}"/>'
        return s
    if shape == 'grin':
        return (f'<path d="M{l},{cy-2} C{l+6},{cy+w*.62} {r-6},{cy+w*.62} {r},{cy-2} C{cx+w*.2},{cy+4} {cx-w*.2},{cy+4} {l},{cy-2} Z" fill="{I}" stroke="{L}" stroke-width="{sw}" stroke-linejoin="round"/>'
                f'<path d="M{l+5},{cy+1} C{cx-w*.2},{cy+7} {cx+w*.2},{cy+7} {r-5},{cy+1} L{r-9},{cy+10} C{cx+w*.2},{cy+15} {cx-w*.2},{cy+15} {l+9},{cy+10} Z" fill="{T}"/>'
                f'<ellipse cx="{cx}" cy="{cy+w*.36}" rx="{w*.18}" ry="{w*.07}" fill="{TG}"/>'
                f'<path d="M{l-4},{cy-6} Q{l-8},{cy} {l-2},{cy+6} M{r+4},{cy-6} Q{r+8},{cy} {r+2},{cy+6}" stroke="{L}" stroke-width="2.5" fill="none" stroke-linecap="round" opacity=".7"/>')
    if shape == 'smile':
        return f'<path d="M{l+4},{cy} Q{cx},{cy+w*.42} {r-4},{cy} Q{cx},{cy+w*.18} {l+4},{cy} Z" fill="{L}" stroke="{L}" stroke-width="3" stroke-linejoin="round"/>'
    if shape == 'smirk':
        return (f'<path d="M{l+6},{cy+4} Q{cx},{cy+w*.26} {r},{cy-8} Q{cx+4},{cy+w*.06} {l+6},{cy+4} Z" fill="{L}" stroke="{L}" stroke-width="3" stroke-linejoin="round"/>'
                f'<path d="M{r+2},{cy-10} q5,-2 7,-7" stroke="#6B3A2A" stroke-width="2.5" fill="none" stroke-linecap="round"/>')
    if shape == 'flat':
        return f'<path d="M{l+6},{cy+3} Q{cx},{cy+7} {r-6},{cy+3} Q{cx},{cy+12} {l+6},{cy+3} Z" fill="{L}" stroke="{L}" stroke-width="3" stroke-linejoin="round"/>'
    if shape == 'frown':
        return f'<path d="M{l+6},{cy+12} Q{cx},{cy-6} {r-6},{cy+12} Q{cx},{cy+2} {l+6},{cy+12} Z" fill="{L}" stroke="{L}" stroke-width="3.5" stroke-linejoin="round"/>'
    if shape == 'grimace':
        return (f'<path d="M{l+2},{cy+4} L{r-2},{cy+2} L{r-4},{cy+16} L{l+4},{cy+16} Z" fill="{T}" stroke="{L}" stroke-width="{sw}" stroke-linejoin="round"/>'
                f'<path d="M{l+6},{cy+10} L{r-6},{cy+9} M{cx-w*.18},{cy+4} v12 M{cx},{cy+3} v13 M{cx+w*.18},{cy+3} v13" stroke="#B9A99A" stroke-width="1.5"/>')
    if shape in ('O', 'oo'):
        f = 1 if shape == 'O' else .55
        return (f'<ellipse cx="{cx}" cy="{cy+w*.2*f}" rx="{w*.24*f}" ry="{w*.32*f}" fill="{L}"/>'
                f'<ellipse cx="{cx}" cy="{cy+w*.2*f}" rx="{w*.17*f}" ry="{w*.25*f}" fill="{I}"/>'
                f'<ellipse cx="{cx}" cy="{cy+w*.36*f}" rx="{w*.09*f}" ry="{w*.06*f}" fill="{TG}"/>')
    return None  # pout / orig: keep the drawn mouth
def _eyes(ch, svg, mode, dx, dy):
    g = G[ch]
    def fix(m):
        side = m.group(1)[-3] if False else ('L' if 'eye_L' in m.group(1) else 'R')
        cx, cy = g['eye'][side]; body = m.group(2)
        body = re.sub(r'(<circle[^>]*/>)', lambda c: f'<g transform="translate({dx},{dy})">{c.group(1)}</g>', body)
        lm = g.get('lidmark')
        if mode in ('wide', 'wide2') and lm:
            body = re.sub(r'<path[^>]*' + re.escape(lm) + r'[^>]*/>', '', body)
        if mode in ('lid', 'lid2') and lm:
            d = 5 if mode == 'lid' else 11
            body = re.sub(r'(<path[^>]*' + re.escape(lm) + r'[^>]*/>)', lambda c: f'<g transform="translate(0,{d})">{c.group(1)}</g>', body)
        if mode == 'lid2' and not lm:
            body += f'<rect x="{cx-40}" y="{cy-40}" width="80" height="34" fill="none"/>'
        sc = {'wide': 1.16, 'wide2': 1.3}.get(mode, 1)
        tr = f'translate({cx},{cy}) scale({sc}) translate({-cx},{-cy})'
        if mode in ('closed', 'happy'):
            # draw a lash line instead of the eye
            arc = f'M{cx-28},{cy} Q{cx},{cy-22 if mode=="happy" else cy+12} {cx+28},{cy}' if mode == 'happy' else f'M{cx-28},{cy} Q{cx},{cy+12} {cx+28},{cy}'
            return m.group(1) + f'<path d="{arc}" stroke="#1A0F0A" stroke-width="6" fill="none" stroke-linecap="round"/>' + '</g>'
        return m.group(1) + f'<g transform="{tr}">{body}</g></g>'
    return re.sub(r'(<g id="eye_[LR]"[^>]*>)(.*?)</g>', fix, svg, flags=re.S)
def pose(ch, expr, mouth=0, blink=False):
    svg = open(os.path.join(CH, SRC[ch])).read(); P = E[ch][expr]; g = G[ch]
    mode, dx, dy = P['eyes']
    svg = _eyes(ch, svg, 'closed' if blink else mode, dx, dy)
    for s in 'LR':
        bdy, rot = P['b'+s]; bdy, rot = bdy*1.45, rot*1.35; bx, by = g['brow'][s]
        svg = svg.replace(f'id="brow_{s}"', f'id="brow_{s}" transform="translate(0,{bdy}) rotate({rot} {bx} {by})"', 1)
    shape = 'talk' if mouth else P['m']
    if ch == 'MM':
        k = [1, 1.35, 1.7, 1.5][mouth]; cx, cy, _ = g['m']
        svg = svg.replace('<g id="mouth">', f'<g id="mouth" transform="translate({cx},{cy}) scale(1,{k}) translate({-cx},{-cy})">', 1)
    else:
        new = _mouth(ch, shape, mouth)
        if new is not None:
            svg = re.sub(r'<g id="mouth"[^>]*>.*?</g>', f'<g id="mouth">{new}</g>', svg, count=1, flags=re.S)
    if ch in ('HEM', 'TIA'):
        svg = re.sub(r'(id="brow_[LR]"[^>]*?)stroke-width="[\d.]+"', lambda m: m.group(1)+'stroke-width="'+('6' if ch=='HEM' else '7.5')+'"', svg)
    if ch == 'PIN':
        pt = {'up': 'translate(250,240) scale(1,1.08) translate(-250,-240)', 'bristle': 'translate(250,240) scale(1.12,1.22) translate(-250,-240)',
              'droop': 'translate(250,240) scale(1.25,.55) translate(-250,-240)'}[P.get('pins', 'up')]
        svg = svg.replace('<g id="pins" ', f'<g id="pins" transform="{pt}" ', 1)
    return svg
