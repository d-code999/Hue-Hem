"""Acting kit: timing, faces, arms, hands, and cloth that really falls. Everything is rebuilt for every drawing, nothing is a rotating cut-out."""
from kit import *
cos,sin,pi=math.cos,math.sin,math.pi
def K(t,*keys):
    """value at t from (time, value) keys, starting and stopping softly"""
    T=[k[0] for k in keys]; V=[np.array(k[1],float) for k in keys]
    if t<=T[0]: return V[0]
    for a,b,u,v in zip(T,T[1:],V,V[1:]):
        if t<=b: q=(t-a)/(b-a); q=q*q*q*(10-15*q+6*q*q); return u+(v-u)*q
    return V[-1]
def blink(t,*at): return max([0]+[1-abs(np.clip((t-a)/.13,-1,1)) for a in at])
def lag(f,w=9,z=.35,dt=1/96,T=20):
    """a dangling thing that follows f(t) late and overshoots; returns the difference"""
    n=int(T/dt); y=np.array(f(0),float); v=0*y; o=[]
    for i in range(n): x=np.array(f(i*dt),float); v=v+((x-y)*w*w-2*z*w*v)*dt; y=y+v*dt; o.append(y-x)
    return lambda t:o[min(n-1,int(t/dt))]
LASH='#24151c'
def eye(h,x,z,rx,rz,look,iris,lid=.15,sx=1,wing=.006,shadow=None,w=1.0):
    """lid 0 = wide open, 1 = shut"""
    top=rz*(1-1.9*lid); sag=.005*max(0,lid-.6)/.4
    if shadow: h.oval(x+sx*.004,z+rz*.55,rx*1.25,rz*1.0,shadow,.0016,line=h.id)
    if lid<.9:
        h.oval(x,z,rx,rz,'#fff8f0',.0022,clip=top); q=rz*.80; ix,iz=x+look[0]*rx*.42,z+float(np.clip(look[1],-1,1))*rz*.3; cp=z+top-iz
        if cp>-q*.9:
            h.oval(ix,iz,q*.92,q,iris,.0034,clip=cp); h.oval(ix,iz,q*.5,q*.55,'#1c1014',.0044,clip=cp)
            if cp>0: h.oval(ix-q*.36,iz+min(q*.38,cp-q*.24),q*.25,q*.25,'#ffffff',.0056)
    T=np.linspace(pi*.98,.02*pi,9); pts=[(x+rx*1.04*cos(a),z+min(rz*sin(a),top)-sag*sin(a)) for a in T]
    if sx<0: pts=pts[::-1]
    if wing: pts=pts+[(x+sx*(rx+wing),pts[-1][1]+wing*.7)]
    h.stroke(pts,[.002*w,.007*w,.009*w,.010*w,.003*w],LASH,.006)
def brow(h,sx,x,z,l,up,frown,w,c):
    """up lifts it all, frown pulls the inner end down"""
    h.stroke([(sx*(x-l),z-.012+up*.018-frown*.014),(sx*x,z+.002+up*.024-frown*.004),(sx*(x+l),z-.012+up*.012)],[w*.7,w,w*.3],c,.004)
def mouth(h,x,z,w,smile,opn,lip='#b5484a',teeth=True,skew=0):
    q=np.linspace(0,1,14); s=2*q-1; w=w*(1+.12*max(0,smile)-.25*opn*(smile<.2)); X=x+w*s
    top=z+smile*.013*s*s-.002*smile+skew*.008*s; o=max(0,opn)*.036
    if o<.004:
        h.stroke(list(zip(X[::2],top[::2])),[.002,.0055,.0065,.0055,.002],lip,.004)
        h.stroke([(x-w*.35,z-.013),(x,z-.0145),(x+w*.35,z-.013)],[.001,.0022,.001],'#8a5334',.0035,line=h.id); return
    c=1-s*s; P=lambda a,b:list(zip(X,top+a*c))+list(zip(X[::-1],top[::-1]-b*c[::-1]))[1:-1]
    h.patch(P(.005,o+.006),lip,.003); h.patch(P(.0,o),'#5a1420',.0048)
    if teeth: 
        X=x+(X-x)*.86; h.patch(P(-.0012,min(.011,o*.5)),'#fffaf2',.0062)
def limb(S,W,a,b,hint):
    """shoulder, wrist, lengths, which way the elbow points"""
    S,W=Vector(S),Vector(W); d=W-S; L=min(d.length,(a+b)*.995); d.normalize(); x=(a*a-b*b+L*L)/(2*L); r=math.sqrt(max(1e-6,a*a-x*x)); n=Vector(hint); n=(n-d*n.dot(d)).normalized(); return S+d*x+n*r
def sleeve(S,W,r,c,a=.27,b=.25,hint=(1,0,-1),par=None):
    E=limb(S,W,a,b,hint); S,W=Vector(S),Vector(W); return tube([S,S.lerp(E,.55),E,E.lerp(W,.45),W],[r[0],r[0]*.96,r[1],r[1]*.94,r[2]],c,par),(W-E).normalized()
