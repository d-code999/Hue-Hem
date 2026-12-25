"""The three scenes in the priest's study, simple version. VOICE=voice.wav python opening.py SHOT OUT scale% first last step   SHOT: open, read, reveal"""
import sys; SHOT=sys.argv.pop(1)
import study as S
from study import *
import people as Q
from people import body,head,arm,mirror,envelope,voice,IND,IND2,IVORY
S.mirror=mirror; S.MIRROR=True; OUT=sys.argv[1]; IP=lambda t,*k:float(np.interp(t,*zip(*k)))
def d_open(t):
    u=IP(t,(0,0),(1.0,.75),(1.9,1.35),(3.1,2.15),(3.35,2.36),(4.0,2.75),(4.7,2.0),(5.8,1.5)); S.priest(u); S.postman(IP(t,(0,8.2),(5.8,9.2)),.34); S.bars(IP(t,(3.1,2.10),(3.24,2.26),(3.9,2.80),(4.12,3.03)))
    k=float(K(t,(4.75,.0),(5.25,.22),(5.72,1)))   # blue comes out of the envelope and fills the picture
    if k>.01:
        P,r=S.env_at(u); c0=P+Vector((0,-.05,.075))
        for i in range(9): a=i/8*pi; q=min(1,k*2.2); R=.30*q; w=c0+Vector((cos(a)*R,-.06*q,sin(a)*R*.9)); tube([c0,c0.lerp(w,.5)+Vector((0,-.02,.03*q)),w],[.010+.05*k,.020+.10*k,.012+.12*k],IND)
        ell(c0+Vector((0,-.10,.0)),(.05+.42*k,.02,.05+.42*k),IND) if k>.25 else None
    j=.010*math.exp(-(t-3.26)*9)*sin((t-3.26)*60) if t>3.26 else 0
    return Vector(K(t,(0,(.09,-1.50,1.30)),(3.1,(.08,-1.36,1.30)),(4.0,(.07,-1.34,1.30)),(5.8,(.02,-1.10,1.26))))+Vector((0,0,j)),Vector(K(t,(0,(.11,0,1.26)),(4.0,(.09,0,1.26)),(5.8,(.0,0,1.18))))+Vector((0,0,j))
def d_reveal(t):
    S.priest(IP(t,(105.8,1.0),(107.2,1.6),(109.6,1.95),(111.3,1.7))); S.postman(IP(t,(105.8,8.3),(109.3,9.2),(109.75,9.5),(110.3,10.05),(111.3,10.3)),.36)
    return Vector(K(t,(105.8,(.06,-1.46,1.30)),(107.6,(.08,-1.42,1.30)),(109.4,(.30,-1.05,1.30)),(110.0,(.34,-.62,1.32)),(111.3,(.35,-.55,1.32)))),Vector(K(t,(105.8,(.08,0,1.25)),(107.6,(.10,0,1.25)),(109.4,(.29,.2,1.27)),(110.0,(.355,.4,1.27)),(111.3,(.36,.4,1.275))))
