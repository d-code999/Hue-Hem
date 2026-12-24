"""The cast of "Five places, one pair of jeans". Draws one whole figure per pose. Nothing here is a part that rotates: each pose is modelled as one clothed body,
seen by the camera, then traced into colour shapes and ink lines. python figure.py k n  -> cels_k.json (every n-th drawing)"""
import sys,json,numpy as np
from scipy import ndimage as nd
from skimage import measure
import os
M=json.load(open(os.environ.get('MOTION','motion.json')));X={k:np.array(v) for k,v in M['X'].items()};Q={k:np.array(v) for k,v in M['Q'].items()}
for k in X:X[k][:,0]-=np.array(M.get('x',[0]*len(X[k])))   # the sheet follows her; the film moves her through the world
SC=float(sys.argv[3]) if len(sys.argv)>3 else 600.;x_,y_,z_=np.eye(3)
n_=lambda v:v/(np.linalg.norm(v)+1e-9)
def cone(p,a,b,r1,r2,flat=None):   # tapered limb; flat=(axis,k) squeezes it
    if flat is not None:
        ax,k=flat;f=lambda q:q+np.multiply.outer(q@ax,ax)*(1/k-1);p,a,b=f(p),f(a),f(b)
    ba=b-a;pa=p-a;l=ba@ba+1e-9;h=np.clip(pa@ba/l,0,1);return np.linalg.norm(pa-h[:,None]*ba,axis=1)-(r1+(r2-r1)*h)
def ell(p,c,F,r):
    q=(p-c)@F;r=np.array(r);k0=np.linalg.norm(q/r,axis=1);k1=np.linalg.norm(q/(r*r),axis=1)+1e-9;return k0*(k0-1)/k1
def rbox(p,c,F,h,r):
    q=np.abs((p-c)@F)-np.array(h)+r;return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-r
def U(k,*d):
    o=d[0]
    for e in d[1:]:h=np.clip(.5+.5*(e-o)/k,0,1);o=e*(1-h)+o*h-k*h*(1-h)
    return o
NAMES=['skin','jean','jacket','shirt','shoe','sole','cuff','hat','band','hair','white','dark','lidc','cheek','belt','tee','skinL','top','trim','lip','gold','sari','border','shawl','grey','glass','bag','suit','suitd','trou','tie','stache','tongue','lipd','flower','top2','trim2']
ID={n:i+1 for i,n in enumerate(NAMES)}
# each top: torso (rx,rz) at chest / waist / hem, hem drop below the hip, sleeve radii, how far the sleeve reaches (0 shoulder, 1 elbow, 2 wrist)
FIT=dict(
 blazer=dict(ch=(.172,.128),wa=(.140,.112),he=(.190,.150),drop=.12,sl=(.064,.055,.047),reach=1.86,neck='v'),
 kurta =dict(ch=(.158,.118),wa=(.138,.112),he=(.212,.170),drop=.33,sl=(.054,.047,.046),reach=1.60,neck='slit'),
 sweater=dict(ch=(.196,.152),wa=(.198,.160),he=(.186,.150),drop=.085,sl=(.082,.080,.066),reach=1.95,neck='roll'),
 shirt =dict(ch=(.164,.124),wa=(.142,.116),he=(.150,.122),drop=-.055,sl=(.062,.060,.056),reach=1.18,neck='collar'),
 silk  =dict(ch=(.154,.118),wa=(.128,.104),he=(.152,.124),drop=-.02,sl=(.062,.066,.072),reach=.55,neck='wrap'))
def tube(p,o,F,prof,y0,y1):    # soft cloth tube: prof=[(height,rx,rz)...] in the body's own frame
    q=(p-o)@F;h=np.array([a for a,_,_ in prof]);rx=np.interp(q[:,1],h,[b for _,b,_ in prof]);rz=np.interp(q[:,1],h,[c for _,_,c in prof])
    k=np.sqrt((q[:,0]/rx)**2+(q[:,2]/rz)**2)+1e-6;d=(k-1)*np.minimum(rx,rz);return np.maximum(d*.86,np.maximum(y0-q[:,1],q[:,1]-y1))
