"""Synthesised sounds and music bed (nothing to license). scream is a CC0 recording: see assets_ledger.md."""
import sys,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../../lib')
import sfx as s; from sfx import SR,mix,noise,tom,env
import soundfile as sf
def tick(): return mix([(0,tom(1900,1500,.03),.5),(0,noise(.03,.006),.4)],.05)
def pages(): return mix([(k*.065,tick(),.6+.03*k) for k in range(13)],1.0)
def printer(): return mix([(k*.045,noise(.035,.012),.4+.2*(k%3)) for k in range(12)],.65)
def stamp(): return mix([(0,tom(170,60,.18),1),(0,noise(.07,.016,False),.5)],.3)
def door(): return mix([(0,tom(130,42,.4),1),(0,noise(.12,.03,False),.7),(.03,noise(.3,.09,False),.25)],.6)
def kettle():
    n=int(1.0*SR);x=np.arange(n)/SR;f=500+1500*x**2;y=np.sin(2*np.pi*np.cumsum(f)/SR+.8*np.sin(2*np.pi*9*x));nz=noise(1.0,2.)[:n];nz=np.pad(nz,(0,n-len(nz)));return (y*.5+nz*.35)*x**1.6*np.minimum(1,(1.0-x)/.02)
def wings(): return mix([(k*.055,noise(.05,.02,False),.9*np.exp(-k*.11)) for k in range(18)],1.1)
def steps():return mix([(0,tom(150,70,.09),.8),(0,noise(.05,.012,False),.5)],.16)
def deflate():
    n=int(.75*SR);x=np.arange(n)/SR;f=420*np.exp(-1.7*x);return np.sin(2*np.pi*np.cumsum(f)/SR+.6*np.sin(2*np.pi*6*x))*np.minimum(1,x/.02)*np.exp(-3*x)
def lamp(): return mix([(0,noise(.03,.006),.5),(.02,tom(140,60,.35),.9)],.45)
def bell():
    n=int(1.1*SR);x=np.arange(n)/SR;g=lambda t0,a:np.where(x>=t0,a*sum(np.sin(2*np.pi*f*(x-t0))*w for f,w in((2093,1),(4190,.5),(6300,.25)))*np.exp(-5.5*np.maximum(0,x-t0)),0);return g(0,1)+g(.16,.8)+g(.3,.5)
def note(f):
    n=int(.32*SR);x=np.arange(n)/SR;return np.sin(2*np.pi*f*x)*np.exp(-13*x)+.35*np.sin(2*np.pi*f*4*x)*np.exp(-30*x)
def roll():
    n=int(1.05*SR);x=np.arange(n)/SR;f=230+230*np.sin(np.pi*x/1.05)**1.5;return np.sin(2*np.pi*np.cumsum(f)/SR+.5*np.sin(2*np.pi*6.5*x))*np.sin(np.pi*x/1.05)**.6
def air():
    y=np.random.default_rng(3).normal(size=8*SR);return np.convolve(y,np.ones(60)/60,'same')
def eye():
    n=int(.4*SR);x=np.arange(n)/SR;f=310-170*(x/.4);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/.4)**.7
def thud():
    n=int(.35*SR);x=np.arange(n)/SR;return np.sin(2*np.pi*(95*x-60*x*x))*np.exp(-14*x)+.25*np.random.default_rng(5).normal(size=n)*np.exp(-60*x)
def washer():
    n=int(1.5*SR);x=np.arange(n)/SR;z=np.convolve(np.random.default_rng(2).normal(size=n),np.ones(90)/90,'same');z/=np.abs(z).max();return (z*.8+.5*np.sin(2*np.pi*62*x))*(.6+.4*np.sin(2*np.pi*2.6*x))*np.minimum(1,x/.2)*np.minimum(1,(1.5-x)/.12)
def steam():
    n=int(.8*SR);x=np.arange(n)/SR;z=np.random.default_rng(4).normal(size=n);z=np.diff(z,prepend=0);return z*np.minimum(1,x/.08)*np.exp(-4*x)
def ticks(): return mix([(k*.25,tick(),1) for k in range(4)],1.05)
def splash(): return mix([(k*.03,noise(.09,.03,False),.9*np.exp(-k*.35)) for k in range(9)],.6)
def warm():
    n=int(2.4*SR);x=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*x)*np.minimum(1,np.maximum(0,x-d)/.35) for f,d in((261.6,0),(329.6,.12),(392,.24),(523.3,.4)))*np.exp(-1.3*x)
def cheer():
    r=np.random.default_rng(8);n=int(1.3*SR);y=np.zeros(n)
    for k in r.uniform(0,1.1,150): i=int(k*SR);c=noise(.03,.008,False);m=min(len(c),n-i);y[i:i+m]+=c[:m]*r.uniform(.3,1)
    return y*np.exp(-1.2*np.arange(n)/SR)
def flick(): return mix([(0,tom(900,1500,.05),.6),(0,noise(.05,.012),.5)],.1)
for n,f in dict(washer=washer,steam=steam,ticks=ticks,splash=splash,warm=warm,cheer=cheer,flick=flick,thud=thud,air=air,bell=bell,look1=lambda:note(523),look2=lambda:note(415),look3=lambda:note(262),pages=pages,stamp=stamp,door=door,step=steps,deflate=deflate,lamp=lamp,chime=s.shimmer,whoosh=s.whoosh,pop=s.pop).items():
    y=f(); sf.write(f'{H}/sounds/{n}.wav',(y/np.abs(y).max()*.8).astype('float32'),SR)
y=s.music(56); sf.write(H+'/sounds/bed.wav',(y/np.abs(y).max()*.7).astype('float32'),SR)
