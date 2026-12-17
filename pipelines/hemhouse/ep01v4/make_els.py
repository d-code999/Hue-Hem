"""Writes els.html (captions for every script line + props) and renders each element to build/el/*.png."""
import re, html, sys, subprocess, os
sys.path.insert(0, '.'); from script import L
src = open('../ep01v3/els.html').read()
head = src.split('<body>')[0] + '<body>\n'
blocks = ['<div class="w">' + b.strip() for b in src.split('<body>')[1].split('</body>')[0].split('<div class="w">') if b.strip()]
keep = [b for b in blocks if 'data-out="cap_' not in b and not any(k in b for k in ('data-out="ph_top"', 'data-out="selfie"'))]
WHO = {'HEM': 'MS. HEM', 'TIA': 'TIA', 'PIN': 'PINNY', 'MM': 'MR. MARKDOWN'}
def cap_text(t):
    t = t.replace('four thousand rupees', '₹4,000').replace('Twenty rupees', '₹20').replace('twenty rupees', '₹20').replace('seventy percent', '70%').replace('Seventy percent', '70%')
    return html.escape(t).replace('...', '…')
caps = []
os.makedirs('build/el', exist_ok=True)
for f in os.listdir('build/el'):
    if f.endswith('.split'): os.remove('build/el/'+f)
for lid, sp, txt, *_ in L:
    who = f'<span class="who">{WHO[sp]}</span>' if sp in WHO else ''
    caps.append(f'<div class="w"><div class="cap {sp}" data-out="cap_{lid}">{who}{cap_text(txt)}</div></div>')
    if len(txt) > 78:   # long line: two halves, split at the sentence end nearest the middle (shown in turn, timed by length)
        cuts = [m.end() for m in re.finditer(r'[.?!]+\s', txt)]
        if cuts:
            c = min(cuts, key=lambda k: abs(k-len(txt)/2)); a, b = txt[:c].strip(), txt[c:].strip()
            open(f'build/el/cap_{lid}.split', 'w').write(str(round(len(a)/len(txt), 3)))
            caps.append(f'<div class="w"><div class="cap {sp}" data-out="cap_{lid}_a">{who}{cap_text(a)}</div></div>')
            caps.append(f'<div class="w"><div class="cap {sp}" data-out="cap_{lid}_b">{who}{cap_text(b)}</div></div>')
Q = lambda n, q: f'''<div class="w"><div data-out="q{n}" style="width:900px;background:#3E5B49;border:4px solid #F1D27C;border-radius:18px;padding:22px 34px;text-align:center;box-shadow:0 14px 34px rgba(0,0,0,.35)"><div style="font:800 26px Man;letter-spacing:.3em;color:#F1D27C">QUESTION {n} OF 3</div><div style="font:800 62px/1.08 Brico;color:#F3EBDC;margin-top:8px">{q}</div></div></div>'''
props = [Q(1, 'What is cost per wear?'), Q(2, 'One black blazer. How many outfits?'), Q(3, '“70% OFF.” What do you do?'),
 '<div class="w"><div data-out="wrong" style="padding:50px 30px"><div style="font:800 120px/1 Brico;color:#8A1024;border:10px solid #8A1024;border-radius:18px;padding:10px 36px;transform:rotate(-10deg);background:rgba(248,243,234,.9);letter-spacing:.04em">✗ WRONG</div></div></div>',
 '<div class="w"><div data-out="score" style="text-align:center;background:#8A1024;color:#F3EBDC;border-radius:24px;padding:24px 60px;box-shadow:0 14px 34px rgba(0,0,0,.35)"><div style="font:800 30px Man;letter-spacing:.3em;color:#F1D27C">TIA’S SCORE</div><div style="font:800 220px/1 Brico;letter-spacing:-.04em">0/3</div></div></div>',
 '<div class="w"><div data-out="outfits" style="background:#F8F3EA;border:4px solid #2A3F33;border-radius:18px;padding:18px 36px;text-align:center;box-shadow:0 14px 34px rgba(0,0,0,.3)"><svg width="200" height="190" viewBox="0 0 200 190"><path d="M60,20 L100,45 L140,20 L180,50 L165,185 L35,185 L20,50 Z" fill="#1E1E1E"/><path d="M100,45 L85,120 L100,185 L115,120 Z" fill="#F3EBDC"/><path d="M60,20 L100,45 L80,90 Z M140,20 L100,45 L120,90 Z" fill="#3A3A3A"/></svg><div style="font:800 110px/1 Brico;color:#2A3F33">×10</div><div style="font:800 30px Man;letter-spacing:.2em;color:#8A1024">OUTFITS, AT LEAST</div></div></div>',
 '<div class="w"><div data-out="cpw" style="background:#2A3F33;color:#F3EBDC;border-radius:16px;padding:18px 36px;text-align:center;box-shadow:0 14px 34px rgba(0,0,0,.35)"><div style="font:800 26px Man;letter-spacing:.3em;color:#F1D27C">COST PER WEAR</div><div style="font:italic 400 64px IS">price ÷ times worn</div></div></div>']
body = '\n'.join(caps + keep + props).replace('Holds pins. And secrets.', 'Holds pins. And all the gossip.')
open('els.html', 'w').write(head + body + '\n</body></html>\n')
os.makedirs('build/el', exist_ok=True)
npm = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
subprocess.run(['node', '../lib/render_els.js', os.path.abspath('els.html'), os.path.abspath('build/el')], check=True, env={**os.environ, 'NODE_PATH': npm})
print('rendered', body.count('data-out'))
