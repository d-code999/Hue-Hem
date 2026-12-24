"""Comic 3D kit: solid forms in Blender, faces drawn on the head like a comic artist would. Our own code."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix, Euler
MAT={}
def reset(w=1080,h=1920,spp=24):
    bpy.ops.wm.read_factory_settings(use_empty=True); MAT.clear()
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_denoising=False
    s.cycles.max_bounces=2; s.cycles.diffuse_bounces=1; s.render.resolution_x=w; s.render.resolution_y=h; s.render.threads_mode='FIXED'; s.render.threads=4
    s.view_settings.view_transform='Raw'; v=s.view_layers[0]
    for p in('use_pass_z','use_pass_normal','use_pass_diffuse_color','use_pass_diffuse_direct','use_pass_diffuse_indirect','use_pass_object_index','use_pass_material_index'): setattr(v,p,True)
    s.world=bpy.data.worlds.new('w'); s.world.color=(.32,.32,.36); return s
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return [((x+.055)/1.055)**2.4 if x>.04 else x/12.92 for x in c]
def mat(h):
    if h not in MAT:
        m=bpy.data.materials.new(h); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); d=t.nodes.new('ShaderNodeBsdfDiffuse'); o=t.nodes.new('ShaderNodeOutputMaterial')
        d.inputs[0].default_value=(*lin(h),1); t.links.new(d.outputs[0],o.inputs[0]); m.pass_index=len(MAT)+1; MAT[h]=m
    return MAT[h]
ID=[0]
def add(name,data,h,par=None,line=None):
    o=bpy.data.objects.new(name,data); bpy.context.collection.objects.link(o)
    if line is None: ID[0]+=1; line=ID[0]
    o.pass_index=line; data.materials.append(mat(h)); 
    if par: o.parent=par
    return o
def mesh(name,V,F,h,par=None,smooth=True,line=None,sub=0):
    m=bpy.data.meshes.new(name); m.from_pydata([tuple(v) for v in V],[],F); m.update()
    if smooth: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    o=add(name,m,h,par,line)
    if sub: x=o.modifiers.new('s','SUBSURF'); x.levels=x.render_levels=sub
    return o
def surf(name,f,nu,nv,h,par=None,line=None,wrap=False):
    V=[f(i/(nu if wrap else nu-1),j/(nv-1)) for j in range(nv) for i in range(nu)]
    F=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu if wrap else nu-1)]
    return mesh(name,V,F,h,par,line=line)
def ell(c,r,h,par=None,line=None,rot=(0,0,0),warp=None):
    R=Euler(rot).to_matrix()
    def f(u,v):
        a=u*2*math.pi; b=(v-.5)*math.pi; p=Vector((r[0]*math.cos(a)*math.cos(b),r[1]*math.sin(a)*math.cos(b),r[2]*math.sin(b)))
        if warp: p=Vector(warp(p))
        return R@p+Vector(c)
    return surf('ell',f,56,32,h,par,line,wrap=True)
def tube(P,R,h,par=None,line=None):
    c=bpy.data.curves.new('tube','CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=6; c.use_fill_caps=True; c.resolution_u=16
    s=c.splines.new('NURBS'); s.points.add(len(P)-1); s.use_endpoint_u=True; s.order_u=min(3,len(P))
    if isinstance(R,(int,float)): R=[R]*len(P)
    for q,p,r in zip(s.points,P,R): q.co=(*p,1); q.radius=r
    return add('tube',c,h,par,line)
def lathe(c,prof,h,folds=0,amp=0,par=None,line=None,sy=1,n=160,seed=0,arc=(0,1)):
    prof=np.array(prof,float); t=np.linspace(0,1,len(prof))
    def f(u,v):
        a=(arc[0]+(arc[1]-arc[0])*u)*2*math.pi; r=np.interp(v,t,prof[:,0]); z=np.interp(v,t,prof[:,1])
        k=1+amp*(1-v)**1.2*(math.sin(a*folds+seed)+.45*math.sin(a*folds*1.7+seed*2)) if folds else 1
        return Vector((c[0]+r*k*math.cos(a),c[1]+r*k*sy*math.sin(a),c[2]+z))
    return surf('lathe',f,n,40,h,par,line,wrap=arc==(0,1))
def box(c,d,h,rot=(0,0,0),bev=.01,par=None,line=None):
    x,y,z=[q/2 for q in d]; R=Euler(rot).to_matrix()
    V=[R@Vector((a*x,b*y,e*z))+Vector(c) for e in(-1,1) for b in(-1,1) for a in(-1,1)]
    o=mesh('box',V,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],h,par,smooth=False,line=line)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    return o
def empty(loc,rot=(0,0,0),sc=1):
    e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e); e.location=loc; e.rotation_euler=rot; e.scale=(sc,)*3; return e
class Head:
    """a = half width, b = half depth, c = half height. Face features are flat shapes wrapped on the head."""
    def __init__(s,par,skin,a=.105,b=.115,c=.14,jaw=.36):
        s.par,s.a,s.b,s.c,s.jaw,s.skin=par,a,b,c,jaw,skin
        s.id=ell((0,0,0),(a,b,c),skin,par,warp=lambda p:(p.x*s.t(p.z/c),p.y*(1-.10*max(0,-p.z/c)),p.z)).pass_index
    def t(s,z): return 1-s.jaw*max(0,-z)**1.7
    def y(s,x,z):
        zz=z/s.c; xx=x/(s.a*s.t(zz)); return -s.b*(1-.10*max(0,-zz))*math.sqrt(max(.0,1-xx*xx-zz*zz))
    def patch(s,poly,h,lift=.002,line=None):
        """poly: outline (x,z) on the face"""
        P=np.array(poly,float); c=P.mean(0); K=7; V=[(c[0],s.y(*c)-lift,c[1])]; F=[]; n=len(P)
        for k in range(1,K+1):
            for p in P: q=c+(p-c)*k/K; V.append((q[0],s.y(*q)-lift,q[1]))
        for i in range(n): F.append((0,1+i,1+(i+1)%n))
        for k in range(K-1):
            for i in range(n): a=1+k*n+i; b=1+k*n+(i+1)%n; F.append((a,b,b+n,a+n))
        return mesh('patch',V,F,h,s.par,line=line)
    def oval(s,x,z,rx,rz,h,lift,clip=None,line=None,tilt=0):
        T=np.linspace(0,2*np.pi,40,endpoint=False); X=rx*np.cos(T); Z=rz*np.sin(T)
        if clip is not None: Z=np.minimum(Z,clip)
        return s.patch(np.c_[x+X*math.cos(tilt)-Z*math.sin(tilt),z+X*math.sin(tilt)+Z*math.cos(tilt)],h,lift,line)
    def stroke(s,pts,w,h,lift=.004,line=None):
        P=np.array(pts,float); t=np.linspace(0,1,len(P)); u=np.linspace(0,1,26); k=min(3,len(P)-1)
        from scipy.interpolate import make_interp_spline
        Q=make_interp_spline(t,P,k=k)(u); D=np.gradient(Q,axis=0); N=np.c_[-D[:,1],D[:,0]]/np.linalg.norm(D,axis=1)[:,None]
        W=np.interp(u,np.linspace(0,1,len(w)),w)[:,None] if np.ndim(w) else w
        A=Q+N*W/2; B=Q-N*W/2; V=[(p[0],s.y(*p)-lift,p[1]) for p in np.r_[A,B]]; n=len(Q)
        return mesh('stroke',V,[(i,i+1,n+i+1,n+i) for i in range(n-1)],h,s.par,line=line)
