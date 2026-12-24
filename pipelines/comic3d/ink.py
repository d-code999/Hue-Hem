"""Turns Blender's passes into a comic: 3 tone paint, plum shadow with dots, ink line by weight, light. python ink.py OUT_DIR"""
import sys,glob,numpy as np,OpenEXR; from PIL import Image; from scipy import ndimage as nd
d=sys.argv[1]; f=OpenEXR.File(glob.glob(d+'/pass*.exr')[0]); ch={}
for p in f.parts:
    for k,c in p.channels.items(): ch[(p.name()+'.'+k) if p.name() and p.name() not in k else k]=c.pixels
def g(n,w=3):
    ks=[k for k in ch if n in k.replace('_',' ')]; assert ks,(n,list(ch))
    if ch[ks[0]].ndim==3: return ch[ks[0]].astype('f4')
    if w==1: return ch[ks[0]].astype('f4')
    s={k.split('.')[-1]:ch[k] for k in ks}; return np.stack([s[q] for q in('RGB' if 'R' in s else 'XYZ')],-1).astype('f4')
A=g('Diffuse Color'); D=g('Diffuse Direct').mean(-1); I=g('Diffuse Indirect').mean(-1); N=g('Normal'); Z=g('Depth',1); O=g('Object Index',1); M=g('Material Index',1)
import json,os
S=dict(shadow=[.56,.40,.62],far=[4.6,6.2],fart=[.98,.72,.52],fara=.20,near=4.3,ray=1,vig=.30)
if os.path.exists(d+'/look.json'): S.update(json.load(open(d+'/look.json')))
Z,O,M=[x[...,0] if x.ndim==3 else x for x in(Z,O,M)]; H,W=Z.shape; k=W/1080
sr=lambda x:np.where(x<=.0031308,12.92*x,1.055*np.clip(x,1e-6,None)**(1/2.4)-.055); A=np.clip(sr(np.clip(A,0,1)),0,1)
L=nd.gaussian_filter(D,1.2*k); L=L/np.percentile(L,97); amb=nd.gaussian_filter(I,7*k); amb=np.clip(amb/np.percentile(amb,90),0,1)
st=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
lit=st(L,.30,.36); hi=st(L,.80,.88); plum=np.array(S['shadow']); 
sh=A*(plum*.78+.22*amb[...,None])*1.12; col=sh*(1-lit[...,None])+A*lit[...,None]
warm=1-(1-A)*np.array([.72,.80,.90]); col=col*(1-hi[...,None]*.75)+warm*hi[...,None]*.75
yy,xx=np.mgrid[0:H,0:W]; c=9*k; a=.6; u=(xx*np.cos(a)+yy*np.sin(a))/c; v=(-xx*np.sin(a)+yy*np.cos(a))/c; r=np.hypot(u%1-.5,v%1-.5)
band=np.clip(st(L,.10,.30),0,1)*(1-lit); dot=np.clip((band*.52-r)*c/1.2,0,1); col=col*(1-dot[...,None]*.42)+A*dot[...,None]*.42        # dots open the shadow toward the light
rim=np.clip(1-np.abs(N[...,1]),0,1); 
far=st(Z,*S['far'])[...,None]*S['fara']; col=col*(1-far)+np.array(S['fart'])*far
# ink
def ed(X,n): 
    e=np.zeros((H,W)); 
    for ax in(0,1): 
        q=np.abs(np.diff(X,axis=ax)); q=q if q.ndim==2 else q.sum(-1); e[tuple(slice(0,-1) if i==ax else slice(None) for i in(0,1))]=np.maximum(e[tuple(slice(0,-1) if i==ax else slice(None) for i in(0,1))],q>n)
    return e
ob=ed(O,.5);  nm=nd.binary_opening(nd.binary_closing(ed(N,.75)>0,iterations=2),iterations=1)*1.; dz=ed(np.log(np.clip(Z,.1,50)),.035)*((ob>0)|(nd.maximum_filter(ob,5)>0)); near=(Z<S['near'])
def thick(e,w): return np.clip(w/2+.5-nd.distance_transform_edt(e<.5),0,1)
sw=1-lit*.45     # heavier on the shadow side
line=np.maximum.reduce([thick(ob*near,3.0*k)*.95*np.clip(sw+.25,0,1),thick(ob*(~near),1.6*k)*.65,thick(nm*near,1.7*k)*.7,thick(dz*near,5.2*k)])
line=nd.gaussian_filter(line,.45*k); ink=np.array([.13,.06,.14]); col=col*(1-line[...,None])+ink*line[...,None]
# light from the window, glow, vignette
b=np.clip(col-.80,0,1)*2; gl=np.stack([nd.gaussian_filter(b[...,i],26*k) for i in range(3)],-1); col=1-(1-col)*(1-gl*.55*np.array([1,.8,.55]))
sx,sy=xx/W,yy/H; ray=np.exp(-((sx-.20-(sy-.18)*.62)/.09)**2)*st(sy,.12,.3)*(1-st(sy,.55,.95)); ray+=.6*np.exp(-((sx-.36-(sy-.18)*.62)/.04)**2)*st(sy,.12,.3)*(1-st(sy,.5,.9)); mask=np.where(near,.30,1)
col=1-(1-col)*(1-(ray*mask*.26*S['ray'])[...,None]*np.array([1,.82,.5]))
col*=1-S['vig']*np.clip(np.hypot((sx-.5)*1.1,(sy-.46))-.38,0,1)[...,None]*1.6
Image.fromarray((np.clip(col,0,1)*255+.5).astype('u1')).save(d+'/frame.png'); print('inked',W,H)
