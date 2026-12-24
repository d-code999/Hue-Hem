"""Captions + sound for the indigo opening. python finish.py FRAMES_DIR voice.wav words.json OUT.mp4"""
import sys,os,json,subprocess,glob,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import butter,sosfilt
F,V,W,OUT=sys.argv[1:5]; H=os.path.dirname(os.path.abspath(__file__)); L=10.33; FPS=12; SR=44100
KIT=os.path.join(H,'../../../skill/third_party/motion-director/kit/sounds/')
# start, end, words; * marks the word that is drawn bigger in red-orange
CAP=[(0,.68,'A priest'),(.68,1.54,'is posting a play'),(1.54,2.10,"that's about to"),(2.10,2.84,'put him in *jail*'),(2.88,3.72,'about very rich men'),(4.18,5.36,'*nobody* signed it'),(5.46,6.60,'one copy, wrong desk'),(6.60,7.24,"and he's *finished*"),(7.26,7.92,'so he uses'),(7.92,8.70,'the safest envelopes'),(8.70,9.34,'in the country'),(9.36,10.33,"*government's* own")]
def cap(im,t):
    for a,b,s in CAP:
        if a<=t<b:
            sc=im.width/1080; ws=s.split(); k=min(1,.80+(t-a)*2.6) if a else 1
            FP=os.path.join(H,'../fonts/Jost-Bold.ttf'); full=sum(ImageFont.truetype(FP,98 if w[0]=='*' else 76).getlength(w.strip('*')+' ') for w in ws); k*=min(1,830/full); mk=lambda q:ImageFont.truetype(FP,int(q*sc*k)); it=[]
            for w in ws: st=w.startswith('*'); it.append((w.strip('*'),mk(98 if st else 76),'#ff6a3d' if st else '#ffb52e'))
            rows=[[]]; d=ImageDraw.Draw(im); wd=lambda r:sum(d.textlength(x[0]+' ',font=x[1]) for x in r)
            for x in it:
                if wd(rows[-1]+[x])>900*sc: rows.append([])
                rows[-1].append(x)
            y=(1395 if 2.86<t<5.40 else 1368 if t<6.60 and t>5 else 1275 if 6.6<=t<7.25 else 1150 if 7.9<t<9.34 else 1125 if t>=9.34 else 1235)*sc-(len(rows)-1)*47*sc
            for r in rows:
                x=(im.width-wd(r))/2+8*sc
                for w,f,c in r: d.text((x,y),w,font=f,fill=c,anchor='ls',stroke_width=int(9*sc),stroke_fill='#1c1230'); x+=d.textlength(w+' ',font=f)
                y+=94*sc
    d=ImageDraw.Draw(im); sc=im.width/1080; f=ImageFont.truetype(os.path.join(H,'../fonts/Jost-Bold.ttf'),int(34*sc)); d.text((48*sc,236*sc),'scenes imagined',font=f,fill='#fbf1dc',stroke_width=int(4*sc),stroke_fill='#1c1230')
    return im
os.makedirs('/tmp/claude-0/s/503862990900/scratchpad/ind/cap',exist_ok=True); C='/tmp/claude-0/s/503862990900/scratchpad/ind/cap/'
[os.remove(x) for x in glob.glob(C+'*.png')]
for p in sorted(glob.glob(F+'/*/frame.png')):
    n=int(p.split('/')[-2]); cap(Image.open(p).convert('RGB').resize((1080,1920),Image.LANCZOS),n/FPS+.02).save(C+f'{n:04d}.png',compress_level=1)
# ---- sound: voice first, one sound per thing you can see
N=int(L*SR); v,sr=sf.read(V); v=v if v.ndim==1 else v.mean(1); m=np.zeros(N+SR)
if sr!=SR: v=np.interp(np.arange(int(len(v)*SR/sr))/SR,np.arange(len(v))/sr,v)
v=v[:N]; fx=np.zeros(N+SR); mu=np.zeros(N+SR); T=lambda d:np.arange(int(d*SR))/SR
def put(b,t,y,g): i=int(t*SR); y=y[:max(0,len(b)-i)]; b[i:i+len(y)]+=y*g
def snd(n,rate=1):
    y,s=sf.read(KIT+n+'.flac'); y=y if y.ndim==1 else y.mean(1); y=y/max(1e-6,abs(y).max()); return np.interp(np.arange(0,len(y)-1,rate*s/SR),np.arange(len(y)),y)
S=lambda t,n,g,r=1:put(fx,t,snd(n,r),g)
S(.60,'page-1',.13); S(2.04,'whoosh',.13); S(2.24,'metal',.26,.7); S(2.25,'land-heavy',.24); S(2.84,'metal',.07,.9); S(3.02,'page-2',.13); S(4.37,'pop-1',.13); S(5.52,'question',.0); S(5.56,'whoosh-round',.10); S(7.55,'page-1',.12); S(8.0,'page-2',.12); S(9.44,'land-heavy',.32); S(9.45,'press',.20); S(9.62,'cloth',.08)
# sneaky plucked bass: silent under "jail" and "finished"
def pl(f,d=.42): t=T(d); return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*6)*np.minimum(1,t/.005)
b=60/124; seq=[98,0,116.5,123.5,98,0,92.5,0,98,0,130.8,123.5,116.5,0,92.5,0]; t=.02; i=0
while t<L-.1:
    q=seq[i%16]
    if q and not(2.1<t<3.0) and not(6.5<t<7.3): put(mu,t,pl(q),.16)
    if i%2 and not(2.1<t<3.0) and not(5.5<t<7.3): put(mu,t,pl(q*4 if q else 392,.12),.018)
    t+=b/2*1.0; i+=1
m=np.zeros(N); m[:len(v)]+=v; m+=fx[:N]*.9+mu[:N]*.55; m=np.tanh(m/abs(v).max()*1.5)*.9; m[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR)); sf.write(C+'mix.wav',m/max(1,abs(m).max()/.95),SR)
subprocess.run(['ffmpeg','-y','-v','error','-framerate',str(FPS),'-i',C+'%04d.png','-i',C+'mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-r','24','-t',str(L),'-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','44100',OUT],check=True)
