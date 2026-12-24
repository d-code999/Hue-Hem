"""Style frame: the 25,000 chair. python chair.py OUT_DIR [scale%]"""
from room import *
# ---------- Tia, in the neutral cape
SK='#c68a5e'; HAIR='#33201f'
lathe((-.2,-.06,.3),[(.285,.17),(.285,.28),(.265,.42),(.245,.58),(.215,.68),(.14,.74),(.06,.765)],'#efe6dc',folds=9,amp=.05,sy=.80,seed=2)
surf('lap',lambda u,v:Vector((-.2+(.235+.03*v)*cos(pi*u)*(1.03+.03*sin(u*30)*v),-.145-(.12+.24*min(1,v*1.7))*sin(pi*u)**.5,.80-.28*min(1,v*1.7)-.16*max(0,v-.55)/.45+.012*sin(u*24)*v)),70,40,'#efe6dc',line=ID[0])
tube([(-.2,.0,1.0),(-.2,-.01,1.20)],[.056,.05],SK)
H=empty((-.2,-.05,1.315),(-.05,.05,.10),1.10); h=Head(H,SK)
ell((0,.045,.045),(.125,.118,.14),HAIR,H); ell((.03,.07,.215),(.068,.064,.06),HAIR,H)       # hair and a small bun
tube([(-.01,.05,.165),(.03,.05,.17),(.075,.06,.165)],.016,'#e7b04a',H)
for sx in(-1,1):
    ell((sx*.108,.0,-.012),(.018,.024,.034),SK,H); ell((sx*.114,-.006,-.055),(.009,.009,.012),'#f0c45c',H)
    tube([(sx*.025,-.088,.128),(sx*.075,-.075,.098),(sx*.108,-.035,.035),(sx*.112,-.02,-.03)],[.016,.022,.015,.003],HAIR,H)
def eye(h,x,z,rx,rz,look,iris,lid=None,sk=SK,lash='#24151c',tilt=0,wing=0,sx=1,shadow=None):
    if shadow: h.oval(x+sx*.004,z+rz*.55,rx*1.25,rz*1.0,shadow,.0016,line=h.id)
    h.oval(x,z,rx,rz,'#fff8f0',.0022,clip=lid); q=rz*.80
    ix,iz=x+look[0]*rx*.35,z+look[1]*rz*.3; cp=None if lid is None else z+lid-iz
    h.oval(ix,iz,q*.92,q,iris,.0034,clip=cp); h.oval(ix,iz,q*.5,q*.55,'#1c1014',.0044,clip=cp); h.oval(ix-q*.36,iz+(q*.38 if lid is None else min(q*.38,cp-q*.24)),q*.25,q*.25,'#ffffff',.0056)
    top=rz if lid is None else lid; T=np.linspace(pi*.98,.02*pi,9); pts=[(x+rx*1.04*cos(a),z+min(rz*sin(a),top)) for a in T]
    if sx<0: pts=pts[::-1]
    if wing: pts=pts+[(x+sx*(rx+wing),z+wing*.8)]
    h.stroke(pts,[.002,.007,.009,.010,.004 if not wing else .002],lash,.006)
for sx in(-1,1):
    eye(h,sx*.044,.002,.025,.022,(.45,.30),'#6b3b22',lid=.0175,sx=sx,wing=.007,sk=SK)
    h.stroke([(sx*.018,.052),(sx*.045,.066),(sx*.076,.052)],[.007,.010,.003],HAIR,.004)
    
ell((0,-.112,-.026),(.014,.020,.014),SK,H,line=h.id); h.stroke([(-.011,-.036),(0,-.041),(.011,-.036)],[.001,.003,.001],'#8a5334',.012,line=h.id)
T=np.linspace(0,1,14); cu=lambda w,z,d:[(w*(2*q-1),z-d*(1-(2*q-1)**2)) for q in T]
h.patch(cu(.031,-.060,.005)+cu(.031,-.060,.030)[::-1][1:-1],'#b5484a',.003); h.patch(cu(.026,-.0615,.006)+cu(.026,-.0615,.024)[::-1][1:-1],'#fffaf2',.0048)
h.patch(cu(.021,-.069,.004)+cu(.021,-.069,.0145)[::-1][1:-1],'#7a2430',.0064)
# the cloth under her chin: teal, held at both ends
def cloth(u,v):
    x=-.2+(u-.5)*(.60+.05*v); t=2*u-1; z=1.158+.10*t*t-v*(.44-.10*t*t)+.0*u; y=-.17+.17*t*t-.05*sin(v*2.6)-.022*sin(u*26+v*2)*v
    return Vector((x,y,z))
