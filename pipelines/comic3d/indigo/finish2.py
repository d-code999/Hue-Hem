"""Captions + sound for the indigo film. python finish.py FRAMES_DIR voice.wav words.json OUT.mp4"""
import sys,os,json,subprocess,glob,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import butter,sosfilt
F,V,W,OUT=sys.argv[1:5]; H=os.path.dirname(os.path.abspath(__file__)); L=151.7; FPS=12; SR=44100
KIT=os.path.join(H,'../../../skill/third_party/motion-director/kit/sounds/')
# captions come from the word times: 2-4 words, broken where the voice breathes; big red words are listed here
# one line per spoken line, | = next caption, *big red word*
TXT={'n01':"this priest|has a secret|and it's going to|put him in *jail*|all because|of a *color*",'n02':"this *blue*|it's called *indigo*|long ago|it came|from a *plant*|and everybody|wanted to wear it",'n03':"so rich men|made poor farmers|grow it",'r1':"*More!*|*More blue!*",
'n04':"this farmer|has one field|he grows *rice* in it|so his children|can eat",'n05':"then a rich man|comes",'r2':"No more rice|Grow *blue!*|Here|I'll lend you|*two* coins",'n06':"and the farmer|can't say *no*",'n07':"so he grows *blue*|but you can't|eat *blue*|now his children|are *hungry*",
'n08':"and when he sells|the blue|he gets *one* coin|just *one!*",'r3':"But I gave you *two*|You still owe me|Grow *more!*",'n09':"so he borrows again|to buy food|and he owes|even *more*|year after year|till he owes|a hundred and|*sixty one!*|and he can|*never* stop",
'n10':"somebody sees this|and he writes|a *play*|a happy family|has rice|and fish|and a home|then a rich man|makes them|grow *blue*|and they lose|*everything*",'n11':"he calls it|The Indigo Mirror|so the rich men|can *see*|what they did|but he leaves off|his own *name*",'n12':"the priest reads it",'p1':"*Everyone*|has to see this!",'n13':"so he prints it|and posts it|all over|the country",
'n14':"and one lands|in front of|a rich man",'r4':"Wait|This is about *me!*",'n15':"now the priest's|in court|he doesn't say|who wrote it",'j1':"*Guilty!*|A thousand rupees|and a month|in *jail!*",'n16':"a young man pays|the money|but the priest|still goes to *jail*",'n17':"so, who wrote it?|remember the postman|right next to him?|it was *him!*",
'n18':"going from village|to village|he saw what|blue did|to those families|but his bosses|were friends|with the rich men|he could lose|his *job*|so, no *name*",'n19':"the priest knew|because that postman|was once|a little boy|in his *school*",'n20':"and years later|people buy tickets|to see his play|and now everyone|can see what|that blue|really *cost*",'n21':"it's the same blue|as your *jeans*|those farmers|didn't get to choose|but *you* do",
'n22':"so choose the blue|that makes you *glow*|Hue and Hem|helps you find it",'n23':"follow for|more stories|and send this|to the friend|who *always*|stands up for you",'n24':"and the postman?"}
# height by time (centre x): kept clear of faces, hands and the thing being shown
Y=[(0,1290),(5.72,1330),(14.5,1420),(20.12,1450),(41.75,1450),(44.4,1565),(50.65,1450),(60.72,430),(63.7,1490),(71.8,1450),(76.3,1570),(79.45,1520),(81.2,270),(83.8,270),(85.2,1450),(88.05,1250),(91.1,1510),(94.0,1260),(101.2,330),(103.5,1240),(106.0,1290),(111.0,1480),(115.3,1485),(121.0,1500),(123.6,1410),(126.3,1480),(133.2,1250),(135.9,1190),(138.4,1300),(141.3,1235,300),(143.5,1350),(145.0,1590),(145.75,1440),(148.7,330)]
def caps():
    P=json.load(open(W.replace('words','plan'))); R=json.load(open(W)); C=[]; low=lambda x:''.join(c for c in x.lower().replace('hugh','hue') if c.isalnum())
    for id,s0,s1 in P:
        if id not in TXT: continue
        heard=[(a,low(x)) for a,b,x in R if s0-.15<=(a+b)/2<=s1+.15]; st=[]; k=0; new=len(C)
        for ph in TXT[id].split('|'):
            f=low(ph.replace('*','').split()[0]); h=[q for q in range(k,min(k+7,len(heard))) if heard[q][1].startswith(f) or f.startswith(heard[q][1])]
            if h: st.append(heard[h[0]][0]); k=h[0]+max(1,len(ph.split())-1)
            else: st.append(s0 if not st else None); print('NOT HEARD',id,ph)
        for n,ph in enumerate(TXT[id].split('|')):
            a=st[n] if n else s0; b=st[n+1] if n+1<len(st) and st[n+1] else s1+.20; y=[z for z in Y if z[0]<=a+.05][-1]; C.append((a,b,('"' if id[0]!='n' else '')+ph)+tuple(y[1:]))
    return C+[(150.33,151.7,'"Shhh',330)]