def woman(i,outfit='blazer',sis=False,style=None,legs=True):
    P={k:v[i].copy() for k,v in X.items()};q={k:v[i] for k,v in Q.items()};hem=np.array(M['hem'][i]);hl=np.array(M['hair'][i]);G=[];T=FIT[outfit]
    hp=P['Hips'];hR=q['Hips'];cR=q['Spine1'];hd=q['Head'];sp=P['Spine1'];up=n_(sp-hp)
    fr=lambda R:(lambda x:np.stack([x,up,n_(np.cross(x,up))],1))(n_(np.cross(up,R[:,2])));hipF,chF=fr(hR),fr(cR)
    mid=(P['LeftArm']+P['RightArm'])/2                      # a narrower frame than the recorded man's: whole arms move in together
    for s in('Left','Right'):
        d=(P[s+'Arm']-mid)*-.13
        for k in('Arm','ForeArm','Hand','FingerBase'):P[s+k]=P[s+k]+d
        d=(P[s+'UpLeg']-hp)*[1,0,1]*.06;P[s+'UpLeg']=P[s+'UpLeg']+d
    for s in('Left','Right'):
        a,b,c=P[s+'UpLeg'],P[s+'Leg'],P[s+'Foot'];t=P[s+'ToeBase'];a=a+up*.02;d=hem*.08;d[1]=0;ank=c+n_(b-c)*.045+d;fw=n_((t-c)*[1,0,1])
        G.append((s+'leg',lambda p,a=a,b=b,ank=ank,fw=fw:U(.05,cone(p,a,b,.094,.064),cone(p,b,ank+fw*.010,.064,.066)),
          lambda p,b=b,ank=ank:np.where((p-b)@(ank-b)/((ank-b)@(ank-b))>.88,ID['cuff'],ID['jean']),[a,b,ank],.14))
        he=c-fw*.032;he[1]=max(c[1]-.045,.043);to=t+fw*.060;to[1]=max(t[1]-.014,.033);md=(c+t)/2;md[1]=max(md[1],.046)
        def sh(p,he=he,to=to):
            l=(to-he);h=np.clip((p-he)@l/(l@l),0,1);return np.where((p[:,1]-(he[1]+h*l[1]))<-.018,ID['sole'],ID['shoe'])
        G.append((s+'shoe',lambda p,he=he,to=to,md=md,c=c:U(.03,cone(p,he,md,.042,.044),cone(p,md,to,.045,.036),cone(p,he+y_*.03,c+y_*.01,.040,.044)),sh,[he,to,c+y_*.05],.08))
        G.append((s+'ankle',lambda p,c=c,ank=ank:cone(p,c,ank,.036,.040),lambda p:np.full(len(p),ID['skin']),[c,ank],.05))
    pel=hp
    if not legs:G.clear()
    G.append(('pelvis',lambda p:U(.06,ell(p,pel-up*.02,hipF,(.156,.12,.122)),cone(p,P['LeftUpLeg']+up*.01,P['LeftUpLeg']-up*.10,.096,.086),cone(p,P['RightUpLeg']+up*.01,P['RightUpLeg']-up*.10,.096,.086),tube(p,pel,hipF,[(.0,.150,.118),(.06,.142,.114),(.125,.124,.102)],-.02,.125)),
      lambda p:np.where((p-pel)@up>.092,ID['belt'],ID['jean']),[pel+up*.1,P['LeftUpLeg']-up*.1,P['RightUpLeg']-up*.1],.2))
    sl,sr=P['LeftArm'],P['RightArm'];cs=(sl+sr)/2;nk=cs+up*.070;o=hp+hem*.7*[1,0,1];H=(cs-o)@up;yc=H*.66;yw=H*.38;yl=-T['drop'];bF=np.stack([n_(chF[:,0]*.5+hipF[:,0]*.5),up,n_(chF[:,2]*.5+hipF[:,2]*.5)],1)
    prof=[(yl,*T['he']),((yl+yw)/2 if outfit=='kurta' else yw*.2+yl*.8,*((T['he'][0]*.55+T['wa'][0]*.45,T['he'][1]*.55+T['wa'][1]*.45))),(yw,*T['wa']),(yc,*T['ch']),(H*.93,T['ch'][0]*.86,T['ch'][1]*.80),(H+.05,.075,.07)]
    r0=T['sl'][0]
    def body(p):return U(.05,tube(p,o,bF,prof,yl,H+.035),cone(p,nk-up*.020,sl-up*.052,.050,r0*.93),cone(p,nk-up*.020,sr-up*.052,.050,r0*.93))
    def bp(p):
        q=(p-o)@bF;u,v,z=q[:,0],(q[:,1]-yl)/(H-yl),q[:,2];y=q[:,1];f=z>0;a=np.abs(u);c=np.full(len(p),ID['top'])
        if outfit=='blazer':
            w=np.clip((y-yw*.9)/(H-yw*.9),0,1.2)*.066;c[f&(a<w)]=ID['shirt'];c[f&(a>=w)&(a<w+.030)&(y>yw*1.05)]=ID['trim'];c[f&(a>.075)&(a<.150)&(np.abs(y+.005)<.011)]=ID['trim'];c[f&(np.abs(u+.004)<.0035)&(y<yw*.9)]=ID['trim'];c[f&((u+.012)**2+(y-yw*.62)**2<.0075**2)]=ID['gold']
        if outfit=='kurta':
            n=np.sqrt((u/.062)**2+((y-H*1.02)/.075)**2);c[f&(n<1)]=ID['skin'];c[f&(n>=1)&(n<1.30)]=ID['trim'];c[f&(a<.0085)&(y>H*.60)&(y<H*.92)]=ID['trim'];c[y<yl+.030]=ID['trim'];c[(np.abs(a-.150)<.004)&(y<.0)&(np.abs(z)<.09)]=ID['dark']
            fl=((u*14+np.round(y*11)*.5)%1-.5)**2+((y*11)%1-.5)**2;c[(fl<.012)&(c==ID['top'])]=ID['gold']
        if outfit=='sweater':
            c[(y<yl+.038)]=ID['trim'];c[(np.abs(((u*13+.5)%1)-.5)<.07)&f&(y>yl+.05)&(y<H*.86)&(np.abs(((y*22)%1)-.5)<.30)]=ID['trim']
        if outfit=='shirt':
            w=np.clip((y-H*.66)/(H*.34),0,1.2)*.046;c[f&(a<w)]=ID['skin'];c[f&(a>=w)&(a<w+.030)&(y>H*.74)]=ID['trim'];c[f&(a<.0040)&(y<H*.66)]=ID['trim'];c[f&(a<.006)&(np.abs(((y*13)%1)-.5)<.09)&(y<H*.66)]=ID['dark'];c[(y<yl+.0)]=ID['belt']
        if outfit=='silk':
            e=u-.055+(y-yw)*.0;w=np.clip((y-H*.50)/(H*.5),0,1.2)*.062;c[f&(a<w)]=ID['skin'];l=np.abs((u+.05)-(H*.62-y)*.42);c[f&(l<.0045)&(y<H*.62)&(y>yw*.9)]=ID['trim'];c[(np.abs(y-yw*.86)<.013)]=ID['trim']
        return c
    G.append(('body',body,bp,[sl,sr,o+up*yl,sp],.30))
    if outfit=='roll' or T['neck']=='roll':G.append(('roll',lambda p:cone(p,cs+up*.045,cs+up*.095,.072,.066),lambda p:np.full(len(p),ID['trim']),[cs,cs+up*.11],.09))
    r1,r2,r3=T['sl'];rc=T['reach']
    for s in('Left','Right'):
        a,b,c=P[s+'Arm']-up*.040,P[s+'ForeArm'],P[s+'Hand'];sd=1 if s=='Left' else -1
        G.append((s+'skinarm',lambda p,a=a,b=b,c=c:U(.03,cone(p,a,b,.042,.036),cone(p,b,c,.036,.027)),lambda p:np.full(len(p),ID['skin']),[a,b,c],.06))
        if rc>=1:
            e=b+(c-b)*(rc-1);G.append((s+'sleeve',lambda p,a=a,b=b,e=e:U(.045,cone(p,a,b,r1,r2),cone(p,b,e,r2,r3)),lambda p,b=b,e=e:np.where(((p-b)@(e-b)/((e-b)@(e-b)+1e-9)>(.86 if rc>1.3 else .55))&(np.linalg.norm(p-e,axis=1)<.095),ID['trim'],ID['top']),[a,b,e],.10))
        else:
            e=a+(b-a)*rc;G.append((s+'sleeve',lambda p,a=a,e=e:np.maximum(cone(p,a,e+(e-a)*.4,r1,r3*1.1),(p-e)@n_(e-a)),lambda p,e=e,a=a:np.where((p-e)@n_(e-a)>-.016,ID['trim'],ID['top']),[a,e],.10))
        hand_(G,s,c,b,chF,sd,.90)
    neck_head(G,P,cs,up,chF,hd,hl,M['gaze'][i],M['lid'][i],fx(i),style or ('bob' if sis else 'bun'))
    return G,P,cs