surf('cloth',cloth,90,40,'#7d8a3a')
# ---------- Ms. Hem
SM='#d9a37c'; SIL='#e9e6ee'
lathe((.44,.42,0),[(.36,0),(.29,.45),(.20,.85),(.155,1.04),(.185,1.22),(.20,1.36),(.13,1.47),(.05,1.5)],'#b3173f',folds=13,amp=.07,sy=.72,seed=1)
lathe((.44,.42,1.0),[(.175,0),(.178,.055)],'#f0c45c',sy=.75); ell((.44,.285,1.03),(.036,.016,.036),'#1f9b7a')
for i in range(34):     # feather collar
    a=i/34*2*pi; 
    for k,(r,l,c) in enumerate([(.17,.135,'#f58aa0'),(.13,.115,'#ffc1c4')]):
        a2=a+k*.09; p=Vector((.44+r*cos(a2)*1.12,.42+r*sin(a2)*.85,1.44+k*.035)); d=Vector((cos(a2),sin(a2)*.8,.42+.18*sin(i*2.3)))*l
        tube([p-d*.3,p+d*.35+Vector((0,0,.02)),p+d+Vector((0,0,-.02))],[.012,.027,.004],c,line=9100+i*2+k)
tube([(.44,.42,1.44),(.435,.40,1.60)],[.050,.043],SM)
for i in range(3): lathe((.44,.41,1.485+i*.022),[(.062,0),(.064,.008),(.062,.016)],'#fff6e6',sy=.95)
G=empty((.43,.375,1.735),(.10,-.07,-.30),1.12); g=Head(G,SM,a=.094,b=.11,c=.142,jaw=.44)
# sculpted silver hair: a tall sweep with one black streak
ell((0,.05,.05),(.12,.115,.145),SIL,G)
for i in range(8):      # locks sweep from her left brow, up and over to the right
    q=i/7; z=.095+.018*i; tube([(-.095+.012*i,-.075+.012*i,.07+.012*i),(-.055+.004*i,-.115+.022*i,.150+.016*i),(.04,-.095+.026*i,.185+.021*i),(.125+.004*i,-.045+.024*i,.150+.020*i),(.140,.0+.02*i,.075+.014*i)],[.010,.026,.034,.028,.008],'#2c1c2c' if i==2 else ('#f2eff6' if i%2 else '#d9d4e4'),G)
ell((.035,.085,.215),(.095,.085,.085),'#d9d4e4',G); ell((.045,.095,.225),(.052,.095,.05),'#f2eff6',G)
tube([(-.03,.0,.27),(.10,.16,.29)],.006,'#f0c45c',G); ell((-.035,-.005,.272),(.014,.014,.014),'#1f9b7a',G)
for sx in(-1,1):
    tube([(sx*.09,-.045,.09),(sx*.112,-.03,.0),(sx*.112,.0,-.055),(sx*.085,-.02,-.085)],[.02,.026,.022,.004],SIL,G)
    ell((sx*.113,-.03,-.085),(.026,.012,.026),'#1f9b7a',G); lathe((sx*.113,-.03,-.17),[(.004,0),(.02,.02),(.012,.06)],'#f0c45c',par=G)
    eye(g,sx*.040,.006,.024,.019,(-.75,-.35),'#2c7d6d',lid=.008,sx=sx,wing=.016,shadow='#8d5a9c')
    g.stroke([(sx*.014,.040+(.018 if sx>0 else 0)),(sx*.045,.062+(.024 if sx>0 else 0)),(sx*.078,.046+(.012 if sx>0 else 0))],[.005,.009,.002],'#4a3242',.004)
    g.stroke([(sx*.026,-.040),(sx*.036,-.058),(sx*.034,-.074)],[.001,.0024,.001],'#b97a5c',.0025,line=g.id)
    T=np.linspace(0,2*pi,30); tube([(sx*.043+.040*cos(a),-.128,-.004+.036*sin(a)) for a in T],.0044,'#1d1420',G)