CAP=caps()
if len(sys.argv)>5: [print(f'{c[0]:.2f}-{c[1]:.2f} y{c[3]} {c[2]}') for c in CAP]; sys.exit()
FP=os.path.join(H,'../fonts/Jost-Bold.ttf')
def cap(im,t):
    d=ImageDraw.Draw(im); sc=im.width/1080
    for a,b,s,y,*cx in CAP:
        if a<=t<b:
            say=s[0]=='"'; ws=s.strip('"').split(); it=[]; big=False
            for w in ws:
                if w[0]=='*': big=True
                it.append((w.replace('*',''),big)); 
                if w[-1]=='*' or w[-1] in '!?' and '*' in w[1:]: big=False
            W=lambda k:sum(ImageFont.truetype(FP,int((98 if g else 76)*k)).getlength(w+' ') for w,g in it); k=min(1,(830 if not cx else 520)/W(1))*(min(1,.80+(t-a)*2.6) if a else 1); x=((cx[0] if cx else 540)-W(k)/2)*sc+8*sc
            for w,g in it: f=ImageFont.truetype(FP,int((98 if g else 76)*k*sc)); d.text((x,y*sc),w,font=f,fill='#ff6a3d' if g else '#fff6e0' if say else '#ffb52e',anchor='ls',stroke_width=int(9*sc),stroke_fill='#1c1230'); x+=d.textlength(w+' ',font=f)
    if t<138: d.text((48*sc,(325 if 120.6<t<123.9 or 126<t<133 else 95 if 133<=t<135 else 150)*sc),'scenes imagined',font=ImageFont.truetype(FP,int(34*sc)),fill='#fbf1dc',stroke_width=int(4*sc),stroke_fill='#1c1230')
    return im
os.makedirs('/tmp/claude-0/s/503862990900/scratchpad/ind/cap',exist_ok=True); C='/tmp/claude-0/s/503862990900/scratchpad/ind/cap/'
[os.remove(x) for x in glob.glob(C+'*.png')]
for p in sorted(glob.glob(F+'/*/frame.png')):
    n=int(p.split('/')[-2]); n<=1820 and cap(Image.open(p).convert('RGB').resize((1080,1920),Image.LANCZOS),n/FPS+.02).save(C+f'{n:04d}.png',compress_level=1)
# ---- sound: voice first, one sound per thing you can see
N=int(L*SR); v,sr=sf.read(V); v=v if v.ndim==1 else v.mean(1); m=np.zeros(N+SR)
if sr!=SR: v=np.interp(np.arange(int(len(v)*SR/sr))/SR,np.arange(len(v))/sr,v)
v=v[:N]; fx=np.zeros(N+SR); mu=np.zeros(N+SR); T=lambda d:np.arange(int(d*SR))/SR
def put(b,t,y,g): i=int(t*SR); y=y[:max(0,len(b)-i)]; b[i:i+len(y)]+=y*g
def snd(n,rate=1):
    y,s=sf.read(KIT+n+'.flac'); y=y if y.ndim==1 else y.mean(1); y=y/max(1e-6,abs(y).max()); return np.interp(np.arange(0,len(y)-1,rate*s/SR),np.arange(len(y)),y)