def hand_(G,s,c,b,chF,sd,k_=1.):
    d=n_(c-b);d=n_(d+np.array([0,-.55,0]));f=n_(chF[:,2]-d*(chF[:,2]@d));sdv=np.cross(d,f)
    def hand(p):
        p=c+(p-c)/k_;s_=sdv*sd;o=[ell(p,c+d*.043,np.stack([s_,d,f],1),(.018,.048,.035))]
        for j in range(4):
            k=c+d*(.080-.004*abs(j-1.2))+f*(.031-.021*j);m=k+d*.036+s_*.004;e=m+d*.024-f*(.008+.004*j);o.append(np.minimum(cone(p,k,m,.0118,.0108),cone(p,m,e,.0108,.0085)))
        o.append(cone(p,c+d*.026+f*.026,c+d*.072+f*.050,.0125,.009));return U(.006,*o)*k_
    G.append((s+'hand',hand,lambda p:np.full(len(p),ID['skin']),[c,c+d*.15],.09))
FX=dict(brow=0.,frown=0.,eye=1.,open=0.,wide=.5,smile=.5,puff=0.)
def fx(i):
    f=dict(FX);f.update({k:v[i] for k,v in M.get('face',{}).items()});return f
def paint_face(o,x,y,z,gz,lid,F,ec,eh,mc,man=False):
    """Eyes, brows and mouth. ec=(x,y) of an eye, eh=(half width, half height), mc=mouth centre height"""
    f=z>.02;ax=np.abs(x);es=F['eye'];ew,eh_=eh[0]*(.55+.45*es),eh[1]*es
    o[f&(((ax-.058)/.022)**2+((y-ec[1]+.054)/.013)**2<1)]=ID['cheek']
    ex=ax-ec[0];ey=y-ec[1]-ex*(.0 if man else .10);e=f&((ex/ew)**2+(ey/eh_)**2<1);o[e]=ID['white'];px=x-np.sign(x)*ec[0]-gz*.014;r=.0145/max(1,es)**.6
    o[e&(px**2+(ey+.002+.015*np.clip(lid-.3,0,.7))**2<r*r)]=ID['dark'];o[e&((px-.005)**2+(ey-.005)**2<.0040**2)]=ID['white']
    lt=eh_*(1-2*lid);o[e&(ey>lt)]=ID['lidc'];ln=f&((ex/(ew+.004))**2+(ey/(eh_+.0035))**2<1);o[ln&(np.abs(ey-lt)<(.0030 if man else .0046))]=ID['dark']
    if lid<.12:o[f&(np.abs((ex/ew)**2+(ey/eh_)**2-1)<.16)]=ID['dark']
    if not man:o[f&(ex>ew*.68)&(ex<ew*1.36)&(np.abs(ey-lt-.020*(1-lid*1.4)-(ex-.034)*.55)<.0036)]=ID['dark']
    by=ec[1]+.050+.018*F['brow']+(es-1)*.03-.0026*((ax-.040)/.012)**2-F['frown']*np.clip(.062-ax,0,.05)*.55;o[f&(np.abs(ax-.044)<.030)&(np.abs(y-by)<(.0110 if man else .0068))]=ID['stache' if man else 'hair']
    w=.013+.026*F['wide'];h=(.078 if man else .052)*F['open'];cu=(F['smile']-.5)*2;x0=.004;u=(x-x0)/w;top=mc+cu*.016*(u*u-.35)+h*.35+.004*cu*u;m=(z>.03)&(np.abs(u)<1);arch=np.sqrt(np.clip(1-u*u,0,1))
    if h<.004:
        o[m&(np.abs(y-top)<.0080*(1-u*u)+.0012)]=ID['skin'] if man else ID['lip'];o[(z>.03)&(np.abs(u)<1.18)&(np.abs(y-(mc+cu*.016*(u*u-.35)+.004*cu*u+(.0018*np.sin(x*210) if F['smile']<.3 else 0)))<.0018)]=ID['dark']
    else:
        lo=top-h*arch*1.0;hi=top+.004*arch;L_=.0066
        o[(z>.03)&(np.abs(u)<1+.10)&(y<top+(L_+.004)*np.sqrt(np.clip(1-(u/1.1)**2,0,1)))&(y>top-(h+L_)*np.sqrt(np.clip(1-(u/1.1)**2,0,1)))]=ID['cheek'] if man else ID['lip']
        i_=m&(y<hi)&(y>lo);o[i_]=ID['dark'];o[i_&(y>top-min(.012,h*.34))&(np.abs(u)<.82)]=ID['white'];o[i_&(y<top-h*.66)&(((x-x0)/(w*.7))**2+((y-(top-h*1.02))/(h*.42))**2<1)]=ID['tongue']
    return o