tube([(-.006,-.128,.004),(0,-.132,.009),(.006,-.128,.004)],.004,'#1d1420',G)
ell((0,-.110,-.024),(.013,.024,.022),SM,G,line=g.id); g.stroke([(-.012,-.040),(0,-.046),(.012,-.040)],[.001,.003,.001],'#a0603f',.014,line=g.id)
g.patch([(-.021,-.072),(-.008,-.066),(0,-.0685),(.008,-.066),(.024,-.066),(.012,-.081),(0,-.085),(-.012,-.082)],'#c0132f',.0025); g.stroke([(-.02,-.0725),(0,-.0735),(.025,-.0655)],[.001,.0022,.001],'#5d0a1c',.0045)
# her arms: both hands hold the cloth
def hand(p,d,h=SM,s=1,curl=1):
    d=Vector(d).normalized(); up=Vector((0,0,1)); sd=d.cross(up).normalized(); p=Vector(p); L=ID[0]+500
    ell(p,(.028*s,.022*s,.030*s),h,line=L)
    for i in range(4):
        b=p+sd*(.0215*(i-1.5))*s+d*.018*s; tube([b,b+d*.032*s+up*.004,b+d*.048*s-up*.020*s*curl],[.0088*s,.0082*s,.0064*s],h); ell(b+d*.049*s-up*.022*s*curl,(.0065,.0065,.010),'#c0132f')
    tube([p-sd*.022*s,p-sd*.03*s+d*.03*s-up*.01],[.011*s,.008*s],h)
tube([(.31,.36,1.35),(.24,.10,1.28),(.135,-.055,1.262)],[.068,.060,.036],'#b3173f'); lathe((.128,-.06,1.248),[(.046,0),(.05,.028)],'#f0c45c'); hand((.108,-.085,1.262),(-.75,-.45,-.1))
ell((.085,-.108,1.283),(.013,.011,.012),'#1f9b7a')
tube([(.58,.36,1.35),(.69,.16,1.16),(.60,.0,1.10)],[.068,.06,.042],'#b3173f'); lathe((.594,-.01,1.09),[(.05,0),(.054,.028)],'#f0c45c'); hand((.585,-.035,1.125),(-.35,-.5,.75),curl=.2)
# the next cloth waiting in her other hand
surf('c2',lambda u,v:Vector((.585+(u-.5)*(.07+.2*v)+.02*sin(v*5),-.09-.03*sin(u*16)*v-.02,1.165-v*.5-.05*abs(u-.5))),50,30,'#b8ff2e')
tube([(-.48,-.02,1.262),(-.50,.02,1.268)],.012,'#f0c45c')
# dropped cloths on the floor in front
for (x,y,c,q) in[(-.62,-.72,'#8a8794',0),(.36,-.80,'#f0743e',2),(-.12,-.98,'#d48ab8',4)]:
    surf('d',lambda u,v,x=x,y=y,q=q:Vector((x+.24*(u-.5)*2*(1+.2*sin(v*5+q)),y+.15*(v-.5)*2*(1+.2*cos(u*6+q)),.02+.05*abs(sin(u*7+q)*sin(v*6+q))*(1-(2*u-1)**4)*(1-(2*v-1)**4))),50,40,c)
# ---------- light and camera
def light(kind,loc,to,e,size=1):
    d=bpy.data.lights.new('l',kind); d.energy=e
    if kind=='AREA': d.size=size
    else: d.angle=.03
    o=bpy.data.objects.new('l',d); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light('SUN',(-2.2,-2.6,3.6),(0,0,1.1),3.0)
c=bpy.data.cameras.new('c'); c.lens=52; c.sensor_fit='VERTICAL'; c.sensor_height=36; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=(.10,-4.25,1.42); o.rotation_euler=(Vector((.10,.3,1.20))-o.location).to_track_quat('-Z','Y').to_euler(); s.camera=o
i=s.render.image_settings
if hasattr(i,'media_type'): i.media_type='MULTI_LAYER_IMAGE'
i.file_format='OPEN_EXR_MULTILAYER'; i.color_depth='32'; s.render.filepath=out+'/pass.exr'; os.makedirs(out,exist_ok=True)
bpy.ops.render.render(write_still=True); print('rendered')
