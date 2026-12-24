"""Voice, one sound per thing you see, and a small walking bass that stops when the lights go out. sound.py voice.wav out.wav"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=44100;L=12.8;n=int(L*SR);fx=np.zeros(n+SR);mu=np.zeros(n+SR);R=np.random.default_rng(4)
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
b=60/126;N=[43.65,51.9,58.27,61.7,65.4,61.7,58.27,51.9]
for a,z in((0,2.98),(6.86,9.0),(11.5,12.8)):
    i=0
    while a+i*b<z-.05:put(mu,a+i*b,bass(N[i%8]*2),.16);put(mu,a+i*b+b*(.66 if i%2 else 0),brush(),.05);i+=1
v,r=sf.read(sys.argv[1]);assert r==SR;v=v[:n];v=np.pad(v,(0,n-len(v)));cut=int(11.9*SR)      # the test ends on "Safe."
v[cut:cut+2000]*=np.linspace(1,0,2000);v[cut+2000:]=0
e=np.convolve(np.abs(v),np.ones(4410)/4410,'same');duck=1-.55*np.clip(e/.05,0,1);o=v+fx[:n]*(.5+.5*duck)*.8+mu[:n]*duck*.6;o[-6000:]*=np.linspace(1,0,6000)
rms=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9);print('voice',round(rms(v[:cut]),1),'effects',round(rms(fx[:n]*.8),1),'music',round(rms(mu[:n]*duck*.6),1),'peak',round(float(np.abs(o).max()),2))
sf.write(sys.argv[2],o/max(1,np.abs(o).max()/.9),SR)