def neck_head(G,P,cs,up,chF,hd,hl,gz,lid,F,style='bun'):
    hb=cs+up*.052+chF[:,2]*.012;hc=hb+y_*.205+hd[:,2]*.020;HS=1.16;sk=lambda p:np.full(len(p),ID['skin']);hm=ID['hair'];hr=lambda p:np.full(len(p),hm)
    G.append(('neck',lambda p:cone(p,cs-up*.01,hb+y_*.08,.050,.045),sk,[cs,hb+y_*.07],.07))
    jaw=F['open']*.020;pf=.016*F['puff'];L0=lambda x,y,z:hc+hd@np.array([x,y,z]);L=lambda x,y,z:hc+hd@np.array([x,y,z])*HS
    def h0(p):return U(.018,U(.05,ell(p,L0(0,.03,-.008),hd,(.098,.122,.114)),ell(p,L0(0,-.058-jaw,.026),hd,(.070+pf,.082,.076+pf*.4))),
        U(.016,cone(p,L0(0,.012,.104),L0(0,-.028,.124),.009,.015),ell(p,L0(.011,-.032,.118),hd,(.010,.009,.012)),ell(p,L0(-.011,-.032,.118),hd,(.010,.009,.012))),
        ell(p,L0(.098,-.008,-.004),hd,(.011,.028,.020)),ell(p,L0(-.098,-.008,-.004),hd,(.011,.028,.020)))
    man=style=='crop'
    def face(p):
        x,y,z=((p-hc)@hd/HS).T;return paint_face(np.full(len(p),ID['skin']),x,y,z,gz,lid,F,(.043,.016),(.029,.0265) if man else (.032,.0285),-.079,man)
    G.append(('head',lambda p:HS*h0(hc+(p-hc)/HS),face,[L(0,.1,0),L(0,-.15,.03),L(0,0,.15),L(0,0,-.1)],.10))
    hs=hl*.45;N=lambda p:hc+(p-hc)/HS
    def hairs(p):
        q=(N(p)-hc)@hd;y=q[:,1];big=style=='bob';cap=ell(N(p),L0(0,.034,-.022),hd,(.128,.134,.128) if big else (.116,.130,.122));fc=ell(N(p),L0(.012,-.040,.125),hd,(.088,.122,.118));cap=np.maximum(np.maximum(cap,-fc),-(y+.070))
        o=[cap]
        if big:   # straight bob with a blunt fringe
            o=[np.maximum(cap,-(y+.0)),np.maximum(rbox(N(p),L0(0,-.030,-.030),hd,(.128,.115,.110),.050),-fc),ell(N(p),L0(0,.086,.068),hd,(.088,.030,.054))]
        elif style=='crop':o=[np.maximum(cap,-(y-.035)),ell(N(p),L0(-.040,.118,.050),hd,(.070,.040,.060)),ell(N(p),L0(.035,.130,.030),hd,(.070,.042,.065)),ell(N(p),L0(0,.128,-.040),hd,(.090,.044,.080))]
        else:o.append(ell(N(p),L0(-.050,.088,.070),hd,(.062,.034,.050)))
        return HS*U(.016,*o)
    G.append(('hair',hairs,hr,[L(.13,.1,0),L(-.13,.1,0),L(0,.15,.05),L(0,-.15,-.14),L(0,0,.1)],.09))
    if style=='puffs':
        for m in(-1,1):
            c=L(.098*m,.150,-.030)+hs*.7;G.append((f'puff{m}',lambda p,c=c:U(.02,np.linalg.norm(p-c,axis=1)-.062,np.linalg.norm(p-c-np.array([.012*1,.030,0]),axis=1)-.050),hr,[c],.12));G.append((f'band{m}',lambda p,m=m:ell(p,L(.080*m,.122,-.022),hd,(.034,.026,.034)),lambda p:np.full(len(p),ID['band']),[L(.080*m,.122,-.022)],.05))
    if style=='bun':
        bn=[L(*c)+hs*w for c,w in(((0,.185,-.050),.35),((.036,.200,-.062),.5),((-.036,.196,-.066),.5),((.004,.232,-.052),.7))]
        G.append(('bun',lambda p:U(.012,*[np.linalg.norm(p-c,axis=1)-r for c,r in zip(bn,(.062,.048,.048,.042))]),hr,bn,.08))
        G.append(('tie',lambda p:ell(p,L(0,.142,-.042),hd,(.052,.016,.050)),lambda p:np.full(len(p),ID['band']),[L(0,.142,-.042)],.07))
    for m in(-1,1):
        if style=='bun':
            a=L(.094*m,.030,.036);b=L(.104*m,-.050,.046)+hs*.5;c=L(.092*m,-.106,.050)+hs*1.2
            G.append((f'lock{m}',lambda p,a=a,b=b,c=c:U(.02,cone(p,a,b,.017,.014),cone(p,b,c,.014,.005)),hr,[a,b,c],.03))
        e=L(.108*m,-.072,-.004)+hs*1.0
        if style=='bun':G.append((f'hoop{m}',lambda p,e=e:np.hypot(np.hypot((p-e)[:,1],(p-e)@hd[:,2])-.026,(p-e)@hd[:,0])-.0052,lambda p:np.full(len(p),ID['gold']),[e],.045))
def boss(i):
    """A large square man on small feet who is always very sure of himself."""
    P={k:v[i].copy() for k,v in X.items()};q={k:v[i] for k,v in Q.items()};hem=np.array(M['hem'][i]);G=[];F=fx(i);full=lambda n:(lambda p:np.full(len(p),ID[n]))
    hp=P['Hips'];up=n_(P['Spine1']-hp);cx=n_(np.cross(up,q['Spine1'][:,2]));cF=np.stack([cx,up,n_(np.cross(cx,up))],1);hx=n_(np.cross(up,q['Hips'][:,2]));hF=np.stack([hx,up,n_(np.cross(hx,up))],1)
    for s in('Left','Right'):
        sd=1 if s=='Left' else -1
        for k in('Arm','ForeArm','Hand'):P[s+k]=P[s+k]+cF[:,0]*sd*.085-up*.03
        a,b,c=P[s+'UpLeg'],P[s+'Leg'],P[s+'Foot'];t=P[s+'ToeBase'];fw=n_((t-c)*[1,0,1]);ank=c+n_(b-c)*.02
        G.append((s+'leg',lambda p,a=a,b=b,ank=ank:U(.05,cone(p,a,b,.112,.080),cone(p,b,ank,.080,.066)),full('trou'),[a,b,ank],.15))
        he=c-fw*.03;he[1]=max(c[1]-.045,.045);to=t+fw*.08;to[1]=max(t[1]-.012,.036)
        G.append((s+'shoe',lambda p,he=he,to=to:cone(p,he,to,.052,.042),full('belt'),[he,to],.08))
    cs=(P['LeftArm']+P['RightArm'])/2;o=hp+hem*.5*[1,0,1];H=(cs-o)@up;be=o+up*H*.36+cF[:,2]*.075
    pr=[(-.17,.238,.195),(0.,.262,.215),(H*.36,.270,.215),(H*.72,.262,.180),(H*.96,.215,.135),(H+.07,.085,.08)]
    def body(p):return U(.06,tube(p,o,cF,pr,-.17,H+.05),ell(p,be,cF,(.215,.22,.170)),cone(p,cs+up*.05,P['LeftArm']-up*.04,.07,.082),cone(p,cs+up*.05,P['RightArm']-up*.04,.07,.082))
    def bp(p):
        u,y,z=((p-o)@cF).T;v=y/H;f=z>0;a=np.abs(u);c=np.full(len(p),ID['suit']);w=np.where(v>.97,.060,.022+.085*np.clip((v-.10)/.9,0,1.1));c[f&(a<w)]=ID['shirt'];c[f&(a>=w)&(a<w+.045)&(v>.34)]=ID['suitd'];tw=.020+.018*np.clip((.95-v)/.7,0,1);c[f&(a<tw)&(v>.20)]=ID['tie'];c[f&(a<.026)&(v>.93)]=ID['suitd']
        c[f&((u-.0)**2+(y-H*.06)**2<.011**2)]=ID['gold'];c[f&(u>.125)&(u<.185)&(np.abs(v-.74-(u-.15)*.3)<.030)]=ID['tie'];return c
    G.append(('body',body,bp,[P['LeftArm'],P['RightArm'],o-up*.1,be],.32))
    for s in('Left','Right'):
        a,b,c=P[s+'Arm']-up*.04,P[s+'ForeArm'],P[s+'Hand'];sd=1 if s=='Left' else -1
        G.append((s+'arm',lambda p,a=a,b=b,c=c:U(.05,cone(p,a,b,.086,.068),cone(p,b,c,.068,.054)),lambda p,b=b,c=c:np.where((p-b)@(c-b)/((c-b)@(c-b))>.90,ID['shirt'],ID['suit']),[a,b,c],.11))
        if s==M.get('point'):    # one finger out
            d=n_(c-b);G.append(('Rhand',lambda p,c=c,d=d:U(.012,ell(p,c+d*.045,I3,(.044,.044,.040)),cone(p,c+d*.06,c+d*.155,.0165,.0135),cone(p,c+d*.03+cF[:,2]*.03,c+d*.07+cF[:,2]*.05,.015,.012)),full('skin'),[c,c+d*.16],.09))
        else:hand_(G,s,c,b,cF,sd,1.12)
    hd=q['Head'];hc=cs+up*.05+y_*.185+cF[:,2]*.045;HS=1.30;N=lambda p:hc+(p-hc)/HS;L0=lambda x,y,z:hc+hd@np.array([x,y,z]);L=lambda x,y,z:hc+hd@np.array([x,y,z])*HS;jaw=F['open']*.020
    G.append(('neck',lambda p:cone(p,cs,hc-y_*.06,.092,.088),full('skin'),[cs,hc],.10))
    G.append(('head',lambda p:HS*U(.02,U(.06,ell(N(p),L0(0,.045,-.010),hd,(.092,.110,.106)),ell(N(p),L0(0,-.055-jaw,.018),hd,(.108,.084,.092))),ell(N(p),L0(0,-.012,.118),hd,(.026,.026,.030)),ell(N(p),L0(.100,-.004,-.004),hd,(.015,.034,.024)),ell(N(p),L0(-.100,-.004,-.004),hd,(.015,.034,.024))),
      lambda p:paint_face(np.full(len(p),ID['skin']),*((p-hc)@hd/HS).T,M['gaze'][i],M['lid'][i],F,(.040,.030),(.024,.024),-.093,True),[L(0,.1,0),L(0,-.16,.03),L(0,0,.15),L(0,0,-.1)],.12))
    G.append(('stache',lambda p:HS*U(.012,ell(N(p),L0(.030,-.050+.006*F['open'],.108),hd@TILT(-.35),(.044,.020,.022)),ell(N(p),L0(-.030,-.050+.006*F['open'],.108),hd@TILT(.35),(.044,.020,.022))),full('stache'),[L(.05,-.05,.11),L(-.05,-.05,.11)],.07))
    for m in(-1,1):G.append((f'side{m}',lambda p,m=m:HS*U(.02,ell(N(p),L0(.094*m,.030,-.036),hd,(.022,.046,.052)),ell(N(p),L0(.060*m,.010,-.092),hd,(.050,.055,.030))),full('stache'),[L(.09*m,.03,-.04),L(.06*m,0,-.1)],.09))
    return G,P,hc
