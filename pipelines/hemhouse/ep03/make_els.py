"""Ep 3 elements: captions, lock-screen phone + notifications, 7 secret cards with sources, save card, endcard."""
import re, html, sys, subprocess, os
sys.path.insert(0, '.'); from script import L
src = open('../ep01v4/els.html').read()
head = src.split('<body>')[0] + '<body>\n'
blocks = ['<div class="w">' + b.strip() for b in src.split('<body>')[1].split('</body>')[0].split('<div class="w">') if b.strip()]
keep = [b for b in blocks if 'data-out="card_' in b]
WHO = {'HEM': 'MS. HEM', 'TIA': 'TIA', 'PIN': 'PINNY', 'MM': 'MR. MARKDOWN'}
REP = [('twenty-eight million pounds', '£28.6 million'), ('seventy percent', '70%'), ('Seventy percent', '70%'), ('one percent', '1%'),
       ('Less than one!', 'Less than 1!'), ('six out of every ten', '6 in 10'), ('Hashtag ad', '#ad')]
def cap_text(t):
    for a, b in REP: t = t.replace(a, b)
    return html.escape(t).replace('...', '…')
caps = []
os.makedirs('build/el', exist_ok=True)
for f in os.listdir('build/el'):
    if f.endswith('.split'): os.remove('build/el/'+f)
for lid, sp, txt, *_ in L:
    who = f'<span class="who">{WHO[sp]}</span>' if sp in WHO else ''
    caps.append(f'<div class="w"><div class="cap {sp}" data-out="cap_{lid}">{who}{cap_text(txt)}</div></div>')
    if len(txt) > 78:
        cuts = [m.end() for m in re.finditer(r'[.?!]+\s', txt)]
        if cuts:
            c = min(cuts, key=lambda k: abs(k-len(txt)/2)); a, b = txt[:c].strip(), txt[c:].strip()
            open(f'build/el/cap_{lid}.split', 'w').write(str(round(len(a)/len(txt), 3)))
            caps.append(f'<div class="w"><div class="cap {sp}" data-out="cap_{lid}_a">{who}{cap_text(a)}</div></div>')
            caps.append(f'<div class="w"><div class="cap {sp}" data-out="cap_{lid}_b">{who}{cap_text(b)}</div></div>')
SECRETS = [
 ('Unsold? Burn it.', 'Burberry destroyed £28.6m of its own stock in one year', 'Burberry Annual Report 2017/18 · it pledged to stop in Sept 2018'),
 ('1 truckload. Every second.', 'A garbage truck of textiles is burned or landfilled every second', 'Ellen MacArthur Foundation, A New Textiles Economy, 2017'),
 ('Under 1% recycled', 'Less than 1% of clothing material becomes new clothing', 'Ellen MacArthur Foundation, A New Textiles Economy, 2017'),
 ('Outlet ≠ leftovers', 'Half of 40 outlet brands checked sold made-for-outlet clothes', "Consumers' Checkbook (US), outlet store investigation"),
 ('59% is polyester', 'Polyester was 59% of all fibre made worldwide in 2024', 'Textile Exchange, Materials Market Report 2025'),
 ('Your wash sheds plastic', '~35% of primary microplastics in oceans come from washing synthetics', 'IUCN, Primary Microplastics in the Oceans, 2017'),
 ('Paid? Must say #ad', 'In India, paid influencer posts must carry a label like #ad', 'ASCI Guidelines for Influencer Advertising, 2021'),
]
props = []
for k, (t, sub, s) in enumerate(SECRETS, 1):
    props.append(f'<div class="w"><div data-out="secret{k}" style="width:900px;background:#1E1622;border:4px solid #FF2E93;border-radius:20px;padding:22px 34px;text-align:center;box-shadow:0 0 40px rgba(255,46,147,.45),0 14px 34px rgba(0,0,0,.5)"><div style="font:800 26px Man;letter-spacing:.32em;color:#FF2E93">SECRET {k} OF 7</div><div style="font:800 76px/1.02 Brico;color:#F3EBDC;margin-top:6px;letter-spacing:-.02em">{html.escape(t)}</div><div style="font:700 34px/1.2 Man;color:#E6FF3B;margin-top:10px">{html.escape(sub)}</div></div></div>')
    props.append(f'<div class="w"><div data-out="src{k}" style="max-width:900px;background:rgba(20,16,22,.88);color:#F3EBDC;font:700 25px Man;padding:10px 20px;border-radius:10px;text-align:center">Source: {html.escape(s)}</div></div>')
