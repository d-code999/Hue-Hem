import json,re
L={l['id']:l for l in json.load(open('lines.json'))};LL=json.load(open('lines.json'))
def ts(t):h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Mukta Bold,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,0,2,100,100,38,1
Style: Nar,Mukta Medium,50,&H00B8E2F2,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,0,2,100,100,40,1
Style: Label,Mukta Bold,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,0,2,7,90,90,165,1
Style: Big,Mukta ExtraBold,96,&H00FFFFFF,&H00FFFFFF,&H00101010,&H96000000,0,0,0,0,100,100,0,0,1,5,3,5,80,80,0,1
Style: Btn,Poppins ExtraBold,48,&H00FFFFFF,&H00FFFFFF,&H002020D0,&H002020D0,0,0,0,0,100,100,1,0,3,16,0,5,0,0,0,1
Style: Clock,Poppins ExtraBold,150,&H003030E8,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,6,0,1,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
E=[]
def d(a,b,st,txt,tag="",fad=(200,200),layer=1):E.append(f"Dialogue: {layer},{ts(a)},{ts(b)},{st},,0,0,0,,{{\\fad({fad[0]},{fad[1]}){tag}}}{txt}")
def chunks(t,mx=40):
    parts=re.split(r'(?<=[।?!,])\s+|(?<=\.\.\.)\s*',t);parts=[p.strip() for p in parts if p and p.strip()]
    out=[];cur=''
    for p in parts:
        if cur and len(cur)+len(p)+1>mx: out.append(cur);cur=p
        else: cur=(cur+' '+p).strip()
    if cur: out.append(cur)
    return out
skip={'t1'}
for l in LL:
    if l['id'] in skip: continue
    cs=chunks(l['text']);tot=sum(len(c) for c in cs);t=l['start'];dur=l['end']-l['start']
    for i,c in enumerate(cs):
        e=t+dur*len(c)/tot;end=e if i<len(cs)-1 else l['end']+.25
        d(t,end,'Nar' if l['sp']=='N' else 'Sub',c,fad=(80,80));t=e
# labels
d(.8,8.3,'Label','आरव  ·  21 साल',fad=(300,300))
d(3.3,8.3,'Label','कॉलेज फ़ेयरवेल  ·  रात 11 बजे',r'\pos(90,215)\an7\fs34\1c&HC8C8C8&',fad=(300,300))
a=L['o7']['start'];d(a,L['o9']['end']+.3,'Clock','00:05',r'\pos(960,470)\alpha&H40&\t(0,600,\alpha&H90&)',fad=(150,500))
d(L['t1']['start']+.3,L['t1']['end']+1.3,'Label','बेटे की परवरिश  ·  एपिसोड 1',r'\an2\pos(960,860)\fs38\1c&H9AD8F0&',fad=(400,300))
d(L['a1']['start'],L['a1']['end']+.8,'Label','16 साल पहले',fad=(300,300))
d(L['d1']['start'],L['d1']['end']+.5,'Label','उसी शाम',fad=(300,300))
d(L['e1']['start'],L['e1']['end']+.5,'Label','वापस उसी रात',fad=(300,300))
d(L['g1']['start']+.2,L['g1']['end']+.4,'Big','हर लड़का\\Nकिसी का बेटा होता है।',r'\pos(960,470)',fad=(500,300))
d(L['g3']['start']+.2,L['g3']['end']+.6,'Big','खेल में "बस" का मतलब...\\N{\\1c&H3C8CF0&}बस।',r'\pos(960,470)',fad=(400,300))
a=L['g4']['start'];D=LL[-1]['end']+3
E.append(f"Dialogue: 0,{ts(a)},{ts(D)},Label,,0,0,0,,{{\\fad(700,0)\\an7\\pos(0,0)\\bord0\\shad0\\1c&H0A0C10&\\1a&H40&\\p1}}m 0 131 l 1920 131 l 1920 949 l 0 949{{\\p0}}")
d(a+.2,D,'Big','बेटे की परवरिश',r'\pos(960,430)\fs110',fad=(700,0))
d(a+.6,D,'Label','छोटी बातें, जो अच्छे इंसान बनाती हैं',r'\an5\pos(960,540)\fs46\1c&H9AD8F0&',fad=(700,0))
d(a+1.5,D,'Btn','SUBSCRIBE',r'\pos(960,660)\t(0,200,\fscx112\fscy112)\t(200,400,\fscx100\fscy100)',fad=(200,0))
open('ov.ass','w').write(hdr+"\n".join(E)+"\n");print(len(E))