I3=np.eye(3)
def TILT(a):c,s=np.cos(a),np.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def auntie(i,v=0):
    """Round, loving, unstoppable. Always drawn from the waist up, behind a table. v = which of the three."""
    P={k:q[i].copy() for k,q in X.items()};q={k:v_[i] for k,v_ in Q.items()};G=[];F=fx(i);full=lambda n:(lambda p:np.full(len(p),ID[n]))
    hp=P['Hips'];up=n_(P['Spine1']-hp);cx=n_(np.cross(up,q['Spine1'][:,2]));cF=np.stack([cx,up,n_(np.cross(cx,up))],1);cs=(P['LeftArm']+P['RightArm'])/2;o=hp;H=(cs-o)@up;w=(1.,.82,1.12)[v]
    pr=[(-.36,.235*w,.200),(H*.30,.225*w,.195),(H*.62,.205*w,.180),(H*.92,.170*w,.130),(H+.06,.075,.07)]
    def body(p):return U(.05,tube(p,o,cF,pr,-.36,H+.05),cone(p,cs+up*.05,P['LeftArm']-up*.03,.06,.074),cone(p,cs+up*.05,P['RightArm']-up*.03,.06,.074))
    def bp(p):
        u,y,z=((p-o)@cF).T;c=np.full(len(p),ID['top']);f=z>0;n=np.sqrt((u/.085)**2+((y-H*1.02)/.095)**2);c[f&(n<1)]=ID['skin'];c[f&(np.abs(np.sqrt((u/.070)**2+((y-H*1.03)/.085)**2)-1)<.09)&(y<H*1.02)]=ID['gold']
        d=(y-H*.52)-u*1.25;s_=(d<0)|(~f&(u<.05));c[s_]=ID['top2'];c[f&(np.abs(d)<.022)]=ID['trim2']
        c[s_&(((u*9+np.round(y*9)*.5)%1-.5)**2+((y*9)%1-.5)**2<.02)]=ID['trim2'];return c
    G.append(('body',body,bp,[P["LeftArm"],P["RightArm"],o-up*.34,cs],.30))
    for s in('Left','Right'):
        a,b,c=P[s+'Arm']-up*.035,P[s+'ForeArm'],P[s+'Hand'];sd=1 if s=='Left' else -1
        G.append((s+'arm',lambda p,a=a,b=b,c=c:U(.04,cone(p,a,b,.074,.058),cone(p,b,c,.052,.034)),lambda p,a=a,b=b,c=c:np.where((p-a)@(b-a)/((b-a)@(b-a))<.72,ID['top'],np.where((np.abs((p-b)@(c-b)/((c-b)@(c-b))-.84)<.07),ID['gold'],ID['skin'])),[a,b,c],.10));hand_(G,s,c,b,cF,sd,1.0)
    hd=q['Head'];hc=cs+up*.05+y_*.180+cF[:,2]*.035;HS=1.24;N=lambda p:hc+(p-hc)/HS;L0=lambda x,y,z:hc+hd@np.array([x,y,z]);L=lambda x,y,z:hc+hd@np.array([x,y,z])*HS;jaw=F['open']*.018
    G.append(('neck',lambda p:cone(p,cs,hc-y_*.06,.070,.066),full('skin'),[cs,hc],.08))
    def face(p):
        x,y,z=((p-hc)@hd/HS).T;c=paint_face(np.full(len(p),ID['skin']),x,y,z,M['gaze'][i],M['lid'][i],F,(.044,.014),(.031,.027),-.084);c[(z>0)&(x**2+(y-.060)**2<.0125**2)]=ID['band'];return c
    G.append(('head',lambda p:HS*U(.02,U(.05,ell(N(p),L0(0,.030,-.008),hd,(.104,.112,.110)),ell(N(p),L0(0,-.058-jaw,.020),hd,(.100,.076,.088))),ell(N(p),L0(0,-.022,.114),hd,(.020,.018,.022)),ell(N(p),L0(.104,-.012,-.004),hd,(.011,.028,.020)),ell(N(p),L0(-.104,-.012,-.004),hd,(.011,.028,.020))),face,[L(0,.1,0),L(0,-.15,.03),L(0,0,.15),L(0,0,-.1)],.11))
    mat='grey' if v==1 else 'hair'
    def hair(p):
        c=ell(N(p),L0(0,.034,-.024),hd,(.122,.124,.120));l,r_=ell(N(p),L0(.060,-.034,.130),hd,(.074,.118,.110)),ell(N(p),L0(-.060,-.034,.130),hd,(.074,.118,.110));return HS*np.maximum(np.maximum(c,-np.minimum(l,r_)),-(((N(p)-hc)@hd)[:,1]+.055))
    G.append(('hair',hair,full(mat),[L(.12,.1,0),L(-.12,.1,0),L(0,.15,.05),L(0,-.05,-.14)],.09));G.append(('bunb',lambda p:ell(p,L(0,.030,-.150),hd,(.080,.075,.060)),full(mat),[L(0,.03,-.15)],.10))
    fl=[L(.070*np.cos(t),.050+.075*np.sin(t),-.125) for t in np.linspace(.1,3.0,7)];G.append(('flower',lambda p:np.min([np.linalg.norm(p-c,axis=1)-.022 for c in fl],0),full('flower'),fl,.04))
    for m in(-1,1):G.append((f'ear{m}',lambda p,m=m:U(.008,np.linalg.norm(p-L(.112*m,-.050,0),axis=1)-.014,np.linalg.norm(p-L(.112*m,-.080,0),axis=1)-.020),full('gold'),[L(.112*m,-.065,0)],.05))
    return G,{},hc
