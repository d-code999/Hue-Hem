"""Case file #1 elements: captions, news fact cards, photo credits, save card, endcard."""
import re, html, sys, subprocess, os
sys.path.insert(0, '.'); from script import L
src = open('../ep01v4/els.html').read(); head = src.split('<body>')[0] + '<body>\n'
REP = [('two thousand six hundred euros', '€2,600'), ('fifty-three euros', '€53'), ('nineteen forty-six', '1946'), ('thirty-five percent', '35%'),
       ('Thirty-five!', '35%!'), ('twenty twenty-four', '2024'), ('twenty eighteen', '2018')]
def cap_text(t):
    for a, b in REP: t = t.replace(a, b)
    return html.escape(t).replace('...', '…')
out = []
for f in os.listdir('build/el'):
    if f.endswith('.split'): os.remove('build/el/'+f)
for lid, sp, txt, *_ in L:
    who = '<span class="who">TIA</span>'
    out.append(f'<div class="w"><div class="cap TIA" data-out="cap_{lid}">{who}{cap_text(txt)}</div></div>')
    if len(txt) > 78:
        cuts = [m.end() for m in re.finditer(r'[.?!]+\s', txt)]
        if cuts:
            c = min(cuts, key=lambda k: abs(k-len(txt)/2)); a, b = txt[:c].strip(), txt[c:].strip()
            open(f'build/el/cap_{lid}.split', 'w').write(str(round(len(a)/len(txt), 3)))
            out.append(f'<div class="w"><div class="cap TIA" data-out="cap_{lid}_a">{who}{cap_text(a)}</div></div>')
            out.append(f'<div class="w"><div class="cap TIA" data-out="cap_{lid}_b">{who}{cap_text(b)}</div></div>')
def card(name, kick, big, sub, accent='#E0203A'):
    out.append(f'<div class="w"><div data-out="{name}" style="width:900px;background:#F3EBDC;border-radius:8px;overflow:hidden;box-shadow:0 16px 40px rgba(0,0,0,.5)"><div style="background:{accent};color:#fff;font:800 26px Man;letter-spacing:.28em;padding:12px 28px">{kick}</div><div style="padding:18px 30px 24px"><div style="font:800 84px/1 Brico;color:#1B2A3A;letter-spacing:-.03em">{big}</div><div style="font:700 32px/1.25 Man;color:#33475B;margin-top:10px">{sub}</div></div></div></div>')
card('f_price', 'MILAN COURT DOCUMENT · 2024', 'Sold: €2,600<br><span style="color:#E0203A">Supplier paid: €53</span>', 'For one Dior bag model, made by a subcontractor')
card('f_1946', 'THE ORIGIN', '1946 · Paris', '1947: his first show, nicknamed “the New Look”', '#1B2A3A')
card('f_lady', 'HOW IT’S MADE (DIOR SAYS)', '~8 hours · 7 artisans', 'for one Lady Dior bag, hand-stitched lambskin', '#1B2A3A')
card('f_why', 'WHY SO EXPENSIVE?', 'Leather: a little<br><span style="color:#FF2E93">Name. Ads. Shows.</span>', 'You pay mostly for the feeling', '#1B2A3A')
card('f_margin', 'LVMH RESULTS · 2025', '35% operating margin', 'on its fashion & leather goods sales (Dior’s parent group)', '#1B2A3A')
card('f_court', 'MILAN · JUNE 2024', 'Under court supervision', 'Dior’s Italian manufacturing unit, for one year. Supplier workers were housed in the workshops so work ran day and night.')
card('f_fair', 'TO BE FAIR', 'Lifted early · Feb 2025', 'Dior was not charged. The court praised its new supplier checks.', '#3E5B49')
card('f_skin', 'THE ANIMALS', 'Exotic skins', 'Dior’s group, LVMH, sells skins like crocodile; PETA protests at its meetings. Chanel dropped exotic skins in 2018.')
CR = {'store': 'Dior, New York · Photo: Ajay Suresh, CC BY 2.0, Wikimedia Commons', 'bag': 'Dior Saddle bag · Photo: Queen Bee, CC BY 2.0, Wikimedia Commons',
      'court': 'Palace of Justice, Milan · Photo: Stefano Stabile, public domain, Wikimedia Commons', 'croc': 'Crocodile-skin handbag (museum display, not Dior) · Photo: Thomas Quine, CC BY 2.0, Wikimedia Commons'}
for k, v in CR.items():
    out.append(f'<div class="w"><div data-out="cr_{k}" style="max-width:960px;background:rgba(11,15,20,.78);color:#E8EEF4;font:700 22px Man;padding:8px 16px;border-radius:6px">{html.escape(v)}</div></div>')
out.append('<div class="w"><div data-out="savecard" style="width:920px;background:#F3EBDC;border-radius:10px;overflow:hidden;box-shadow:0 18px 44px rgba(0,0,0,.5)"><div style="background:#FF2E93;color:#fff;font:800 26px Man;letter-spacing:.28em;padding:12px 30px">SAVE THIS · BEFORE A LUXURY BUY</div><div style="padding:16px 34px 26px">' + ''.join(f'<div style="font:800 36px/1.25 Man;color:#1B2A3A;padding:8px 0;border-top:2px solid #D9CBB2"><span style="color:#E0203A">✓</span> {x}</div>' for x in ['Where was it made, and by whom?', 'Search: brand + “labour” + “court”', 'Does it sell exotic skins or fur?', 'Price ÷ wears = cost per wear', 'Love the look? Try pre-loved first']) + '</div></div></div>')
out.append('<div class="w"><div data-out="endcard" style="width:1080px;height:1920px;background:#1B2A3A;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;text-align:center"><div style="background:#E0203A;color:#fff;font:800 30px Man;letter-spacing:.3em;padding:10px 24px">TIA’S CASE FILES</div><div style="font:800 150px/.9 Brico;color:#F3EBDC;letter-spacing:-.04em">Case #2<br><span style="font:italic 400 130px IS;color:#FF7AB6">you choose.</span></div><div style="font:800 46px Man;color:#9FB3C8">Comment the brand 👇</div><div style="background:#FF2E93;color:#fff;font:800 44px Man;padding:22px 46px;border-radius:50px;margin-top:20px">Follow @hue.hemapp</div></div></div>')
open('els.html', 'w').write(head + '\n'.join(out) + '\n</body></html>\n')
npm = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
subprocess.run(['node', '../lib/render_els.js', os.path.abspath('els.html'), os.path.abspath('build/el')], check=True, env={**os.environ, 'NODE_PATH': npm})
print('ok')
