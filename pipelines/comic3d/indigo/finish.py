"""Captions + sound for the indigo film. python finish.py FRAMES_DIR voice.wav words.json OUT.mp4"""
import sys,os,json,subprocess,glob,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import butter,sosfilt
F,V,W,OUT=sys.argv[1:5]; H=os.path.dirname(os.path.abspath(__file__)); L=58.36; FPS=12; SR=44100
KIT=os.path.join(H,'../../../skill/third_party/motion-director/kit/sounds/')
# start, end, words; * marks the word that is drawn bigger in red-orange
# start, end, words, height (centre x). * = big red word, " = somebody in the film is speaking
CAP=[(0,.68,'A priest',1150),(.68,1.54,'is posting a play',1290),(1.54,2.10,"that's about to",1290),(2.10,2.84,'put him in *jail*',1290),(2.88,4.1,'about very rich men',1290),(4.18,5.36,'*nobody* signed it',1290),(5.46,6.58,'one copy, wrong desk',1065),(6.60,7.24,"and he's *finished*",1215),(7.26,7.92,'so he uses',1235),(7.92,8.70,'the safest envelopes',1150),(8.70,9.34,'in the country',1130),(9.36,10.25,"*government's* own",1155),
(10.40,11.58,"it's all about a color",1235),(11.62,12.15,'*blue*',1235),(12.20,12.98,'one farmer borrows',1120),(13.0,13.98,'*2* rupees to grow it',1120),(14.0,14.93,'and a court says he owes',1235),(14.95,16.3,'*161*',1235),
(16.52,17.70,'then one envelope',1250),(17.72,19.2,'lands on the *wrong* desk',1250),(19.50,20.15,'"Wait.',1430),(20.18,21.05,'"Is this about',1430),(21.08,21.85,'"*ME?*',1450),
(22.02,23.2,"so he's in court",1260),(23.25,24.08,"and he hasn't said",1260),(24.1,24.95,'who wrote it',1260),(25.32,26.12,'"*Guilty!*',1260),(26.15,27.1,'"A thousand rupees',1260),(27.12,28.4,'"and a month in *jail!*',1260),(28.70,29.6,'a man of about 20',1240),(29.62,30.32,'stands up',1240),(30.32,30.95,'and *pays*',1240),(30.98,31.6,'all of it',1240),(31.80,32.24,'they lock the priest',1260),(32.26,33.0,'up *anyway*',1260),
(33.30,34.2,'so whose name',1260),(34.22,35.25,'was he keeping?',1260),(35.42,36.5,'a boy from his own school',1410),(36.70,37.17,'all grown up',1160),(37.18,38.1,'and working',1160),(38.12,39.0,'at the *post office*',1470),
(39.30,40.6,'11 years later',1250),(40.65,41.4,'people are buying',1250),(41.42,42.65,'tickets to that *play*',1300),(42.90,44.3,'that blue is *indigo*',1250),(44.32,45.3,'like your jeans',1250),(45.40,46.25,'only theirs came',1190),(46.27,46.85,'from people who',1190),(46.86,47.75,"couldn't say *no*",1190),
(47.98,48.72,'so wear a blue',1300),(48.74,49.9,"that's really *yours*",1300),(50.28,50.8,'*Hue & Hem*',1215,310),(50.8,51.55,'finds it',1215,300),(51.68,52.32,'follow for more',1350),(52.36,53.28,'send this to the friend',1440),(53.30,54.75,'who *never* stays quiet',1350),(55.28,56.3,'at the post office',1440),(56.34,56.88,'somebody stamps',1440),(56.90,57.35,'an envelope',1440),(57.38,58.25,'and *smiles*',1190)]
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
    if t<39: d.text((48*sc,236*sc),'scenes imagined',font=ImageFont.truetype(FP,int(34*sc)),fill='#fbf1dc',stroke_width=int(4*sc),stroke_fill='#1c1230')
    return im
os.makedirs('/tmp/claude-0/s/503862990900/scratchpad/ind/cap',exist_ok=True); C='/tmp/claude-0/s/503862990900/scratchpad/ind/cap/'
[os.remove(x) for x in glob.glob(C+'*.png')]
for p in sorted(glob.glob(F+'/*/frame.png')):
    n=int(p.split('/')[-2]); n<=700 and cap(Image.open(p).convert('RGB').resize((1080,1920),Image.LANCZOS),n/FPS+.02).save(C+f'{n:04d}.png',compress_level=1)
# ---- sound: voice first, one sound per thing you can see
N=int(L*SR); v,sr=sf.read(V); v=v if v.ndim==1 else v.mean(1); m=np.zeros(N+SR)
if sr!=SR: v=np.interp(np.arange(int(len(v)*SR/sr))/SR,np.arange(len(v))/sr,v)
v=v[:N]; fx=np.zeros(N+SR); mu=np.zeros(N+SR); T=lambda d:np.arange(int(d*SR))/SR
def put(b,t,y,g): i=int(t*SR); y=y[:max(0,len(b)-i)]; b[i:i+len(y)]+=y*g
def snd(n,rate=1):
    y,s=sf.read(KIT+n+'.flac'); y=y if y.ndim==1 else y.mean(1); y=y/max(1e-6,abs(y).max()); return np.interp(np.arange(0,len(y)-1,rate*s/SR),np.arange(len(y)),y)