def d_read(t):
    COAT='#352c52'; s2=min(1,voice(t)*1.5) if 81.9<t<84.0 else 0; det=float(K(t,(81.6,0),(82.2,1)))
    a=np.array(K(t,(79.3,(.20,.0,.0)),(80.8,(.24,.05,.0)),(81.6,(.10,.05,.0)),(82.25,(-.08,.0,.0)),(83.4,(-.10,-.04,.0)),(84.4,(.05,.0,-.25)),(85.4,(.05,.0,.25)),(86.2,(-.08,.03,.0)),(88.2,(-.10,-.03,.05)))); sh=.03*det*s2
    p=body('priest',0,0,COAT,sh=sh,hd=a,collar=IVORY)
    for sx in(-1,1): q=Vector((sx*.022,-.045,1.095+sh)); tube([q,q+Vector((sx*.006,-.035,-.05)),q+Vector((sx*.010,-.055,-.115))],[.013,.017,.020],IVORY)
    rd=((t-79.4)*1.6)%1; H,h=head('priest',p,a,K(t,(79.3,(0,-.85)),(81.5,(0,-.85)),(82.0,(0,.05)),(84.3,(0,.05)),(84.5,(-.8,-.5)),(85.1,(-.8,-.5)),(85.3,(.8,-.5)),(85.8,(.6,-.3)),(86.1,(0,.05))) if t>81.5 else (.7-1.4*rd,-.85),max(blink(t,81.7,84.2,86.0,87.4),.12),float(K(t,(79.3,.9),(81.6,1.0),(82.2,.9),(86,1.1))),float(K(t,(79.3,-1.0),(81.6,-1.6),(82.2,.5),(84.4,-.2))),float(K(t,(79.3,-.2),(81.5,-.8),(82.3,.2),(84.5,.8),(86,1.3))),max(s2,float(K(t,(85.9,0),(86.3,.45)))),q=(0,0,0))
    if 80.2<t<82.4: z=-.02-.10*float(K(t,(80.4,0),(82.2,1))); ell((-.060,h.y(-.060,z)-.004,z),(.009,.005,.014),'#d9f2ff',H)
    hold=float(K(t,(84.1,0),(84.5,1))); P=Vector(K(t,(79.3,(0,-.33,1.03)),(81.5,(0,-.33,1.02)),(82.1,(0,-.36,.98)),(83.3,(0,-.42,1.02)),(84.1,(0,-.42,1.02)),(84.6,(0,-.40,.86)))); r=K(t,(79.3,(-.06,0,-.02)),(81.5,(-.15,0,.02)),(82.2,(-.05,0,.0)),(84.1,(-.05,0,0)),(84.6,(-1.4,0,0)))
    if t<84.6: mirror(P,r,.92)
    for i in range(14):   # he prints it: two piles jump up
        for sx in(-1,1):
            t0=84.45+.055*i+(.05 if sx>0 else 0); u=t-t0
            if u>0 and (t<85.6 or i<14-int((t-85.6)*5)): d=max(0,1-u/.12); box((sx*.27+.006*sin(i*2.3),-.42,.838+i*.020+d*.10),(.19,.15,.018),[IND,IND2][i%2],rot=(0,0,.05*sin(i*1.7)),bev=.003)
    G=random.Random(6)
    for i in range(34):   # and posts it: envelopes to everywhere
        t0=85.55+.075*i; u=(t-t0)/.95; sx=1 if i%2 else -1; an=G.uniform(.05,1.25); sp=G.uniform(1.1,1.7); g=G.uniform(-1,1)
        if 0<u<1: q=u**1.3; envelope(Vector((sx*(.20+cos(an)*sp*q),-.42-1.1*q*G.random(),.98+sin(an)*sp*.95*q+.10*sin(pi*u))),(.3+g*3*u,.3*g+sx*2*u,g*2*u),False,.85)
        else: G.random()
    for sx in(-1,1):
        th=float(K(t,(85.4,0),(85.8,1))); f=.05*sin(t*11+sx)*th; W=P+Vector((sx*.145,.04,-.10)) if t<84.35 else Vector((sx*.19,-.26,.93)).lerp(Vector((sx*.27,-.20,1.12+f)),th); arm('priest',0,-.02,sx,W,(-sx*.30,-.05,.95) if t<84.35 else Vector((-sx*.3,-.8,.1)).lerp(Vector((sx*.45,-.35,.9)),th),(0,-1,.1),COAT,sh=sh,curl=.12 if t<84.35 else .25)
    return Vector(K(t,(79.3,(0,-1.22,1.16)),(81.0,(0,-1.52,1.26)),(82.3,(0,-1.42,1.26)),(84.2,(0,-1.36,1.26)),(85.4,(0,-1.78,1.32)),(88.2,(0,-1.95,1.34)))),Vector(K(t,(79.3,(0,0,1.05)),(81.0,(0,0,1.20)),(84.2,(0,0,1.19)),(85.4,(0,0,1.17)),(88.2,(0,0,1.24))))
SW=[(5.72,IND),(88.05,IVORY),(106.0,IND),(111.0,'#2f9a90')]
def draw(n):
    t=n/12; c,a=globals()['d_'+SHOT](t); aim(S.cam,c,a)
    for q,k in SW:
        if abs(t-q)<.30: sweep(S.cam,(t-q)/.30,k,k)
    D=-c.y; d=f'{OUT}/{n:04d}'; os.makedirs(d,exist_ok=True); json.dump(dict(shadow=[.42,.36,.72],far=[D+.45,D+2.3],fart=[.17,.21,.55],fara=.50,near=D+.22,ray=0,vig=.42),open(d+'/look.json','w'))
if __name__=='__main__':
    x=[int(v) for v in sys.argv[2:6]]; film(OUT,range(x[1],x[2]+1,x[3]),draw,x[0],int(os.environ.get('SPP',10)),int(os.environ.get('TH',1)))
