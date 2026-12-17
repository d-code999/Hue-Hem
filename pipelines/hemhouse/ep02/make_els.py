"""Writes els.html (captions for every script line + props) and renders each element to build/el/*.png."""
import re, html, sys, subprocess, os
sys.path.insert(0, '.'); from script import L
src = open('../ep01v4/els.html').read()
head = src.split('<body>')[0] + '<body>\n'
blocks = ['<div class="w">' + b.strip() for b in src.split('<body>')[1].split('</body>')[0].split('<div class="w">') if b.strip()]
keep = [b for b in blocks if 'data-out="cap_' not in b and not any(k in b for k in ('data-out="ph_top"', 'data-out="selfie"'))]
WHO = {'HEM': 'MS. HEM', 'TIA': 'TIA', 'PIN': 'PINNY', 'MM': 'MR. MARKDOWN'}
def cap_text(t):
    t = t.replace('two thousand nine hundred and ninety-nine', '₹2,999').replace('eight ninety-nine', '₹899').replace('nineteen fifteen', '1915').replace('twenty nineteen', '2019').replace('four thousand rupees', '₹4,000').replace('Twenty rupees', '₹20').replace('twenty rupees', '₹20').replace('seventy percent', '70%').replace('Seventy percent', '70%')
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

TRAPS = ['The fake “was” price', 'False urgency', 'Basket sneaking', 'Drip pricing', 'Confirm shaming']
FIXES = ['Ignore the %. Judge the final price. Check 2 other sites.', 'Close the app. Decide tomorrow.', 'Read the cart, line by line.', 'Compare the final checkout price.', 'Click no. Feel nothing.']
props = []
for k, (t, f) in enumerate(zip(TRAPS, FIXES), 1):
    props.append(f'<div class="w"><div data-out="trap{k}" style="width:900px;background:#2A3F33;border:4px solid #FF2E93;border-radius:18px;padding:20px 34px;text-align:center;box-shadow:0 14px 34px rgba(0,0,0,.35)"><div style="font:800 26px Man;letter-spacing:.3em;color:#FF2E93">TRAP {k} OF 5</div><div style="font:800 70px/1.05 Brico;color:#F3EBDC;margin-top:6px">{t}</div></div></div>')
    props.append(f'<div class="w"><div data-out="fix{k}" style="width:880px;background:#F8F3EA;border:4px solid #3E5B49;border-left:22px solid #3E5B49;border-radius:16px;padding:16px 30px;box-shadow:0 14px 34px rgba(0,0,0,.3)"><div style="font:800 24px Man;letter-spacing:.3em;color:#3E5B49">✓ THE FIX</div><div style="font:800 50px/1.1 Brico;color:#2A3F33;margin-top:4px">{f}</div></div></div>')
