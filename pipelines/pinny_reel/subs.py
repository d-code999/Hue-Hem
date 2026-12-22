import json,re
L=json.load(open('lines.json'));W0=json.load(open('words.json'));W=[]
for w in W0:
    if W and (w['w'][:1] in ',-.' or W[-1]['w'].endswith('-')): W[-1]['w']+=w['w'];W[-1]['e']=w['e']
    else: W.append(dict(w))
LM={l['id']:l for l in L}
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
toks=[]
for l in L:
    sc=l['text'].replace('...',' ').split()
    ww=[w for w in W if l['start']-0.25<=w['s']<=l['end']+0.1]
    if len(ww)==len(sc):
        for a,w in zip(sc,ww): toks.append([a,w['s'],w['e'],l['id']])
    else:
        tot=sum(len(x) for x in sc);t=l['start']
        for a in sc:
            d=(l['end']-l['start'])*len(a)/tot;toks.append([a,t,t+d,l['id']]);t+=d
# chunk
chunks=[];cur=[]
for i,tk in enumerate(toks):
    cur.append(tk)
    end=re.search(r'[.!?,]$',tk[0]) or len(cur)>=3 or (i+1<len(toks) and toks[i+1][3]!=tk[3])
    if end: chunks.append(cur);cur=[]
if cur: chunks.append(cur)
hd="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins ExtraBold,84,&H00FFFFFF,&H00FFFFFF,&H00261A3A,&H64000000,0,0,0,0,100,100,0,0,1,7,3,2,60,60,470,1
Style: Tag,Poppins ExtraBold,52,&H00F2EFFB,&H00FFFFFF,&H0026157A,&H00000000,0,0,0,0,100,100,2,0,3,18,0,8,60,60,250,1
Style: Big,Poppins ExtraBold,120,&H00FFFFFF,&H00FFFFFF,&H00261A3A,&H64000000,0,0,0,0,100,100,0,0,1,9,4,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]
HI='{\\c&H30C2F2&}'  # mustard (BGR)
for ch in chunks:
    for j,tk in enumerate(ch):
        s=tk[1];e=ch[j+1][1] if j+1<len(ch) else ch[-1][2]+0.12
        words=[]
        for q,x in enumerate(ch):
            w=x[0].upper()
            words.append((HI+w+'{\\c&HFFFFFF&}') if q==j else w)
        pop='{\\fscx108\\fscy108\\t(0,90,\\fscx100\\fscy100)}' if j==0 else ''
        ln=LM[tk[3]];pos='{\\an5\\pos(540,1135)}' if ln['img'] else ''
        emp='{\\fs96\\c&H4040FF&\\3c&HFFFFFF&}' if ln.get('voice') in ('S','K') else ('{\\fs96\\3c&H1A0F6E&}' if ln['mode']=='E' else '')
        ev.append(f"Dialogue: 1,{ts(s)},{ts(e)},Cap,,0,0,0,,{pos}{emp}{pop}{' '.join(words)}")
T={l['id']:(l['start'],l['end']) for l in L}
PH=[(l['start']-0.15,(L[i+1]['start'] if i+1<len(L) else l['end'])) for i,l in enumerate(L) if l['img']]
def tag(a,b,txt,st='Tag',extra=''):
    iv=[(a,b)]
    if st=='Tag':
        for p0,p1 in PH:
            nv=[]
            for x,y in iv:
                if p1<=x or p0>=y: nv.append((x,y))
                else:
                    if p0>x: nv.append((x,p0))
                    if p1<y: nv.append((p1,y))
            iv=nv
    for x,y in iv:
        if y-x>0.5: ev.append(f"Dialogue: 2,{ts(x)},{ts(y)},{st},,0,0,0,,{extra}{txt}")
tag(0.3,T['hook'][1]+.3,'MYTH OR FACT?','Tag','{\\fad(150,200)}')
tag(T['q'][0],T['judge'][1]+.3,'THE EXPERIMENT','Tag','{\\fad(150,150)}')
tag(T['drum'][0],T['r1'][0],'THE RESULTS…','Tag','{\\fad(150,150)}')
tag(T['what'][0],T['t3'][1]+.3,'WHAT ACTUALLY LASTS','Tag','{\\fad(150,150)}')
tag(T['share'][0],T['share'][1]+0.2,'SEND THIS TO A FRIEND','Tag','{\\fad(150,150)}')
end=T['follow'][1]+1.8
tag(T['cta'][0],end,'HUE & HEM · huenhem.com','Tag','{\\fad(250,0)}')
tag(T['follow'][0],end,'FASHION MYTHS, BUSTED · FOLLOW','Big','{\\pos(540,440)\\fs60\\fad(150,0)}')
cap=[e for e in ev if e.startswith('Dialogue: 1,')];oth=[e for e in ev if not e.startswith('Dialogue: 1,')]
def sec(x):h,m,ss=x.split(':');return int(h)*3600+int(m)*60+float(ss)
cap.sort(key=lambda e:sec(e.split(',')[1]))
for i in range(len(cap)-1):
    p=cap[i].split(',',3);nx=sec(cap[i+1].split(',')[1])
    if sec(p[2])>nx: p[2]=ts(nx);cap[i]=','.join(p)
ev=cap+oth
open('myth.ass','w').write(hd+'\n'.join(ev)+'\n');print(len(chunks),'chunks')