def hand(p,d,n,skin,curl=.4,spread=1,s=1,thumb=1,nail=None,point=False,par=None):
    """p wrist, d where the fingers go, n the back of the hand. One line round the hand, thin lines between the fingers."""
    p,d,n=Vector(p),Vector(d).normalized(),Vector(n); n=(n-d*n.dot(d)).normalized(); q=d.cross(n)*thumb; ID[0]+=1; L=ID[0]
    R=Matrix((d,q,n)).transposed(); e=surf('palm',lambda u,v:p+d*.040*s+R@Vector((.043*s*cos(2*pi*u)*cos((v-.5)*pi),.036*s*sin(2*pi*u)*cos((v-.5)*pi),.019*s*sin((v-.5)*pi))),28,16,skin,par,L,wrap=True)
    for i in range(4):
        k=curl*(1 if not(point and i==0) else 0)*(1+.08*i); f=q*(1.5-i); a=.25*k; b=p+d*(.066-.003*abs(i-1.2))*s+f*.0185*s; l=(.036,.040,.037,.029)[i]*s; o=f*.10*spread
        def r(a): return (d*cos(a)-n*sin(a)+o).normalized()
        P=[b,b+r(1.1*k)*l*.8,b+r(1.1*k)*l*.8+r(2.3*k)*l*.62]; P.append(P[-1]+r(3.0*k)*l*.36); tube(P,[.0100*s,.0098*s,.0090*s,.0072*s],skin,par,L)
        if nail: ell(P[-1]-r(3*k)*.004*s+n*.003*s*cos(3*k),(.0062*s,.0062*s,.0075*s),nail,par,L)
    t=p+d*.018*s+q*.026*s; tube([t-q*.012*s,t+q*.016*s+d*.018*s-n*.006*s,t+q*(.018-.012*curl)*s+d*.045*s-n*(.006+.02*curl)*s],[.013*s,.012*s,.0085*s],skin,par,L)
class Cloth:
    """small-step cloth: a grid that keeps its size, falls, and lands on things"""
    def __init__(s,P,nu,nv,drag=1.3):
        s.x=np.array(P,float); s.v=np.zeros_like(s.x); s.nu,s.nv,s.drag=nu,nv,drag; I=np.arange(nu*nv).reshape(nv,nu); s.C=[]
        def add(a,b,k):
            a,b=a.ravel(),b.ravel()
            if len(a): s.C.append((a,b,np.linalg.norm(s.x[a]-s.x[b],axis=1),k))
        for o in(0,1): add(I[:,o:-1:2],I[:,o+1::2],1); add(I[o:-1:2],I[o+1::2],1); add(I[o:-1:2,:-1],I[o+1::2,1:],.5); add(I[o:-1:2,1:],I[o+1::2,:-1],.5)
        for o in range(4): add(I[:,o:-2:4],I[:,o+2::4],.06); add(I[o:-2:4],I[o+2::4],.06)
    def step(s,dt,hold,hit,wind=(0,0,0)):
        """hold: {index: position}, hit(x, previous) pushes points out of things"""
        n=24; h=dt/n
        for _ in range(n):
            s.v+=(np.array([0,0,-9.8])+(np.array(wind)-s.v)*s.drag)*h; p=s.x+s.v*h
            for a,b,L,k in s.C:
                d=p[b]-p[a]; l=np.linalg.norm(d,axis=1)+1e-9; c=(k*.5*(l-L)/l)[:,None]*d; p[a]+=c; p[b]-=c
            for i,q in hold.items(): p[i]=q
            p=hit(p,s.x); s.v=(p-s.x)/h; sp=np.linalg.norm(s.v,axis=1)[:,None]; s.v*=np.minimum(1,5/np.maximum(sp,1e-6)); s.x=p
        return s.x.copy()
    def faces(s): return [(j*s.nu+i,j*s.nu+i+1,(j+1)*s.nu+i+1,(j+1)*s.nu+i) for j in range(s.nv-1) for i in range(s.nu-1)]
def light(kind,loc,to,e,size=1):
    d=bpy.data.lights.new('l',kind); d.energy=e
    if kind=='AREA': d.size=size
    elif kind=='SUN': d.angle=.03
    else: d.shadow_soft_size=size*.05
    o=bpy.data.objects.new('l',d); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(lens=52):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); bpy.context.scene.camera=o; return o
def aim(o,loc,to,lens=None):
    o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if lens: o.data.lens=lens
def shoot(out,n):
    s=bpy.context.scene; i=s.render.image_settings
    if hasattr(i,'media_type'): i.media_type='MULTI_LAYER_IMAGE'
    i.file_format='OPEN_EXR_MULTILAYER'; i.color_depth='16'; i.exr_codec='ZIP'; d=f'{out}/{n:04d}'; os.makedirs(d,exist_ok=True); s.render.filepath=d+'/pass.exr'; bpy.ops.render.render(write_still=True); return d
import os
def film(out,frames,draw,scale,spp=14,threads=4):
    """draw(n) builds everything that moves; it is cleared again after each drawing"""
    s=bpy.context.scene; s.render.resolution_percentage=scale; s.cycles.samples=spp; s.render.use_persistent_data=False; s.render.threads=threads; still=set(bpy.data.objects); id0=ID[0]
    for n in frames:
        if os.path.exists(f'{out}/{n:04d}/frame.png'): continue
        ID[0]=id0; draw(n); shoot(out,n)
        for o in set(bpy.data.objects)-still: d=o.data; bpy.data.objects.remove(o); (d and d.users==0) and (bpy.data.meshes if isinstance(d,bpy.types.Mesh) else bpy.data.curves).remove(d)
        print('drew',n,flush=True)
