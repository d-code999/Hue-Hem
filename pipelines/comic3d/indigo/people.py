"""The indigo cast. One acting head and body, dressed as each person. Same build for everyone, nobody drawn as a joke."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from act import *
import json,random,wave
HERE=os.path.dirname(os.path.abspath(__file__))
IVORY='#fbf1dc'; WOOD='#9a5534'; BRASS='#e7ab3e'; RED='#d3263f'; BLUE='#3f64c9'; BLUE2='#3557b4'; INK='#241a33'; SILVER='#e6e8f2'
CAST=dict(
 priest=dict(skin='#e3a07c',a=.100,b=.112,c=.150,jaw=.26,iris='#3a78b8',hair='#9c5636',hair2='#b56b45',brow='#7a3d28',lip='#c4574f',nose=1.25),
 planter=dict(skin='#f0a88c',a=.122,b=.118,c=.138,jaw=.10,iris='#5f8f6a',hair='#f7efe2',brow='#e9dcc6',lip='#b8433f',nose=1.35),
 judge=dict(skin='#e8ab8c',a=.098,b=.110,c=.155,jaw=.22,iris='#7a6a4a',hair='#efe9f5',brow='#d9d2e6',lip='#b8433f',nose=1.3),
 farmer=dict(skin='#96592f',a=.092,b=.106,c=.142,jaw=.34,iris='#3a2418',hair='#2a1a1c',brow='#24151c',lip='#7d3a30',nose=1.0),
 payer=dict(skin='#bd8050',a=.096,b=.108,c=.138,jaw=.36,iris='#4a2c1a',hair='#2a1a1c',brow='#24151c',lip='#9c4a40',nose=.95),
 writer=dict(skin='#a4683f',a=.094,b=.108,c=.135,jaw=.34,iris='#3a2418',hair='#24151c',brow='#24151c',lip='#8a4034',nose=1.0),
 tia=dict(skin='#c68a5e',a=.105,b=.115,c=.140,jaw=.36,iris='#6b3b22',hair='#33201f',brow='#33201f',lip='#b5484a',nose=.9))
_w=wave.open(os.environ['VOICE']) if os.environ.get('VOICE') else None
if _w:
    SR=_w.getframerate(); _x=np.abs(np.frombuffer(_w.readframes(_w.getnframes()),'<i2').astype(float)[::_w.getnchannels()])
    def voice(t): i=int(t*SR); s=_x[max(0,i-int(.035*SR)):i+int(.035*SR)]; return float(min(1,s.mean()/3200)) if len(s) else 0.
else:
    def voice(t): return 0.
FONT=None
def text(txt,size,loc,c,par=None,rot=(pi/2,0,0),line=9500,align='CENTER'):
    global FONT
    if FONT is None: FONT=bpy.data.fonts.load(os.path.join(HERE,'../fonts/Jost-Bold.ttf'))
    d=bpy.data.curves.new('t','FONT'); d.body=txt; d.font=FONT; d.size=size; d.align_x=align; d.align_y='CENTER'; d.extrude=.0004; o=add('t',d,c,par,line); o.location=loc; o.rotation_euler=rot; return o
def hnd(W,d,n,skin,curl=.4,inward=(0,0,1),s=1.12,spread=.6,point=False):
    """hand whose thumb sits on the `inward` side"""
    d,n=Vector(d).normalized(),Vector(n); n=(n-d*n.dot(d)).normalized(); hand(W,d,n,skin,curl,spread,s,1 if d.cross(n).dot(Vector(inward))>=0 else -1,point=point)
def head(who,p,a=(0,0,0),look=(0,0),lid=.2,up=.4,fr=0,smile=0,op=0,skew=0,q=(0,0,0),sc=1.13,style=None,hat=0,wide=1):
    """p centre, a nod/tilt/turn, q lag of loose things"""
    C=CAST[who]; SK=C['skin']; HA=C['hair']; H=empty(p,a,sc); h=Head(H,SK,a=C['a'],b=C['b'],c=C['c'],jaw=C['jaw']); A=C['a']; style=style or who
    E=dict(priest=(.029,.0275),planter=(.026,.0235),judge=(.026,.023),tia=(.025,.0225)).get(who,(.0255,.0225)); ex=A*.43
    sad=float(np.clip((-fr-.9)/.4,0,1)) if who in('farmer','son','daughter','writer') else 0   # sad: round open eyes, brows in plain sight, inner ends high
    if lid<.6: lid=lid*(1-.85*sad)
    for sx in(-1,1):
        ell((sx*(A+.004),.004,-.012),(.018,.024,.033),SK,H)
        eye(h,sx*ex,.008,E[0]*wide,E[1]*wide,look,C['iris'],float(np.clip(lid,-.08,1)),sx,wing=.006 if who=='tia' else 0,w=1 if who=='tia' else .62)
        u=up+(skew*.5 if sx>0 else 0)
        if who in('priest','planter','judge'): brow(h,sx,ex+.004,.055,.032,u*.8,fr,.020,C['brow'])
        else: brow(h,sx,ex+.002,(.050 if who!='tia' else .060)-.008*sad,.028,u*(1-.95*sad),fr-.35*sad,.0115+.0015*sad,C['brow'])
        if who in('priest','planter','judge','farmer'):
            h.stroke([(sx*ex*.5,-.024),(sx*ex,-.031),(sx*ex*1.5,-.021)],[.001,.003,.001],'#7a4526' if who=='farmer' else '#c07a58',.0025,line=h.id); h.stroke([(sx*.028,-.050),(sx*.044,-.066),(sx*.045,-.084)],[.001,.0030,.001],'#7a4526' if who=='farmer' else '#b96f4e',.0025,line=h.id)
    k=C['nose']; tube([(0,-C['b']*.90,.018),(0,-C['b']*1.08-.006*k,-.010),(0,-C['b']-.026*k,-.032),(0,-C['b']-.004,-.046)],[.009*k,.012*k,.017*k,.010*k],SK,H,line=h.id)
    for sx in(-1,1): ell((sx*.013*k,-C['b']-.008,-.038),(.010*k,.012,.009*k),SK,H,line=h.id)
    mz=-.084 if who!='tia' else -.066; mw=dict(planter=.040,priest=.038).get(who,.030)
    if who=='planter':
        mouth(h,0,-.092,mw*.85,smile,op,lip=C['lip'])
        for sx in(-1,1): tube([(sx*.004,-C['b']-.012,-.060),(sx*.036,-C['b']-.012,-.070),(sx*.076,-.098,-.062-.006*smile),(sx*.110,-.070,-.038-.004*smile)],[.012,.019,.014,.002],HA,H)
    else: mouth(h,0,mz,mw,smile,op,lip=C['lip'],skew=skew)
    # hair, hats
    if style=='priest':
        H2=C['hair2']
        for sx in(-1,1):
            for j in range(5): tube([(sx*(.088+.004*j),.02+.018*j,.10-.01*j),(sx*(.122+.006*j)+q[1]*.05,.015+.02*j,.062-.012*j),(sx*(.128+.004*j)+q[1]*.1,.02+.02*j,.018-.01*j)],[.012,.025,.006],HA if j%2 else H2,H)
            for j in range(6): z=-.030-.017*j; w=.100*h.t(z/h.c)*math.sqrt(max(.05,1-(z/h.c)**2)); tube([(sx*w*.97,-.040-.004*j,z+.022),(sx*(w+.018),-.054-.004*j,z),(sx*(w+.020+.004*j)+q[1]*.08,-.048,z-.030)],[.010,.022,.005],HA if j%2 else H2,H)
            T=np.linspace(0,2*pi,26); tube([(sx*.036+.027*cos(b),h.y(sx*.036,.105)-.013-.010*sin(b),.113+.019*sin(b)) for b in T],.0030,BRASS,H)
        for j,(x,z2,bx) in enumerate([(-.040,.172,-.030),(-.018,.190,-.028),(.008,.196,-.022),(.032,.186,-.012),(.050,.168,.0)]): tube([(x*.9,-.030,.138),(x+.004+q[1]*.1,-.062,.160),(x+bx+q[1]*.30,-.050-q[0]*.15,z2),(x+bx*2.2+q[1]*.45,-.030-q[0]*.2,z2-.012)],[.015,.021,.014,.003],HA if j%2 else H2,H)
        tube([(-.010,h.y(0,.113)-.013,.114),(.010,h.y(0,.113)-.013,.114)],.0030,BRASS,H)
    if style=='planter':
        for sx in(-1,1):
            for j in range(4): tube([(sx*.112,-.028+.01*j,.045-.02*j),(sx*.136,-.02+.01*j,.02-.02*j),(sx*.128,-.03,-.01-.02*j)],[.010,.018,.005],HA,H)
        z=.098+hat; R=empty((0,.0,z),(-.06,.05,0)); R.parent=H; lathe((0,0,0),[(.165,0),(.168,.008),(.120,.014)],INK,sy=.95,par=R); lathe((0,0,.010),[(.112,0),(.106,.10),(.118,.20),(.110,.205),(.0,.207)],INK,sy=.95,par=R); lathe((0,0,.014),[(.1135,0),(.1115,.030)],RED,sy=.95,par=R)
        T=np.linspace(0,2*pi,26); tube([(ex+.031*cos(b),h.y(ex,.008)-.012,.008+.029*sin(b)) for b in T],.0032,BRASS,H)
    if style=='judge':
        ell((0,.030,.070),(.118,.112,.100),HA,H)
        for sx in(-1,1):
            for j in range(8):
                z=.070-.045*j
                for m in(0,1): x=sx*(.112+.026*m+.004*j); tube([(x-.016,-.048+.035*m,z),(x,-.062+.035*m,z-.006),(x+.016,-.048+.035*m,z)],[.016,.021,.016],HA if (j+m)%2 else '#dcd5ea',H)
        for j in range(5): x=(j-2)*.040; tube([(x-.016,-.070+abs(j-2)*.010,.142),(x,-.088+abs(j-2)*.010,.140),(x+.016,-.070+abs(j-2)*.010,.142)],[.016,.021,.016],HA if j%2 else '#dcd5ea',H)
    if style=='farmer':
        ell((0,.022,.072),(.104,.110,.090),HA,H)
        for j in range(4): tube([(-.104,-.030,.052+.018*j),(-.03,-.104+.008*j,.078+.019*j),(.06,-.092+.01*j,.090+.018*j),(.108,.0,.082+.012*j)],[.012,.019,.019,.012],'#e8dcc0' if j%2 else '#cf5a3c',H)
        tube([(.100,.03,.080),(.142+q[1]*.2,.05,.055),(.150+q[1]*.5,.05,-.02+q[0]*.1)],[.012,.020,.010],'#cf5a3c',H)
        for x,z in[(-.030,-.108),(-.012,-.116),(.010,-.117),(.028,-.109),(-.045,-.094),(.044,-.095)]: h.oval(x,z,.0035,.0028,'#5c3420',.0016,line=h.id)
    if style in('payer','boy'):
        ell((0,.026,.058),(A+.010,.112,.104),HA,H)
        for j,(x,z,b) in enumerate([(-.075,.098,-.02),(-.045,.122,-.018),(-.010,.132,.0),(.028,.128,.022),(.062,.108,.030)]): tube([(x*.7,-.045,z+.012),(x+b*.4,-.080,z-.006),(x+b+(x>0)*.01+q[1]*.1,-.070,z-.036)],[.018,.022,.004],HA,H)
    if style=='postman':
        ell((0,.034,.030),(.098,.098,.100),HA,H)
        ell((0,.03,.085),(.118,.120,.075),'#f3d9a0',H)
        for j in range(5): tube([(-.112,-.035,.045+.020*j),(-.03,-.112+.008*j,.075+.022*j),(.07,-.095+.01*j,.105+.018*j),(.118,-.0,.120+.010*j)],[.012,.022,.022,.012],'#f3d9a0' if j%2 else '#e8c27a',H)
    if style in('postman',) or who=='payer':
        for sx in(-1,1): h.stroke([(sx*.002,-.058),(sx*.020,-.062),(sx*.038,-.051)],[.010,.010,.002] if style=='postman' else [.004,.005,.001],INK,.006)
    if style=='tia':
        ell((0,.045,.045),(.125,.118,.14),HA,H); ell((.03+q[1]*.05,.07-q[0]*.06,.215),(.068,.064,.06),HA,H); tube([(-.01,.05,.165),(.03,.05,.17),(.075,.06,.165)],.016,'#e7b04a',H)
        for sx in(-1,1):
            Q=Vector((sx*.114+q[1]*.10,-.006-q[0]*.10,-.055)); ell(Q,(.009,.009,.012),'#f0c45c',H); tube([(sx*.025,-.088,.128),(sx*.075,-.075,.098),(sx*.108,-.035,.035),(sx*.112+q[1]*.05,-.02,-.03)],[.016,.022,.015,.003],HA,H)
    return H,h
def body(who,x,y,coat,z=0,sh=0,w=1,neck=None,hd=(0,0,0),l=(0,0),collar=None,z0=.62):
    """returns the head centre; l = lean"""
    SK=CAST[who]['skin']; x,y=x+l[0],y+l[1]; lathe((x,y+.06,z+z0),[(.24*w,0),(.235*w,.78-z0),(.225*w,.92-z0),(.20*w,1.02-z0+sh),(.10,1.09-z0+sh),(.055,1.12-z0+sh)],coat,sy=.62 if w<1.15 else .72,n=90)
    for sx in(-1,1): ell((x+sx*.185*w,y+.05,z+1.0+sh),(.082,.085,.075),coat,line=ID[0])
    p=Vector((x+hd[1]*.12,y-.02-hd[0]*.12,z+(1.275 if who in('writer','payer','farmer') else 1.30)+sh*.4)); n0=Vector((x,y+.03,z+1.09+sh*.8)); tube([n0,n0.lerp(p,.5),p+Vector((0,.03,-.08))],[.054,.052,.050],SK)
    if collar: lathe((x,y+.035,z+1.085+sh),[(.068,0),(.070,.02),(.063,.042)],collar,sy=.95)
    return p
def arm(who,x,y,sx,W,d,n,coat,z=0,sh=0,w=1,curl=.4,cuff=IVORY,hint=None,inward=None,l=(0,0),point=False,a=.25,b=.23):
    W=Vector(W); d=Vector(d).normalized(); S=Vector((x+l[0]+sx*.20*w,y+l[1]+.04,z+1.0+sh)); hnd(W,d,n,CAST[who]['skin'],curl,inward or (-sx,0,.3),point=point); W2=W-d*.018
    E,dd=sleeve(S,W2,(.066,.056,.040),coat,a,b,hint or (sx*1.0,.1,-.9)); cuff and ell(W2-dd*.004,(.038,.038,.032),cuff)
def envelope(P,r,front=False,k=1,stamp=False,par=None):
    E=empty(P,r); E.parent=par; w,h=.125*k,.080*k; box((0,0,0),(2*w,.004,2*h),IVORY,bev=.002,par=E)
    if front:
        box((0,-.0035,.060*k),(.20*k,.001,.018*k),BLUE2,bev=0,par=E); text('GOVERNMENT',.019*k,(0,-.0045,.060*k),IVORY,E)
        for j in range(3): box((-.045*k,-.003,(.018-.020*j)*k),((.10-.02*j)*k,.001,.004*k),'#8a7d92',bev=0,par=E,line=9501)
    else: mesh('flap',[(-w*.985,-.0035,h*.97),(w*.985,-.0035,h*.97),(0,-.0065,-h*.10)],[(0,2,1)],'#f1dfba',E,smooth=False); ell((0,-.009,-h*.10),(.017*k,.006,.017*k),RED,E); ell((0,-.013,-h*.10),(.010*k,.004,.010*k),'#a81531',E)
    if stamp:
        X=empty((.060*k,-.0045,-.012*k),(0,-.22,0),stamp*k); X.parent=E; T=np.linspace(0,2*pi,40); tube([(.042*cos(b),0,.042*sin(b)) for b in T],.0028,RED,X,line=9502); tube([(.034*cos(b),0,.034*sin(b)) for b in T],.0014,RED,X,line=9502); text('OFFICIAL',.0145,(0,0,0),RED,X,line=9502)
    return E
def book(P,r,k=1,q=True,name=False):
    B=empty(P,r,k); w,hh=.105,.140; box((0,0,0),(2*w,.014,2*hh),BLUE,bev=.003,par=B); box((0,-.008,0),(2*w-.026,.001,2*hh-.026),BRASS,bev=0,par=B); box((0,-.0088,0),(2*w-.032,.001,2*hh-.032),BLUE2,bev=0,par=B)
    box((0,-.0096,.038),(.112,.001,.128),IVORY,bev=0,par=B); lathe((0,-.012,-.022),[(.050,0),(.046,.03),(.018,.058)],'#7c1f3f',sy=.10,par=B); ell((0,-.017,.052),(.025,.005,.027),'#f0a88c',B); box((0,-.0205,.071),(.074,.004,.007),INK,bev=0,par=B); box((0,-.0205,.090),(.046,.004,.036),INK,bev=0,par=B)
    tube([(-.021,-.024,.047),(-.009,-.026,.044),(0,-.026,.048),(.009,-.026,.044),(.021,-.024,.047)],[.0015,.0045,.004,.0045,.0015],'#f7efe2',B)
    for sx in(-1,1): box((sx*.0095,-.0235,.061),(.010,.001,.0032),INK,bev=0,par=B)
    ell((.034,-.020,.004),(.017,.004,.018),BRASS,B); text('BY',.017,(-.062,-.0105,-.070),IVORY,B); box((.018,-.0100,-.077),(.115,.001,.0028),IVORY,bev=0,par=B)
    if q: text('?',.036,(.018,-.0108,-.056),'#ffd35e',B)
    return B
IND,IND2='#2f56c8','#1f3f9f'
def mirror(P,r,k=1,face=0.,name=False):
    B=empty(P,r,k); w,hh=.115,.160; box((0,0,0),(2*w,.018,2*hh),IND2,bev=.004,par=B); box((0,-.0095,0),(2*w-.014,.001,2*hh-.014),BRASS,bev=0,par=B); box((0,-.0103,0),(2*w-.020,.001,2*hh-.020),IND,bev=0,par=B)
    text('THE INDIGO',.024,(0,-.0125,.132),IVORY,B); text('MIRROR',.034,(0,-.0125,.103),IVORY,B); T=np.linspace(0,2*pi,44); tube([(.074*cos(b),-.014,-.012+.092*sin(b)) for b in T],.0065,BRASS,B); ell((0,-.0125,-.012),(.072,.002,.090),'#cfe3f5',B)
    if face>.05:
        q=face; lathe((0,-.0155,-.012-.082*q),[(.050*q,0),(.044*q,.022*q),(.016*q,.046*q)],'#7c1f3f',sy=.06,par=B); ell((0,-.019,-.020+.0*q),(.028*q,.004,.030*q),'#f0a88c',B); box((0,-.023,.002*q),(.076*q,.003,.007*q),INK,bev=0,par=B); box((0,-.023,.022*q),(.048*q,.003,.036*q),INK,bev=0,par=B); tube([(-.023*q,-.026,-.027),(-.010*q,-.028,-.031),(0,-.028,-.026),(.010*q,-.028,-.031),(.023*q,-.026,-.027)],[.0015,.0048,.004,.0048,.0015],'#f7efe2',B)
        for sx in(-1,1): ell((sx*.0105*q,-.0245,-.010),(.0055*q,.001,.0065*q),'#fff8f0',B); ell((sx*.0105*q,-.0258,-.010),(.0026*q,.001,.0034*q),INK,B)
    else:
        for x,l in((-.030,.055),(-.012,.030)): tube([(x-l*.35,-.016,-.012-l*.6),(x+l*.45,-.016,-.012+l*.8)],.0042,'#ffffff',B)
    text('BY',.019,(-.066,-.0125,-.132),IVORY,B); box((.022,-.0115,-.139),(.125,.001,.003),IVORY,bev=0,par=B); return B
COIN=[None]
def coin(P,r,par=None):
    if COIN[0] is None:
        o=lathe((0,0,-.005),[(.0,0),(.036,0),(.040,.0015),(.040,.0085),(.036,.010),(.029,.0102),(.028,.0085),(.0,.0085)],SILVER,n=28); COIN[0]=o.data; COIN[0].use_fake_user=True; bpy.data.objects.remove(o)
    o=bpy.data.objects.new('coin',COIN[0]); bpy.context.collection.objects.link(o); ID[0]+=1; o.pass_index=ID[0]; o.location=P; o.rotation_euler=r; o.parent=par; return o
def sweep(cam,q,c,c2):
    """a big sheet of cloth flying past the lens hides each change of place. q -1..1, 0 = covers everything"""
    if abs(q)>=1: return
    bpy.context.view_layer.update(); M=cam.matrix_world; D=.42; w=.30
    def f(u,v): return M@Vector((q*.45+(u-.5)*w*1.35+.03*sin(v*7+q*5),(v-.5)*.46,-D+.018*sin(u*19+v*5+q*8)+.012*sin(u*8-v*9)))
    surf('sweep',f,60,40,c); 