NOTE = lambda name, app, title, body: f'<div class="w"><div data-out="{name}" style="width:560px;background:rgba(250,246,240,.97);border-radius:28px;padding:18px 24px;box-shadow:0 10px 30px rgba(0,0,0,.4);font-family:Man;color:#1C1A17"><div style="display:flex;align-items:center;gap:10px;font:800 20px Man;color:#8A1024;letter-spacing:.08em"><span style="width:30px;height:30px;border-radius:8px;background:#FF2E93;display:inline-block"></span>{app}<span style="margin-left:auto;color:#888;font-weight:600;letter-spacing:0">now</span></div><div style="font:800 32px/1.1 Brico;margin-top:8px">{title}</div><div style="font:600 24px/1.25 Man;margin-top:4px;color:#333">{body}</div></div></div>'
props += [
 NOTE('nt1', 'SHOPSHOP', 'Your cart misses you ♥', 'The party top is still waiting. Don’t let it go!'),
 NOTE('nt2', 'SHOPSHOP', 'FLASH SALE · 80% OFF', 'Ends in 09:59. Hurry, sweetie.'),
 NOTE('nt3', 'SHOPSHOP', 'Only 1 left in your size!', '47 people are looking at it right now.'),
 NOTE('nt4', 'SHOPSHOP', 'Buy now, pay later', 'Why wait for payday? 3 easy instalments.'),
 '<div class="w"><div data-out="ph_lock" style="width:600px;height:1060px;background:#141018;border-radius:76px;padding:20px;box-shadow:0 0 90px rgba(255,46,147,.35),0 24px 60px rgba(0,0,0,.6)"><div style="height:100%;border-radius:58px;background:linear-gradient(170deg,#3A1F3F,#16101C 70%);display:flex;flex-direction:column;align-items:center;padding-top:90px;box-sizing:border-box;color:#F3EBDC"><div style="font:600 34px Man;opacity:.8">Friday, 18 December</div><div style="font:800 180px/1 Brico;letter-spacing:-.04em">00:07</div></div></div></div>',
 '<div class="w"><div data-out="badge47" style="background:#FF2E93;color:#fff;font:800 40px Brico;padding:12px 28px;border-radius:40px;box-shadow:0 8px 24px rgba(0,0,0,.4)">47 new deals</div></div>',
 '<div class="w"><div data-out="zzz" style="font:italic 400 110px IS;color:#EDE6FB;letter-spacing:.05em;text-shadow:0 0 20px rgba(200,200,255,.6)">z<span style="font-size:80px">z</span><span style="font-size:56px">z</span></div></div>',
 '<div class="w"><div data-out="title3" style="text-align:center;color:#F3EBDC"><div style="font:800 26px Man;letter-spacing:.34em;color:#FF2E93">THE HEM HOUSE · EPISODE 3</div><div style="font:italic 400 110px/1 IS;text-shadow:0 0 30px rgba(255,46,147,.5)">Midnight Visitor</div></div></div>',
 '<div class="w"><div data-out="savecard" style="width:920px;background:#1E1622;border:5px solid #FF2E93;border-radius:26px;padding:30px 40px;box-shadow:0 18px 44px rgba(0,0,0,.5)"><div style="font:800 26px Man;letter-spacing:.3em;color:#FF2E93">SAVE THIS · WHAT TO DO</div><div style="font:800 70px/1 Brico;color:#F3EBDC;margin:8px 0 16px">Beat Mr. Markdown</div>' + ''.join(f'<div style="font:800 36px/1.25 Man;color:#F3EBDC;padding:7px 0;border-top:2px solid #4A3550"><span style="color:#E6FF3B">✓</span> {x}</div>' for x in ['Turn off shopping app notifications', 'Buy less, wear it more (cost per wear!)', 'Outlet? Check the label and the fabric', 'Read the fibre tag: polyester = plastic', 'Full loads, cool washes, fewer washes', 'No #ad? Ask if it’s paid']) + '</div></div>',
 '<div class="w"><div data-out="endcard" style="width:1080px;height:1920px;background:#EFE6D6;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;text-align:center"><div style="font:800 30px Man;letter-spacing:.3em;color:#8A1024">NEXT TIME ON THE HEM HOUSE</div><div style="font:800 150px/.9 Brico;color:#2A3F33;letter-spacing:-.04em">Episode 4<br><span style="font:italic 400 140px IS;color:#8A1024">“Ms. Hem Finds Out”</span></div><div style="font:800 54px Brico;color:#3E5B49">Tomorrow · 8 PM</div><div style="background:#8A1024;color:#F3EBDC;font:800 44px Man;padding:22px 46px;border-radius:50px;margin-top:30px">Follow for Episode 4</div><div style="font:700 32px Man;color:#2A3F33;opacity:.8">@hue.hemapp</div></div></div>',
]
body = '\n'.join(caps + keep + props)
open('els.html', 'w').write(head + body + '\n</body></html>\n')
npm = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
subprocess.run(['node', '../lib/render_els.js', os.path.abspath('els.html'), os.path.abspath('build/el')], check=True, env={**os.environ, 'NODE_PATH': npm})
print('rendered', body.count('data-out'))