def gran(gz=0.,lid=.35,yaw=0.,mouth='smile',finger=0.,op=0.,wd=.5,sm=.8,br=0.,pit=0.,lean=0.,ox=0.):
    """Tiny grandmother in a sari, the end of it over her hair. Feet hidden, so she seems to have always been standing there.
    finger: 0 hands on her bag, 1 one finger up, 2 points down at her sari, 3 circles her own face, 4 finger to her lips"""
    c,s=np.cos(np.radians(yaw)),np.sin(np.radians(yaw));cp,sp=np.cos(np.radians(pit)),np.sin(np.radians(pit));hd=np.array([[c,0,s],[0,1,0],[-s,0,c]])@np.array([[1,0,0],[0,cp,sp],[0,-sp,cp]]);I=np.eye(3);O=np.array([ox,0,0.]);G=[];b=lambda x,y,z:O+np.array([x+lean*y,y,z])
    pr=[(0,.205,.180),(.20,.190,.165),(.48,.165,.145),(.62,.150,.130),(.80,.158,.128),(.92,.130,.105),(1.02,.062,.06)]
    def body(p):q=p.copy();q[:,0]-=lean*p[:,1];return U(.05,tube(q,O,I,pr,.015,1.0),cone(p,b(.05,.93,0),b(.150,.86,.0),.05,.056),cone(p,b(-.05,.93,0),b(-.150,.86,.0),.05,.056))
    def bp(p):
        x=p[:,0]-O[0]-lean*p[:,1];y,z=p[:,1],p[:,2];o=np.full(len(p),ID['sari']);o[y<.055]=ID['border'];dg=(y-.60)-(x*1.15);sh=(z>-.02)&(dg>0)&(y>.50)
        o[sh]=ID['shawl'];o[(np.abs(dg)<.026)&(z>-.02)&(y>.45)]=ID['border'];o[(~sh)&(y>.62)&(z>0)&(x>.02)]=ID['trim']
        for k in(-.07,-.035,0,.035):o[(np.abs(x-k-(.6-y)*k*.5)<.0035)&(z>0)&(y<.54)&(y>.08)]=ID['border']
        return o
    G.append(('body',body,bp,[b(.2,0,0),b(-.2,0,0),b(0,1,0)],.22))
    for m in(-1,1):
        a,e,h=b(.150*m,.84,.0),b(.185*m,.66,.055),b(.052*m,.615,.150)
        if m==1 and finger:h,e={1:(b(.170,.97,.17),b(.235,.76,.07)),2:(b(.085,.60,.20),b(.215,.70,.06)),3:(b(.150,1.05,.19),b(.235,.80,.08)),4:(b(.030,.985,.205),b(.205,.79,.10))}[int(finger)]
        G.append((f'arm{m}',lambda p,a=a,e=e,h=h:U(.03,cone(p,a,e,.050,.042),cone(p,e,h,.040,.026)),lambda p,e=e,h=h,m=m:np.where((p-e)@(h-e)/((h-e)@(h-e))>.30,np.where(np.abs((p-e)@(h-e)/((h-e)@(h-e))-.80)<.07,ID['gold'],ID['skin']),ID['trim'] if m==1 else ID['shawl']),[a,e,h],.08))
        if m==1 and finger:
            tp={1:np.array([.0,.075,.01]),2:np.array([-.035,-.070,.01]),3:np.array([-.060,.030,-.005]),4:np.array([-.022,.072,-.010])}[int(finger)]
            G.append((f'hand{m}',lambda p,h=h,tp=tp:U(.008,ell(p,h,I,(.028,.026,.022)),cone(p,h,h+tp,.0115,.0085),cone(p,h+[-.015,0,.015],h+[-.026,.022,.022],.010,.008)),lambda p:np.full(len(p),ID['skin']),[h,h+tp],.05));continue
        G.append((f'hand{m}',lambda p,h=h,m=m:U(.008,ell(p,h+[-.012*m,-.004,.014],I,(.030,.024,.020)),*[cone(p,h+[(-.02+.004*j)*m,.012-.012*j,.022],h+[(-.050+.004*j)*m,.006-.012*j,.028],.0095,.008) for j in range(3)]),lambda p:np.full(len(p),ID['skin']),[h],.09))
    bg=b(0,.50,.165);G.append(('bag',lambda p:U(.02,rbox(p,bg,I,(.085,.060,.034),.026)),lambda p:np.where(np.abs(p[:,1]-bg[1]-.022)<.006,ID['gold'],ID['bag']),[bg],.12))
    G.append(('strap',lambda p:np.hypot(np.hypot((p-bg)[:,0]/1.1,(p-bg)[:,1]-.055)-.050,(p-bg)[:,2])-.007,lambda p:np.full(len(p),ID['bag']),[bg+[0,.06,0]],.09))
    hc=b(0,1.115,.030);HS=1.12;L0=lambda x,y,z:hc+hd@np.array([x,y,z]);L=lambda x,y,z:hc+hd@np.array([x,y,z])*HS;N=lambda p:hc+(p-hc)/HS
    G.append(('neck',lambda p:cone(p,b(0,.95,0),hc-y_*.05,.045,.042),lambda p:np.full(len(p),ID['skin']),[b(0,.95,0),hc],.06))
    G.append(('head',lambda p:HS*U(.018,U(.05,ell(N(p),L0(0,.02,-.006),hd,(.100,.108,.110)),ell(N(p),L0(0,-.056,.022),hd,(.082,.070,.078))),U(.014,cone(N(p),L0(0,.004,.104),L0(0,-.030,.128),.011,.020))),
      lambda p:granface(p,hc,hd,HS,gz,lid,mouth,op,wd,sm,br),[L(0,.1,0),L(0,-.13,.03),L(0,0,.15),L(0,0,-.1)],.09))
    def hood(p):
        q=(N(p)-hc)@hd;o=ell(N(p),L0(0,.022,-.030),hd,(.142,.150,.140));return HS*np.maximum(np.maximum(o,-ell(N(p),L0(0,-.040,.150),hd,(.112,.150,.170))),-(q[:,1]+.135))
    G.append(('hood',hood,lambda p:np.where(ell(N(p),L0(0,-.040,.150),hd,(.112,.150,.170))<.020,ID['border'],ID['shawl']),[L(.14,0,0),L(-.14,0,0),L(0,.17,0),L(0,-.13,-.1)],.09))
    G.append(('greyhair',lambda p:HS*np.maximum(ell(N(p),L0(0,.030,-.010),hd,(.108,.112,.113)),-ell(N(p),L0(0,-.040,.120),hd,(.100,.118,.112))),lambda p:np.full(len(p),ID['grey']),[L(.1,.1,0),L(-.1,.1,0),L(0,.13,.08)],.07))
    for m in(-1,1):
        e=L0(.044*m,.006,.118);G.append((f'glass{m}',lambda p,e=e:HS*(np.hypot(np.hypot((N(p)-e)@hd[:,0],(N(p)-e)@hd[:,1])-.040,(N(p)-e)@hd[:,2])-.0046),lambda p:np.full(len(p),ID['glass']),[hc+(e-hc)*HS],.065))
    G.append(('bridge',lambda p:cone(p,L(.008,.010,.124),L(-.008,.010,.124),.005,.005),lambda p:np.full(len(p),ID['glass']),[L(0,.01,.124)],.02))
    return G,{},hc