S=lambda t,n,g,r=1:put(fx,t,snd(n,r),g)
Q='.60 page-1 .13|2.95 whoosh .13|3.12 metal .26 .7|3.13 land-heavy .24|3.95 metal .07 .9|4.86 cloth .20|5.6 whoosh-deep .14|6.6 cloth .14|7.0 land-soft-1 .12 .8|9.35 whoosh-round .10|10.2 cloth .12|10.7 pop-1 .12|11.7 whoosh .14|12.1 pop-1 .12|12.35 pop-2 .12|12.65 pop-1 .14 1.2|14.35 whoosh .14|15.6 land-stone .16|17.5 whoosh-round .12|18.8 land-heavy .14|19.95 whoosh .13|21.3 tick-1 .07|23.0 tick-2 .07|25.5 land-stone .20|26.1 land-stone .16|27.45 whoosh .12|28.0 press .12|28.7 whoosh-round .10|31.0 coins .24|31.28 coins .24 1.15|33.0 cloth .08|35.75 cloth .12|35.9 whoosh .12|36.2 cloth .10|37.0 coins .08|41.65 whoosh .13|42.0 cloth .16|42.9 land-soft-2 .16|44.0 coins .12 1.3|44.95 coins .24|45.25 tick-1 .12|46.3 whoosh .12|46.45 land-soft-1 .14|49.75 knock .20 .8|50.5 whoosh .13|51.6 coins .18 1.2|51.85 coins .18|52.05 coins .16 1.1|52.27 coins .16 .9|53.7 coins .18|54.2 coins .20 1.1|55.2 coins .22|55.6 coins .22 .9|56.0 coins .24 1.1|56.4 coins .24|56.8 coins .28 .9|57.2 coins .28|57.6 coins .26 1.1|58.0 coins .18 .8|59.0 whoosh-deep .13|60.6 whoosh .13|61.2 page-1 .09|61.9 page-2 .09|62.6 page-1 .09|63.2 page-2 .09|63.55 page-1 .20|63.9 cloth .14|64.15 pop-1 .12|64.27 pop-2 .12|64.39 pop-1 .12 1.3|65.1 tick-1 .12|65.8 tick-2 .12|66.6 tick-3 .10|67.25 land-stone .20|68.65 cloth .16|68.9 cloth .16|69.2 cloth .14|69.85 whoosh-deep .15|70.5 land-soft-2 .22|71.65 whoosh .14|72.1 page-1 .14|73.5 sweep .10|74.65 pop-2 .16|76.35 whoosh-round .09|77.0 tick-1 .14|79.42 page-2 .14|80.9 page-1 .09|82.1 whoosh-round .12|84.5 press .22|84.75 press .20|85.0 press .20|85.25 press .18|85.55 whoosh .16|85.9 page-1 .12|86.3 page-2 .12|86.7 page-1 .12|87.1 page-2 .10|87.5 whoosh .10|87.9 whoosh .14|88.7 land-stone .26|88.72 page-1 .16|89.7 page-2 .14|92.75 whoosh-round .12|92.98 pop-2 .22|93.3 land-soft-1 .16|93.85 whoosh .15|97.55 whoosh .14|97.86 knock .34 .8|97.86 land-heavy .26|98.2 knock .20 .8|99.8 knock .26 .8|100.35 knock .26 .8|101.3 whoosh .13|101.9 cloth .14|102.42 land-soft-2 .30|102.5 coins .26|102.9 coins .24 1.15|103.2 coins .14 .9|103.55 whoosh .13|104.95 metal .28 .65|104.98 land-heavy .30|105.3 latch .20|105.85 whoosh .14|109.3 whoosh .15|109.95 pop-2 .16|110.85 whoosh .13|111.3 land-stone .06|111.7 land-stone .06|112.1 land-stone .06|112.5 land-stone .06|112.9 land-stone .06|113.7 land-soft-1 .10|115.15 whoosh .14|119.6 cloth .10|120.1 press .12|120.85 whoosh .13|123.4 whoosh-round .16|126.15 whoosh .14|127.4 page-1 .12|127.6 page-2 .12|128.65 cloth .22|131.3 cloth .10|133.05 whoosh .15|135.2 cloth .16|138.3 whoosh .13|139.5 cloth .18|140.35 cloth .20|140.4 chime .13|141.4 whoosh-round .09|141.9 tick-1 .10|142.1 tick-2 .10|142.3 tick-3 .10|142.5 tick-1 .10|142.7 pop-1 .12|145.5 page-1 .12|146.7 whoosh .14|146.95 pop-2 .16|148.7 whoosh .14|150.1 cloth .08|151.1 bell .07'
for z in Q.split('|'): z=z.split(); S(float(z[0]),z[1],float(z[2]),float(z[3]) if len(z)>3 else 1)
G=np.random.default_rng(5)      # a small crowd claps, softly, when the curtain opens
for x in 128.7+np.sort(G.random(120))*1.3: y=G.normal(size=900)*np.exp(-np.arange(900)/90); put(fx,x,sosfilt(butter(2,[900,3800],'band',fs=SR,output='sos'),y),.035*np.sin(np.pi*(x-128.6)/1.5))
# music: one plucked tune that changes mood with the story, and goes silent under the lines that hurt
def pl(f,d=.42,b=6): t=T(d); return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*b)*np.minimum(1,t/.005)
sneak=[98,0,116.5,123.5,98,0,92.5,0,98,0,130.8,123.5,116.5,0,92.5,0]; warm=[130.8,0,196,0,164.8,0,196,0,174.6,0,220,0,146.8,0,196,0]
quiet=[(3.1,4.1),(40.0,41.7),(44.0,46.0),(56.7,60.7),(69.6,71.9),(80.9,81.4),(92.7,94.0),(97.5,98.7),(100.2,101.4),(104.6,106.0),(109.4,111.0),(113.6,115.3),(130.2,133.2),(135.3,138.3)]
b=60/124; t=.02; i=0
while t<L-.15:
    mood=warm if any(a<t<c for a,c in((5.8,14.4),(20.2,25.4),(63.7,67.2),(82.2,87.9),(101.5,103.5),(121.1,130.2),(138.4,148.9))) else sneak; q=mood[i%16]
    if not any(a<t<c for a,c in quiet):
        if q: put(mu,t,pl(q),.16)
        if mood is warm: put(mu,t,pl([523.3,659.3,784,659.3,587.3,698.5,880,698.5][i%8],.30,9),.030)
        elif i%2: put(mu,t,pl(q*4 if q else 392,.12),.018)
    t+=b/2; i+=1
for x,f in((40.3,110),(44.2,98),(57.0,82.4),(58.7,73.4),(69.8,110),(70.7,87.3),(113.7,110),(114.6,98),(130.4,130.8),(131.8,164.8),(135.4,110),(136.6,87.3)): put(mu,x,pl(f,1.6,1.8),.13); put(mu,x+.02,pl(f*3,1.6,2),.03)
m=np.zeros(N); m[:len(v)]+=v; m+=fx[:N]*.9+mu[:N]*.55; m=np.tanh(m/abs(v).max()*1.5)*.9; m[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR)); sf.write(C+'mix.wav',m/max(1,abs(m).max()/.95),SR)
subprocess.run(['ffmpeg','-y','-v','error','-framerate',str(FPS),'-i',C+'%04d.png','-i',C+'mix.wav','-af','loudnorm=I=-13.8:TP=-1.5:LRA=9','-r','24','-t',str(L),'-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','44100',OUT],check=True)
