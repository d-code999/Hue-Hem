"""Editorial case-file style: deep solid colour, classic serif headline, one painterly duotone photo, one red accent."""
import subprocess, os
F = '/home/user/Hue-Hem/brand/fonts/'
HEAD = f'''<html><head><style>
@font-face{{font-family:Cas;src:url({F}LibreCaslonText.ttf)}}
@font-face{{font-family:Cor;src:url({F}CormorantGaramond.ttf)}}
@font-face{{font-family:ISr;src:url({F}InstrumentSerif-Regular.ttf)}}
@font-face{{font-family:ISi;src:url({F}InstrumentSerif-Italic.ttf)}}
@font-face{{font-family:Man;src:url({F}Manrope.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:@Wpx;height:@Hpx;overflow:hidden;background:@BG;color:#F3EBDC;position:relative}}
.grain{{position:absolute;inset:0;opacity:.10;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
.lab{{font:700 26px Man;letter-spacing:.34em;text-transform:uppercase;color:#C9BFAE}}
.lab b{{color:#E0203A}}
.cr{{font:600 17px Man;color:#9C9486;letter-spacing:.02em}}
.art{{position:absolute;box-shadow:0 30px 70px rgba(0,0,0,.45)}}
.tag{{position:absolute;background:#E0203A;color:#fff;font:800 30px Man;padding:8px 16px 8px 26px;border-radius:4px;clip-path:polygon(14px 0,100% 0,100% 100%,14px 100%,0 50%)}}
</style></head><body><div class="grain"></div>'''
def page(w, h, bg, body): return HEAD.replace('@W', str(w)).replace('@H', str(h)).replace('@BG', bg) + body + '</body></html>'
P = os.path.abspath('.')+'/'
CR_BAG = 'Photo: Dior Saddle bag, Queen Bee, CC BY 2.0, Wikimedia Commons (recoloured)'
CR_CT = 'Photo: Palace of Justice, Milan, Stefano Stabile, public domain (recoloured)'
CR_ST = 'Photo: Dior New York, Ajay Suresh, CC BY 2.0, Wikimedia Commons (recoloured)'
S = {}
# 1. RED THREAD: bottle green, Caslon. Closest to the reference.
S['1_thread'] = dict(bg='#173A2E',
 cover=f'''<div class="lab" style="position:absolute;top:360px;width:100%;text-align:center">Tia's Case Files · <b>No. 1</b></div>
<div style="position:absolute;top:430px;width:100%;text-align:center;font:500 84px/1.12 Cas;letter-spacing:-.01em">Why a €2,600 Dior Bag<br>Cost <span style="color:#FF4A55">€53</span> to Make</div>
<img class="art" src="{P}art_bag_thread.png" style="left:110px;top:700px;width:860px;height:860px">
<div class="tag" style="left:900px;top:1490px">€53</div>
<div class="cr" style="position:absolute;top:1600px;width:100%;text-align:center">{CR_BAG}</div>''',
 thumb=f'''<div class="lab" style="position:absolute;left:70px;top:96px;font-size:22px">Tia's Case Files · <b>No. 1</b></div>
<div style="position:absolute;left:66px;top:150px;width:600px;font:500 76px/1.1 Cas;letter-spacing:-.01em">The €2,600<br>Dior Bag That<br>Cost <span style="color:#FF4A55">€53</span><br>to Make</div>
<img class="art" src="{P}art_bag_thread.png" style="left:700px;top:70px;width:520px;height:520px">
<div class="tag" style="left:1150px;top:540px;font-size:26px">€53</div>
<div class="cr" style="position:absolute;left:700px;top:630px;width:520px;font-size:13px">{CR_BAG}</div>''')
S['yt_short'] = dict(bg='#173A2E',
 cover=f'''<div class="lab" style="position:absolute;top:250px;width:100%;text-align:center">Tia's Case Files · <b>No. 1</b></div>
<div style="position:absolute;top:315px;width:100%;text-align:center;font:500 86px/1.12 Cas;letter-spacing:-.01em">Why a €2,600 Dior Bag<br>Cost <span style="color:#FF4A55">€53</span> to Make</div>
<img class="art" src="{P}art_bag_thread.png" style="left:130px;top:570px;width:820px;height:820px">
<div class="tag" style="left:880px;top:1330px">€53</div>
<div style="position:absolute;top:1445px;width:100%;text-align:center;font:400 64px/1.1 ISi;color:#F3EBDC">What a Milan Court Found<br><span style="color:#FF4A55">Behind the Label</span></div>
<div style="position:absolute;top:1615px;width:100%;text-align:center;font:700 30px Man;letter-spacing:.06em;color:#C9BFAE">€2,600 ≈ ₹2.57 LAKH &nbsp;·&nbsp; €53 ≈ ₹5,230</div>
<div class="cr" style="position:absolute;top:1675px;width:100%;text-align:center">{CR_BAG}</div>''',
 thumb=f'''<div class="lab" style="position:absolute;left:70px;top:96px;font-size:22px">Tia's Case Files · <b>No. 1</b></div>
<div style="position:absolute;left:66px;top:150px;width:600px;font:500 76px/1.1 Cas;letter-spacing:-.01em">The €2,600<br>Dior Bag That<br>Cost <span style="color:#FF4A55">€53</span><br>to Make</div>
<img class="art" src="{P}art_bag_thread.png" style="left:700px;top:70px;width:520px;height:520px">
<div class="tag" style="left:1150px;top:540px;font-size:26px">€53</div>
<div class="cr" style="position:absolute;left:700px;top:630px;width:520px;font-size:13px">{CR_BAG}</div>''')
# 2. REDACTED: oxblood, Cormorant, court in cobalt, one red redaction bar.
S['2_redacted'] = dict(bg='#3A1216',
 cover=f'''<div class="lab" style="position:absolute;top:360px;width:100%;text-align:center;color:#E3C9B8">Case File <b style="color:#fff">No. 1</b> · Dior</div>
<div style="position:absolute;top:420px;width:100%;text-align:center;font:600 96px/1.02 Cor">What a Milan Court<br><i style="font-weight:500">Found Behind</i> the Label</div>
<div class="art" style="left:110px;top:700px;width:860px;height:860px;background:url({P}art_court_blue.png) center/cover">
 <div style="position:absolute;left:60px;top:560px;width:430px;height:46px;background:#0B0B10"></div>
 <div style="position:absolute;left:60px;top:620px;width:640px;height:62px;white-space:nowrap;background:#E0203A;color:#fff;font:800 32px Man;padding:12px 22px;letter-spacing:.02em">SUPPLIER PAID: €53 · SOLD: €2,600</div>
 <div style="position:absolute;left:60px;top:696px;width:300px;height:46px;background:#0B0B10"></div></div>
<div class="cr" style="position:absolute;top:1600px;width:100%;text-align:center;color:#B49A8E">{CR_CT}</div>''',
 thumb=f'''<div class="lab" style="position:absolute;left:70px;top:100px;font-size:22px;color:#E3C9B8">Case File <b style="color:#fff">No. 1</b> · Dior</div>
<div style="position:absolute;left:64px;top:150px;width:620px;font:600 92px/.98 Cor">What a<br>Milan Court<br><i style="font-weight:500">Found Behind</i><br>the Label</div>
<div class="art" style="left:720px;top:70px;width:500px;height:500px;background:url({P}art_court_blue.png) center/cover">
 <div style="position:absolute;left:36px;top:330px;width:260px;height:30px;background:#0B0B10"></div>
 <div style="position:absolute;left:36px;top:372px;width:420px;height:50px;background:#E0203A;color:#fff;font:800 27px Man;padding:9px 16px">SUPPLIER PAID: €53</div>
 <div style="position:absolute;left:36px;top:434px;width:200px;height:30px;background:#0B0B10"></div></div>
<div class="cr" style="position:absolute;left:720px;top:620px;width:500px;font-size:13px;color:#B49A8E">{CR_CT}</div>''')
# 3. PRICE SPLIT: ink navy, Instrument Serif, store in cobalt, a red split showing where the price goes.
S['3_split'] = dict(bg='#0F1A2B',
 cover=f'''<div class="lab" style="position:absolute;top:360px;width:100%;text-align:center">Tia's Case Files · <b>No. 1</b></div>
<div style="position:absolute;top:410px;width:100%;text-align:center;font:400 110px/1 ISr">You Pay for the Ads.<br><i style="font-family:ISi;color:#FF6B74">The Workshop Got €53.</i></div>
<div class="art" style="left:110px;top:700px;width:860px;height:860px;background:url({P}art_store_blue.png) center/cover">
 <div style="position:absolute;right:0;top:0;width:96px;height:100%;background:#E0203A;display:flex;align-items:center;justify-content:center"><div style="transform:rotate(-90deg);white-space:nowrap;font:800 30px Man;letter-spacing:.2em;color:#fff">€53 OF €2,600 · 2%</div></div></div>
<div class="cr" style="position:absolute;top:1600px;width:100%;text-align:center">{CR_ST}</div>''',
 thumb=f'''<div class="lab" style="position:absolute;left:70px;top:100px;font-size:22px">Tia's Case Files · <b>No. 1</b></div>
<div style="position:absolute;left:66px;top:150px;width:640px;font:400 96px/.98 ISr">You Pay<br>for the Ads.<br><i style="font-family:ISi;color:#FF6B74">The Workshop<br>Got €53.</i></div>
<div class="art" style="left:740px;top:70px;width:480px;height:520px;background:url({P}art_store_blue.png) center/cover">
 <div style="position:absolute;right:0;top:0;width:70px;height:100%;background:#E0203A;display:flex;align-items:center;justify-content:center"><div style="transform:rotate(-90deg);white-space:nowrap;font:800 24px Man;letter-spacing:.16em;color:#fff">€53 OF €2,600 · 2%</div></div></div>
<div class="cr" style="position:absolute;left:740px;top:620px;width:480px;font-size:13px">{CR_ST}</div>''')
npm = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
os.makedirs('out', exist_ok=True)
for k, v in S.items():
    for kind, (w, h) in (('cover', (1080, 1920)), ('thumb', (1280, 720))):
        open(f'{k}_{kind}.html', 'w').write(page(w, h, v['bg'], v[kind]))
        subprocess.run(['node', 'render.js', f'{k}_{kind}.html', f'out/dior_{k}_{kind}.jpg', str(w), str(h)], check=True, env={**os.environ, 'NODE_PATH': npm})
print('ok')