def granface(p,hc,hd,HS,gz,lid,mouth,op=0.,wd=.5,sm=.8,br=0.):
    q=(p-hc)@hd/HS;x,y,z=q.T;o=np.full(len(p),ID['skin']);f=z>.02;ax=np.abs(x);o[f&(((ax-.060)/.022)**2+((y+.052)/.014)**2<1)]=ID['cheek']
    ex=ax-.044;ey=y-.006;e=f&((ex/.031)**2+(ey/.031)**2<1);o[e]=ID['white'];o[e&((x-np.sign(x)*.044-gz*.015)**2+(ey+.012*np.clip(lid-.3,0,.7))**2<.0135**2)]=ID['dark'];lt=.031-.062*lid;o[e&(ey>lt)]=ID['lidc'];o[e&(np.abs(ey-lt)<.0036)]=ID['dark']
    o[f&(np.abs(ax-.044)<.026)&(np.abs(y-.060-.014*br+.0020*((ax-.044)/.012)**2)<.0060)]=ID['grey'];o[(z>.0)&(x**2+(y-.066)**2<.0085**2)]=ID['band']
    my=-.078+(9*x*x+.10*x if mouth=='smile' else 0*x);w=.040 if mouth=='smile' else .024;o[(z>.03)&(ax<w)&(np.abs(y-my)<.0030)]=ID['dark']
    if op>.05:
        w=.014+.022*wd;h=.050*op;u=x/w;top=-.066+.010*(sm-.5)*u*u;ar=np.sqrt(np.clip(1-u*u,0,1));m_=(z>.02)&(np.abs(u)<1)&(y<top+.004*ar)&(y>top-h*ar);o[(z>.02)&(np.abs(y+.078)<.0045)&(ax<.05)&(o==ID['dark'])]=ID['skin'];o[(z>.02)&(np.abs(u)<1.12)&(y<top+.008)&(y>top-(h+.006)*np.sqrt(np.clip(1-(u/1.12)**2,0,1)))]=ID['cheek'];o[m_]=ID['dark'];o[m_&(y>top-.010)&(np.abs(u-.2)<.45)]=ID['white'];o[m_&(y<top-h*.62)]=ID['tongue']
    if mouth=='talk':o[(z>.03)&((x/.022)**2+((y+.080)/.011)**2<1)]=ID['dark']
    for m in(-1,1):o[(z>.03)&(np.abs(np.hypot(x-.020*m,y+.045)-.040)<.0016)&(x*m>.044)&(y<-.03)&(y>-.075)]=ID['dark']
    return o
def pose(k):   # "frame:outfit:mouth" or "gran:gaze:lid:yaw:mouth:finger"
    a=k.split(':')
    if a[0]=='g':v=[float(q) for q in a[1:]];return gran(v[0],v[1],v[2],'smile' if v[5]>.4 else 'flat',v[6],v[3],v[4],v[5],v[7],v[8])   # g:gaze:lid:yaw:open:wide:smile:finger:brow:pitch
    if a[0]=='gran':return gran(float(a[1]),float(a[2]),float(a[3]),mouth=a[4] if len(a)>4 else 'smile',finger=float(a[5]) if len(a)>5 else 0)
    lg=not a[1].endswith('!');a[1]=a[1].rstrip('!')          # ! = from the waist up, the legs are out of the shot
    if a[1][:3]=='aun':return auntie(int(a[0]),int(a[1][3]))
    if a[1]=='cousin':return woman(int(a[0]),'shirt',style='puffs',legs=lg)
    if a[1]=='date':return woman(int(a[0]),'shirt',style='crop',legs=lg)
    if a[1]=='boss':return boss(int(a[0]))
    if a[1]=='sister':return woman(int(a[0]),'sweater',True,legs=lg)
    return woman(int(a[0]),a[1],legs=lg)
W_,H_=1300,1330;OX,OY=650,1290            # drawing sheet, metres -> px around the start point
def trace(i):
    BIAS=any(o in i for o in('blazer','kurta','sweater','sister'));G,P,hc=pose(i);Z=np.full((H_,W_),-9.);C=np.zeros((H_,W_),int);S=np.zeros((H_,W_),int);NL=np.zeros((H_,W_));Lt=n_(np.array([-.62,.50,.60]))
    for g,(nm,f,pt,B,r) in enumerate(G):
        B=np.array(B);sx=OX-B[:,0]*SC;sy=OY-B[:,1]*SC;x0,x1=int(max(0,sx.min()-r*SC)),int(min(W_,sx.max()+r*SC));y0,y1=int(max(0,sy.min()-r*SC)),int(min(H_,sy.max()+r*SC))
        gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));gx,gy=gx.ravel(),gy.ravel();p=np.stack([(OX-gx)/SC,(OY-gy)/SC,np.full(len(gx),B[:,2].max()+r+.02)],1);zmin=B[:,2].min()-r-.02
        act=np.arange(len(p));hit=[]
        for _ in range(46):
            d=f(p[act]);h=d<.0009;hit.append(act[h]);act=act[~h];p[act,2]-=np.maximum(d[~h]*.9,.0007);act=act[p[act,2]>zmin]
            if not len(act):break
        k=np.concatenate(hit);bias=-.13 if BIAS and (nm=='pelvis' or nm.endswith('leg')) else 0.;k=k[p[k,2]+bias>Z[gy[k],gx[k]]]
        if not len(k):continue
        q=p[k];e=.002;N=np.stack([f(q+e*a)-f(q-e*a) for a in np.eye(3)],1);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
        Z[gy[k],gx[k]]=q[:,2]+bias;C[gy[k],gx[k]]=pt(q);S[gy[k],gx[k]]=g+1;NL[gy[k],gx[k]]=N@Lt
    return Z,C,S,NL,P