PH = lambda name, inner: f'<div class="w"><div data-out="{name}" style="width:470px;height:820px;background:#1C1A17;border-radius:60px;padding:18px;box-shadow:0 24px 60px rgba(0,0,0,.45)"><div style="background:#FBF8F2;height:100%;border-radius:44px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;padding:0 30px;box-sizing:border-box;font-family:Brico;color:#2A3F33;text-align:center">{inner}</div></div></div>'
TOP = '<svg width="200" height="200" viewBox="0 0 220 220"><path d="M60,40 L90,30 Q110,50 130,30 L160,40 L150,90 L170,200 L50,200 L70,90 Z" fill="#C0C6CF"/><g fill="#fff"><circle cx="80" cy="80" r="6"/><circle cx="120" cy="110" r="6"/><circle cx="95" cy="150" r="6"/><circle cx="135" cy="170" r="6"/><circle cx="75" cy="180" r="6"/></g></svg>'
BADGE = '<div style="background:#FF2E93;color:#E6FF3B;font:800 44px Brico;padding:6px 22px;border-radius:12px">70% OFF</div>'
props += [
 PH('ph_sale', f'{BADGE}<div style="font:800 54px/1 Brico">MEGA SALE</div><div style="font:800 30px Man;color:#8A1024">ENDS IN 00:10:00</div><div style="font:800 26px Man;opacity:.7">Everything must go!</div>'),
 PH('ph_was', f'{TOP}<div style="font:800 38px Brico">Sparkly party top</div><div style="font:800 52px Brico;color:#9AA0A6;text-decoration:line-through;text-decoration-thickness:6px;text-decoration-color:#8A1024">₹2,999</div><div style="font:800 96px/1 Brico;color:#8A1024">₹899</div>{BADGE}'),
 PH('ph_urgent', f'{TOP}<div style="background:#8A1024;color:#fff;font:800 40px Brico;padding:10px 24px;border-radius:12px">ONLY 2 LEFT!</div><div style="font:800 34px Man;color:#8A1024">⏱ 00:09:59</div><div style="font:800 26px Man;opacity:.7">47 people are viewing this</div>'),
 PH('ph_cart', '<div style="font:800 44px Brico">Your cart</div>' + ''.join(f'<div style="width:100%;display:flex;justify-content:space-between;font:800 30px Man;padding:12px 14px;border-radius:10px;{st}"><span>{a}</span><span>{b}</span></div>' for a, b, st in [('Party top', '₹899', 'background:#EEE7DA'), ('+ Protection plan', '₹149', 'background:#FFD9E9;color:#8A1024;border:3px dashed #FF2E93'), ('+ Gift wrap', '₹49', 'background:#FFD9E9;color:#8A1024;border:3px dashed #FF2E93')]) + '<div style="font:800 24px Man;color:#FF2E93">added for you ♥</div>'),
 PH('ph_fees', '<div style="font:800 44px Brico">Checkout</div>' + ''.join(f'<div style="width:100%;display:flex;justify-content:space-between;font:800 30px Man;padding:8px 14px;{st}"><span>{a}</span><span>{b}</span></div>' for a, b, st in [('Item', '₹899', ''), ('Platform fee', '+ ₹19', 'color:#8A1024'), ('Handling fee', '+ ₹49', 'color:#8A1024'), ('Convenience fee', '+ ₹39', 'color:#8A1024'), ('TOTAL', '₹1,006', 'border-top:3px solid #2A3F33;font-size:38px')])),
 PH('ph_shame', '<div style="font:800 46px/1.05 Brico">Wait! Don’t miss out!</div><div style="background:#3E5B49;color:#F3EBDC;font:800 34px Man;padding:22px 30px;border-radius:40px">YES, SAVE ME MONEY</div><div style="font:600 26px Man;opacity:.6;text-decoration:underline">No thanks, I hate saving money</div>'),
 '<div class="w"><div data-out="src_jmr" style="background:rgba(42,63,51,.92);color:#F3EBDC;font:700 26px Man;padding:12px 22px;border-radius:10px">Source: Journal of Marketing Research, 2021</div></div>',
 '<div class="w"><div data-out="src_ccpa" style="background:rgba(42,63,51,.92);color:#F3EBDC;font:700 26px Man;padding:12px 22px;border-radius:10px;text-align:center">India’s CCPA Guidelines on Dark Patterns, 2023 · 13 dark patterns</div></div>',
 '<div class="w"><div data-out="helpline" style="width:860px;background:#8A1024;color:#F3EBDC;border:5px solid #F1D27C;border-radius:22px;padding:22px 30px;text-align:center;box-shadow:0 14px 34px rgba(0,0,0,.35)"><div style="font:800 26px Man;letter-spacing:.3em;color:#F1D27C">TRICKED BY A SITE?</div><div style="font:800 110px/1 Brico">Call 1915</div><div style="font:800 34px Man;margin-top:6px">WhatsApp 88000 01915 · National Consumer Helpline</div></div></div>',
 '<div class="w"><div data-out="savecard" style="width:900px;background:#F8F3EA;border:5px solid #2A3F33;border-radius:26px;padding:30px 40px;box-shadow:0 18px 44px rgba(0,0,0,.35)"><div style="font:800 26px Man;letter-spacing:.3em;color:#8A1024">SAVE THIS · BEFORE YOU PAY</div><div style="font:800 76px/1 Brico;color:#2A3F33;margin:8px 0 16px">5 sale checks</div>' + ''.join(f'<div style="font:800 38px/1.25 Man;color:#2A3F33;padding:6px 0;border-top:2px solid #D9CBB2"><span style="color:#3E5B49">✓</span> {x}</div>' for x in ['Judge the final price, not the %', 'Check 2 other sites', 'Timer? Close the app. Decide tomorrow', 'Read the cart, line by line', 'Compare the final checkout price', 'Guilt button? Click no']) + '<div style="font:800 30px Man;color:#8A1024;margin-top:14px">Tricked? Call 1915 · WhatsApp 88000 01915</div></div></div>',
 '<div class="w"><div data-out="endcard" style="width:1080px;height:1920px;background:#EFE6D6;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;text-align:center"><div style="font:800 30px Man;letter-spacing:.3em;color:#8A1024">NEXT TIME ON THE HEM HOUSE</div><div style="font:800 150px/.9 Brico;color:#2A3F33;letter-spacing:-.04em">Episode 3<br><span style="font:italic 400 140px IS;color:#FF2E93">“Midnight Visitor”</span></div><div style="font:800 54px Brico;color:#3E5B49">Tomorrow · 8 PM</div><div style="background:#8A1024;color:#F3EBDC;font:800 44px Man;padding:22px 46px;border-radius:50px;margin-top:30px">Follow for Episode 3</div><div style="font:700 32px Man;color:#2A3F33;opacity:.8">@hue.hemapp</div></div></div>',
]
keep = [b for b in keep if 'data-out="endcard"' not in b]
body = '\n'.join(caps + keep + props).replace('Holds pins. And secrets.', 'Holds pins. And all the gossip.')
open('els.html', 'w').write(head + body + '\n</body></html>\n')
os.makedirs('build/el', exist_ok=True)
npm = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
subprocess.run(['node', '../lib/render_els.js', os.path.abspath('els.html'), os.path.abspath('build/el')], check=True, env={**os.environ, 'NODE_PATH': npm})
print('rendered', body.count('data-out'))
