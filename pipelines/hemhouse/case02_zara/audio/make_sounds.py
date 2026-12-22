"""Synthesised sounds and music bed, nothing to license."""
import sys,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../../lib')
import sfx as s; from sfx import SR,mix,noise,tom,env,pluck
import soundfile as sf
def tick(): return mix([(0,tom(1900,1500,.03),.5),(0,noise(.03,.006),.4)],.05)
def ticks(n=14,d=.075): return mix([(k*d,tick(),.6+.4*k/n) for k in range(n)],n*d+.1)
def marker():
    x=noise(.55,.9); t=np.arange(len(x))/SR; return np.convolve(x,np.ones(9)/9,'same')*(.55+.45*np.sin(2*np.pi*13*t))*np.minimum(1,(.55-t)/.08)*1.2
def hanger():
    x=noise(.32,.5); t=np.arange(len(x))/SR; y=x*np.sin(np.pi*t/.32)*.5
    return mix([(0,y,1),(.27,sum(np.sin(2*np.pi*f*np.arange(int(.3*SR))/SR) for f in(3100,4270,5230))*env(int(.3*SR),.001,.05)*.2,1)],.62)
def stamp(): return mix([(0,tom(170,70,.14),.9),(0,noise(.06,.015,False),.5)],.2)
def stamps(n=17,d=0.1763): return mix([(k*d,stamp(),.55+.45*k/n) for k in range(n)],n*d+.25)
def deflate():
    n=int(.75*SR);x=np.arange(n)/SR;f=420*np.exp(-1.7*x);return np.sin(2*np.pi*np.cumsum(f)/SR+.6*np.sin(2*np.pi*6*x))*np.minimum(1,x/.02)*np.exp(-3*x)
def shutter(): return mix([(k*.05,noise(.06,.018,False),.35) for k in range(12)]+[(.6,tom(110,45,.35),1),(.6,noise(.25,.06,False),.5)],1.1)
def lamp(): return mix([(0,noise(.03,.006),.5),(.02,tom(140,60,.35),.9)],.45)
for n,f in dict(tag=s.hit,ticks=ticks,marker=marker,lamp=lamp,hanger=hanger,stamps=stamps,shutter=shutter,deflate=deflate,chime=s.shimmer,whoosh=s.whoosh,pop=s.pop).items():
    y=f(); sf.write(f'{H}/sounds/{n}.wav',(y/np.abs(y).max()*.8).astype('float32'),SR)
y=s.music(54.5); sf.write(H+'/sounds/bed.wav',(y/np.abs(y).max()*.7).astype('float32'),SR)