def smooth(c,s=1.6,closed=True):
    return nd.gaussian_filter1d(c,s,axis=0,mode='wrap' if closed else 'nearest')
def step(c,d):
    l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];n=max(3,int(l[-1]/d)+1);t=np.linspace(0,l[-1],n);return np.stack([np.interp(t,l,c[:,0]),np.interp(t,l,c[:,1])],1)
def folds(i,P,Z):
    F=[]
    def seen(q):
        a,b=int(OY-q[1]*SC),int(OX-q[0]*SC);return 0<=a<H_ and 0<=b<W_ and abs(Z[a,b]-q[2])<.13
    for s in('Left','Right'):
        for a,b,c,rad,n in((s+'UpLeg',s+'Leg',s+'Foot',.074,3),(s+'Arm',s+'ForeArm',s+'Hand',.056,3)):
            A,B,D=P[a],P[b],P[c];u=n_(B-A);v=n_(D-B);bend=np.degrees(np.arccos(np.clip(u@v,-1,1)));k=np.clip((bend-10)/45,.12,1);inn=v-u;inn=np.array([inn[0],inn[1],0]);side=np.array([-u[1],u[0],0]);side=n_(side)*(np.sign(side@inn) or 1)
            for j in range(n):
                o=B+u*(-.045+.045*j)*1.1;p0=o+side*rad*.86;p1=o+side*rad*(.86-1.25*k*(1-.25*abs(j-1)))+u*(.020*(j-1)-.012);m=(p0+p1)/2-u*.010
                if seen(o) and bend>9:F.append([[round(float(OX-q[0]*SC),1),round(float(OY-q[1]*SC),1)] for q in((1-t)**2*p0+2*t*(1-t)*m+t*t*p1 for t in np.linspace(0,1,7))])
        A,B=P[s+'Leg'],P[s+'Foot'];w=n_(np.cross(n_(B-A),z_))
        for j,(h,l) in enumerate(((.80,.05),(.70,.038))):
            o=A+(B-A)*h;sg=1 if j==0 else -1;p0=o+w*sg*.066;p1=o+w*sg*(.066-l)+y_*-.012
            if seen(o):F.append([[round(float(OX-q[0]*SC),1),round(float(OY-q[1]*SC),1)] for q in(p0+(p1-p0)*t+y_*.006*np.sin(np.pi*t) for t in np.linspace(0,1,6))])
    return F
def cel(i):
    Z,C,S,NL,P=trace(i);C2=C.copy();out=dict(fills=[],shade=[],ink=[])
    mask=C>0
    def polys(m,s,mn,d):
        r=[]
        for c in measure.find_contours(np.pad(nd.gaussian_filter(m.astype(float),.9),2),.5):
            a=.5*abs(np.dot(c[:-1,0],c[1:,1])-np.dot(c[1:,0],c[:-1,1]))
            if a<mn:continue
            r.append(step(smooth(c[:-1],s)[:,::-1]-2,d).round(1).tolist())
        return r
    face={ID[k] for k in('white','dark','lidc','cheek','band','lip','gold','tongue')}
    for n in NAMES:
        m=C==ID[n]
        if m.sum()<14:continue
        if ID[n] not in face:m=nd.binary_dilation(m,iterations=2)&(mask|nd.binary_dilation(m))
        r=polys(m,1.1 if ID[n] in face or n=='hair' else 2.0,10 if ID[n] in face else 40,3 if ID[n] in face else 5)
        if r:out['fills'].append([n,r])
    sh=nd.gaussian_filter(np.where(mask,NL,0),2.2)<.10;fc=np.isin(C,[ID['white'],ID['dark']]);out['shade']=polys(sh&mask&~fc,3,260,6)
    # ink: where a form ends, where one passes in front of another, where the material changes
    zz=np.where(mask,Z,-9);jump=np.zeros_like(mask);mat=np.zeros_like(mask);sil=np.zeros_like(mask);body=~np.isin(C,list(face))
    for ax in(0,1):
        a=np.roll(zz,1,ax);dz=np.abs(zz-a);o=mask!=np.roll(mask,1,ax);sil|=o;jump|=(dz>np.where(np.isin(C,[ID['skin']]),.009,.020))&~o;c=np.roll(C,1,ax);mat|=(C!=c)&~o&body&np.roll(body,1,ax)
    out['_masks']=(sil,jump,mat,C,S);out['fold']=folds(i,P,Z) if P else [];out['P']={k:[round(float(OX-v[0]*SC),1),round(float(OY-v[1]*SC),1)] for k,v in P.items()};return out
def lines(sil,jump,mat,mask):
    """follow the edge pixels into long strokes"""
    from skimage.morphology import skeletonize
    res=[]
    for cls,m,w,mn in(('out',sil,6.2,20),('over',jump&~nd.binary_dilation(sil,iterations=2),4.6,12),('mat',mat&~nd.binary_dilation(sil|jump,iterations=2),3.4,12)):
        sk=skeletonize(nd.binary_dilation(m));pts={(int(a),int(b)) for a,b in np.argwhere(sk)};nb=lambda p:[(p[0]+a,p[1]+b) for a in(-1,0,1) for b in(-1,0,1) if(a or b) and (p[0]+a,p[1]+b) in pts]
        while pts:
            s=next((p for p in pts if len(nb(p))==1),None) or next(iter(pts));line=[s];pts.discard(s);cur=s;dr=np.zeros(2)
            while True:
                q=nb(cur)
                if not q:break
                v=max(q,key=lambda r:np.dot(np.subtract(r,cur)/np.hypot(*np.subtract(r,cur)),dr));dr=dr*.75+np.subtract(v,cur)*.25;pts.discard(v)
                for u in q:
                    if u!=v and np.hypot(*np.subtract(u,cur))>1.3 and False:pts.discard(u)
                line.append(v);cur=v
            if len(line)<mn:continue
            c=np.array(line,float)[:,::-1];cl=np.hypot(*(c[0]-c[-1]))<4 and len(c)>40
            if cl:c=np.vstack([c,c[:1]])
            c=smooth(c,2.6,False);res.append([w,step(c,5).round(1).tolist()])
    return res
if __name__=='__main__':
    R={}
    for k in sys.argv[1].split(','):
        o=cel(k);sil,jump,mat,C,S=o.pop('_masks');o['ink']=lines(sil,jump,mat,C>0);R[k]=o
    json.dump(R,open(sys.argv[4],'w'),separators=(',',':'))
