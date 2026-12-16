import json,re
import sys
lg=sys.argv[1];HI=lg=='hi';T=lambda h,e:h if HI else e
L={l['id']:l for l in json.load(open(lg+'/lines.json'))};LL=json.load(open(lg+'/lines.json'))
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
    parts=re.split(r'(?<=[।?!,.])\s+|(?<=\.\.\.)\s*',t);parts=[p.strip() for p in parts if p and p.strip()]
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

fnt='' if HI else r'\fnPoppins ExtraBold'
d(.8,7.2,'Label',T('कबीर  ·  12 साल','Kabir  ·  12 years old'),fad=(300,300))
d(3.3,7.2,'Label',T('रात 11:30','11:30 PM'),r'\pos(90,215)\an7\fs34\1c&HC8C8C8&',fad=(300,300))
d(L['t1']['start']-.1,L['t1']['end']+1.2,'Big',T('ये सिर्फ़ एक गेम नहीं है।','This is not just a game.'),r'\pos(960,520)\fs110',fad=(300,400))
d(L['t1']['start']+.4,L['t1']['end']+1.2,'Label',T('बेटे की परवरिश  ·  एपिसोड 2','Bete Ki Parvarish  ·  Episode 2'),r'\an2\pos(960,700)\fs38\1c&H9AD8F0&',fad=(400,300))
d(L['p1']['start'],L['p1']['end']+.3,'Label',T('समस्या: गेम्स के विज्ञापन','The problem: game ads'),fad=(300,300))
d(L['q1']['start'],L['q1']['end']+.3,'Label',T('मनोविज्ञान: बच्चे कैसे सीखते हैं','The psychology: how kids learn'),fad=(300,300))
d(L['s0']['start'],L['s0']['end']+.3,'Label',T('माँ-बाप क्या करें?','What parents can do'),fad=(300,300))
tips=[('s1',T('1. उनका गेम, आप भी खेलिए','1. Play their games yourself')),('s2',T('2. पैरेंटल कंट्रोल + रिपोर्ट','2. Parental controls + report ads')),('s3',T('3. पहले से संदर्भ दीजिए','3. Give context first')),('s4',T('4. ऐसा घर, जहाँ डर नहीं','4. A home without fear'))]
for i,(k,t) in enumerate(tips):
    d(L[k]['start'],L['s4']['end']+.4,'Label',t,r'\pos(90,%d)\an7\fs44\1c&H%s&'%(170+i*62,'FFFFFF'),fad=(300,300))
d(L['e2']['start']+.2,L['e2']['end']+1.0,'Big',T('अगर आप नहीं बताएँगे...\\N{\\1c&H3C8CF0&}तो विज्ञापन बताएगा।','If you don\'t teach him...\\N{\\1c&H3C8CF0&}an ad will.'),r'\pos(960,480)'+fnt,fad=(500,400))
a=L['e3']['start'];D=LL[-1]['end']+3
E.append(f"Dialogue: 0,{ts(a)},{ts(D)},Label,,0,0,0,,{{\\fad(700,0)\\an7\\pos(0,0)\\bord0\\shad0\\1c&H0A0C10&\\1a&H40&\\p1}}m 0 131 l 1920 131 l 1920 949 l 0 949{{\\p0}}")
d(a+.2,D,'Big',T('बेटे की परवरिश','Bete Ki Parvarish'),r'\pos(960,430)\fs110'+fnt,fad=(700,0))
d(a+.6,D,'Label',T('छोटी बातें, जो अच्छे इंसान बनाती हैं','Small lessons that raise good men'),r'\an5\pos(960,540)\fs46\1c&H9AD8F0&',fad=(700,0))
d(a+1.5,D,'Btn','SUBSCRIBE',r'\pos(960,660)\t(0,200,\fscx112\fscy112)\t(200,400,\fscx100\fscy100)',fad=(200,0))
open(lg+'/ov.ass','w').write(hdr+"\n".join(E)+"\n");print(lg,len(E))
