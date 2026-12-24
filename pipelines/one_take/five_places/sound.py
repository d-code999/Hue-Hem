"""Voice, one sound per thing you see, and a small walking bass that stops when the lights go out. sound.py voice.wav out.wav"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=44100;L=59.9;n=int(L*SR);fx=np.zeros(n+SR);mu=np.zeros(n+SR);R=np.random.default_rng(4)
def put(b,t,y,g):i=int(t*SR);y=y[:max(0,len(b)-i)];b[i:i+len(y)]+=y*g
T=lambda d:np.arange(int(d*SR))/SR
bp=lambda y,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),y)
def foot(k):t=T(.12);return np.sin(2*np.pi*(95-20*t/.12)*t)*np.exp(-t*45)+bp(R.normal(size=len(t)),900+80*k,2600)*np.exp(-t*70)*.5
def whoosh(d,a=300,b=2600):t=T(d);e=np.sin(np.pi*t/d)**2;y=R.normal(size=len(t));return bp(y,a,b)*e
def china(p,d=.5):t=T(d);return sum(a*np.sin(2*np.pi*p*f*t+i)*np.exp(-t*(16+9*i)) for i,(f,a) in enumerate(((1,1),(2.31,.6),(3.87,.45),(5.6,.3))))+bp(R.normal(size=len(t)),3000,9000)*np.exp(-t*160)*.8
def pop():t=T(.14);return np.sin(2*np.pi*np.cumsum(260+900*np.exp(-t*38))/SR)*np.exp(-t*26)
def tick(p=2300):t=T(.05);return np.sin(2*np.pi*p*t)*np.exp(-t*150)
def bass(f,d=.34):t=T(d);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*9))*np.exp(-t*6.5)*np.minimum(1,t/.006)
def brush():t=T(.09);return bp(R.normal(size=len(t)),5000,11000)*np.exp(-t*48)
steps=[.60,1.20,1.78,2.36,2.96,7.60,8.20,8.80]      # footfalls measured from the stride
for i,t in enumerate(steps):put(fx,t,foot(i%3),.16)
for g in(.5,1,34/24,44/24):put(fx,g-.14,whoosh(.28),.20)
t=T(.10);put(fx,3.0,np.sin(2*np.pi*70*t)*np.exp(-t*40)+tick(900)[:len(t)].sum()*0,.55);put(fx,3.02,tick(1500),.25)     # the light switch
for a in(3.36,3.55,3.66,3.70,3.80,3.86,3.92,3.98,4.02):put(fx,a,tick(700+R.integers(0,500)),.13)
for i in range(9):put(fx,4.76+i*.035,china(900+R.integers(0,900)),.13)
for i in range(5):put(fx,5.2+i*.12,china(1000+R.integers(0,700),.35),.08)
for i in range(26):put(fx,5.9+i*.031,china(950+i*34,.25),.05)
put(fx,5.24,pop(),.22);put(fx,6.5,whoosh(.42,250,3200),.26)
for i in(0,.5):put(fx,6.82+i,tick(2500),.30)
put(fx,7.93,pop(),.30);put(fx,8.46,whoosh(.30),.22);put(fx,8.72,foot(0),.20);put(fx,9.42,whoosh(.22),.18);put(fx,10.0,whoosh(.2),.16);put(fx,11.05,whoosh(.2),.18)
t=T(.62);put(fx,11.42,bp(R.normal(size=len(t)),500,2600)*np.sin(np.pi*t/.62)**1.3,.12)                                      # she breathes out
S=lambda t0,y,g:put(fx,t0,y,g)
def bell(p,d=.7):t=T(d);return (np.sin(2*np.pi*p*t)+.4*np.sin(2*np.pi*p*2.76*t)*np.exp(-t*9))*np.exp(-t*6)*np.minimum(1,t/.003)
def shutter():t=T(.09);y=bp(R.normal(size=len(t)),1800,7000);return y*(np.exp(-t*110)+.8*np.exp(-np.abs(t-.05)*160))
def thud():t=T(.30);return np.sin(2*np.pi*(62-24*t/.3)*t)*np.exp(-t*12)
def breath(d):t=T(d);return bp(R.normal(size=len(t)),500,2600)*np.sin(np.pi*t/d)**1.3
for g in(12.05,19.55,27.68,31.28,49.2):S(g-.16,whoosh(.36),.24)
for g in(14.1,20.86,28.98,32.3):S(g-.01,pop(),.26)
S(12.2,tick(2500),.24);S(12.6,tick(2300),.20)
S(15.5,whoosh(.4,200,1400),.12);S(16.6,whoosh(.2),.16);S(17.5,whoosh(.3),.12);S(18.62,breath(.5),.12)              # auntie leans, springs, the relief
S(19.72,bell(659),.10);S(19.98,bell(523,.9),.10)                                                                      # airport chime
for i,t in enumerate((21.72,21.98,22.2)):S(t,foot(i),.15)
S(22.2,whoosh(.24),.18);S(23.04,thud(),.40);S(25.28,whoosh(.2),.16);S(26.22,pop(),.18);S(26.92,bell(1568,.8),.10)     # hug, freeze, the earring
t=T(1.45);S(29.72,bp(R.normal(size=len(t)),500,2400)*(.7+.3*np.sin(2*np.pi*11*t+3*np.sin(9*t)))*np.minimum(1,t/.06)*np.minimum(1,(1.45-t)/.12),.13)   # water
for i,t in enumerate((30.5,30.68,30.8,30.95,31.08)):S(t,pop()[:3000],.07+.01*(i%3))
for t in(32.95,33.37,33.73,34.11):S(t,whoosh(.32),.15)
S(34.42,pop(),.22);S(35.8,thud(),.22);S(35.8,brush(),.35)
for i,p in enumerate((523,659,784)):S(35.84+i*.07,bell(p,.5),.07)
S(36.35,breath(.4),.09);S(38.14,tick(1500),.28);S(38.14,thud(),.24);S(39.38,bell(988,.5),.08);S(40.5,thud(),.5);S(40.5,whoosh(.25),.22);S(42.35,whoosh(.2),.12)
PN=[523,587,659,698,784,880,988,1047,1175,1319,1397]
for i in range(11):S(44.42+i*.198,shutter(),.26);S(44.42+i*.198,bell(PN[i],.25),.045)
S(46.58,thud(),.30);S(47.65,pop(),.22)
for g in(49.75,50.02):S(g-.01,pop(),.16)
for i,p in enumerate((523,659,784,1047)):S(50.28+i*.055,bell(p,.8),.08)
S(50.93,whoosh(.25),.16);S(51.12,foot(0),.24);S(51.86,pop(),.18);S(52.46,tick(1800),.26);S(53.15,whoosh(.5,500,3800),.15);S(54.0,whoosh(.25),.14);S(55.4,whoosh(.2),.10)
for g in(56.95,57.35,57.68,58.02):S(g,shutter(),.34);S(g+.02,bell(880,.3),.05)
S(58.4,whoosh(.4,200,1500),.14);S(59.72,bell(1319,.18),.05)
b=60/126;N=[43.65,51.9,58.27,61.7,65.4,61.7,58.27,51.9]
# the walk plays while she thinks she is safe and stops dead whenever someone looks
for a,z in((0,2.98),(6.86,9.0),(11.5,15.5),(18.95,23.0),(27.35,30.0),(31.3,33.0),(35.8,37.2),(44.42,46.58),(50.3,55.3)):
    i=0
    while a+i*b<z-.05:put(mu,a+i*b,bass(N[i%8]*2),.16);put(mu,a+i*b+b*(.66 if i%2 else 0),brush(),.05);i+=1
v,r=sf.read(sys.argv[1]);assert r==SR;v=v[:n];v=np.pad(v,(0,n-len(v)));cut=n
e=np.convolve(np.abs(v),np.ones(4410)/4410,'same');duck=1-.55*np.clip(e/.05,0,1);o=v+fx[:n]*(.5+.5*duck)*.8+mu[:n]*duck*.6;o[-6000:]*=np.linspace(1,0,6000)
rms=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9);print('voice',round(rms(v[:cut]),1),'effects',round(rms(fx[:n]*.8),1),'music',round(rms(mu[:n]*duck*.6),1),'peak',round(float(np.abs(o).max()),2))
sf.write(sys.argv[2],o/max(1,np.abs(o).max()/.9),SR)