S=lambda t,n,g,r=1:put(fx,t,snd(n,r),g)
Q='.60 page-1 .13|2.04 whoosh .13|2.24 metal .26 .7|2.25 land-heavy .24|2.84 metal .07 .9|3.02 page-2 .13|4.37 pop-1 .13|5.56 whoosh-round .10|7.55 page-1 .12|8.0 page-2 .12|9.44 land-heavy .32|9.45 press .20|9.62 cloth .08|10.18 whoosh .16|11.52 whoosh-deep .15|11.66 cloth .14|13.03 coins .16 1.3|13.28 coins .16 1.5|14.9 rise-short .10|15.0 coins .22|15.35 coins .24 .9|15.7 coins .22 1.1|16.05 coins .12 .8|16.27 page-2 .16|17.25 whoosh .13|17.85 land-stone .26|17.86 page-1 .16|18.8 page-2 .14|20.9 whoosh-round .12|21.13 pop-2 .22|21.38 land-soft-1 .16|21.77 whoosh .16|25.05 whoosh .16|25.36 knock .34 .8|25.36 land-heavy .26|25.72 knock .20 .8|27.44 knock .28 .8|27.86 knock .24 .8|28.45 whoosh .13|29.6 cloth .14|30.32 land-soft-2 .30|30.40 coins .26|30.7 coins .24 1.15|31.0 coins .14 .9|31.45 whoosh .13|31.96 metal .28 .65|31.98 land-heavy .30|32.35 latch .20|34.05 cloth .07|35.23 whoosh .15|36.62 pop-1 .14|36.68 whoosh-round .16|38.3 tick-1 .10|38.90 whoosh .15|39.9 whoosh-deep .16|40.1 cloth .16|41.3 page-1 .12|41.5 page-2 .12|42.0 cloth .10|42.63 whoosh .15|44.42 cloth .16|45.3 sweep .14|46.95 coins .05 .8|47.70 whoosh .13|48.62 cloth .18|49.10 cloth .20|49.13 chime .13|50.2 whoosh-round .09|50.50 tick-1 .10|50.62 tick-2 .10|50.74 tick-3 .10|50.86 tick-1 .10|51.0 pop-1 .12|52.6 page-1 .12|52.95 whoosh .18|53.4 pop-2 .16|55.02 whoosh .14|56.60 land-heavy .30|56.60 press .22|57.2 page-2 .13|57.75 bell .07'
for z in Q.split('|'): z=z.split(); S(float(z[0]),z[1],float(z[2]),float(z[3]) if len(z)>3 else 1)
G=np.random.default_rng(5)      # a small crowd claps, softly, when the curtain opens
for x in 40.5+np.sort(G.random(150))*2.0: y=G.normal(size=900)*np.exp(-np.arange(900)/90); put(fx,x,sosfilt(butter(2,[900,3800],'band',fs=SR,output='sos'),y),.035*np.sin(np.pi*(x-40.4)/2.2))
# music: one plucked tune that changes mood with the story, and goes silent under the lines that hurt
def pl(f,d=.42,b=6): t=T(d); return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*b)*np.minimum(1,t/.005)
sneak=[98,0,116.5,123.5,98,0,92.5,0,98,0,130.8,123.5,116.5,0,92.5,0]; warm=[130.8,0,196,0,164.8,0,196,0,174.6,0,220,0,146.8,0,196,0]
quiet=[(2.1,3.0),(6.5,7.3),(14.9,16.3),(20.9,22.0),(25.1,26.2),(27.3,28.7),(31.8,33.2),(45.2,47.9)]
b=60/124; t=.02; i=0
while t<L-.15:
    mood=warm if 28.7<t<31.8 or 35.4<t<45.2 or 47.9<t<55.1 else sneak; q=mood[i%16]
    if not any(a<t<c for a,c in quiet):
        if q: put(mu,t,pl(q),.16)
        if mood is warm: put(mu,t,pl([523.3,659.3,784,659.3,587.3,698.5,880,698.5][i%8],.30,9),.030)
        elif i%2: put(mu,t,pl(q*4 if q else 392,.12),.018)
    t+=b/2; i+=1
for x,f in((45.5,110),(46.4,87.3),(47.2,98)): put(mu,x,pl(f,1.6,1.8),.13); put(mu,x+.02,pl(f*3,1.6,2),.03)
m=np.zeros(N); m[:len(v)]+=v; m+=fx[:N]*.9+mu[:N]*.55; m=np.tanh(m/abs(v).max()*1.5)*.9; m[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR)); sf.write(C+'mix.wav',m/max(1,abs(m).max()/.95),SR)
subprocess.run(['ffmpeg','-y','-v','error','-framerate',str(FPS),'-i',C+'%04d.png','-i',C+'mix.wav','-af','loudnorm=I=-13.8:TP=-1.5:LRA=9','-r','24','-t',str(L),'-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','44100',OUT],check=True)
