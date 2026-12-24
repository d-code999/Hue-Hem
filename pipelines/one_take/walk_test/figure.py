"""Draws one whole figure per pose. Nothing here is a part that rotates: each pose is modelled as one clothed body,
seen by the camera, then traced into colour shapes and ink lines. python figure.py k n  -> cels_k.json (every n-th drawing)"""
import sys,json,numpy as np
from scipy import ndimage as nd
from skimage import measure
M=json.load(open('motion.json'));X={k:np.array(v) for k,v in M['X'].items()};Q={k:np.array(v) for k,v in M['Q'].items()}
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
NAMES=['skin','jean','jacket','shirt','shoe','sole','cuff','hat','band','hair','white','dark','lidc','cheek','belt','tee','skinL']
ID={n:i+1 for i,n in enumerate(NAMES)}
def pose(i):
    P={k:v[i].copy() for k,v in X.items()};q={k:v[i] for k,v in Q.items()};hem=np.array(M['hem'][i]);hl=np.array(M['hair'][i]);G=[]
    hp=P['Hips'];hR=q['Hips'];cR=q['Spine1'];hd=q['Head'];sp=P['Spine1'];up=n_(sp-hp)
    hipF=np.stack([hR[:,0],up,np.cross(hR[:,0],up)],1);wm=hp+up*.10;hipF=np.stack([n_(np.cross(up,hR[:,2])),up,n_(np.cross(n_(np.cross(up,hR[:,2])),up))],1)
    cx=n_(np.cross(up,cR[:,2]));chF=np.stack([cx,up,n_(np.cross(cx,up))],1)
    # legs: trousers as cloth, wider than the leg, hem a little late
    for s in('Left','Right'):
        a,b,c=P[s+'UpLeg'],P[s+'Leg'],P[s+'Foot'];t=P[s+'ToeBase'];sd=1 if s=='Left' else -1
        a=a+up*.02;d=hem*.10;d[1]=0;ank=c+n_(b-c)*.02+d;fw=n_((t-c)*[1,0,1]);side=n_(np.cross(y_,fw))
        def leg(p,a=a,b=b,ank=ank):return U(.05,cone(p,a,b,.097,.074),cone(p,b,ank+fw*.012,.074,.071))
        def lp(p,a=a,b=b,ank=ank):
            l=ank-b;h=(p-b)@l/(l@l);o=np.full(len(p),ID['jean']);o[h>.86]=ID['cuff'];return o
        G.append((s+'leg',leg,lp,[a,b,ank],.14))
        he=c-fw*.035;he[1]=max(c[1]-.045,.045);to=t+fw*.075;to[1]=max(t[1]-.012,.036);mid=(c+t)/2;mid[1]=max(mid[1],.05)
        def shoe(p,he=he,to=to,mid=mid,c=c):return U(.04,cone(p,he,mid,.048,.05),cone(p,mid,to,.052,.042),cone(p,he+y_*.03,c+y_*.01,.045,.05))
        def sh(p,he=he,to=to):
            l=(to-he);h=np.clip((p-he)@l/(l@l),0,1);o=np.full(len(p),ID['shoe']);o[(p[:,1]-(he[1]+h*l[1]))<-.024]=ID['sole'];return o
        G.append((s+'shoe',shoe,sh,[he,to,c+y_*.05],.08))
    pel=hp+up*.0
    G.append(('pelvis',lambda p:U(.06,ell(p,pel,hipF,(.152,.15,.120)),cone(p,P['LeftUpLeg']+up*.01,P['LeftUpLeg']-up*.10,.096,.088),cone(p,P['RightUpLeg']+up*.01,P['RightUpLeg']-up*.10,.096,.088)),
      lambda p:np.where((p-pel)@up>.082,ID['belt'],ID['jean']),[pel,P['LeftUpLeg']-up*.1,P['RightUpLeg']-up*.1],.2))
    # jacket body: shoulders, chest, and a loose hem that swings after the hips
    sl,sr=P['LeftArm'],P['RightArm'];cs=(sl+sr)/2;low=hp+up*.045+hem*.8*[1,0,1];nk=cs+up*.075
    def body(p):return U(.07,ell(p,sp-up*.05,chF,(.186,.20,.140)),cone(p,nk-up*.012,sl-up*.062,.058,.064),cone(p,nk-up*.012,sr-up*.062,.058,.064),np.maximum(ell(p,low+up*.03,hipF,(.196,.17,.160)),-((p-low)@up)),ell(p,(low+sp)/2,chF,(.176,.20,.142)))
    top=cs+up*.02
    def bp(p):
        v=(p-low)@up/((top-low)@up);u=(p-low)@hipF[:,0]*(1-v)+(p-top)@chF[:,0]*v;f=((p-(low+top)/2)@chF[:,2])>.0;w=.030+.045*np.clip(v,0,1.1)**1.5
        o=np.full(len(p),ID['jacket']);o[f&(np.abs(u)<w)]=ID['shirt'];col=f&(v>.80)&(np.abs(u)>=w)&(np.abs(u)<w+.036);o[col]=ID['cuff']
        for m in(-1,1):
            a=m*u;pk=f&(a>.090)&(a<.150)&(v>.60)&(v<.665);o[pk]=ID['jean'];o[f&((a-.120)**2+((v-.617)*.5)**2<.0055**2)]=ID['band']
        bt=f&(np.abs(u)<.0055)&(np.abs(((v*7)%1)-.5)<.075)&(v<.8);o[bt]=ID['dark'];o[(v<.085)&~(f&(np.abs(u)<w))]=ID['jean'];return o
    G.append(('body',body,bp,[sl,sr,low,sp],.26))
    for s in('Left','Right'):
        a,b,c=P[s+'Arm']-up*.045-n_(P[s+'Arm']-cs)*.012,P[s+'ForeArm'],P[s+'Hand'];sd=1 if s=='Left' else -1
        def arm(p,a=a,b=b,c=c):return U(.045,cone(p,a,b,.068,.056),cone(p,b,c-n_(c-b)*.015,.056,.047))
        G.append((s+'arm',arm,lambda p,b=b,c=c:np.where((p-b)@(c-b)/((c-b)@(c-b))>.80,ID['skinL']*0+ID['cuff'],ID['jacket']),[a,b,c],.09))
        d=n_(c-b);d=n_(d+np.array([0,-.55,0]));f=n_(chF[:,2]-d*(chF[:,2]@d));sdv=np.cross(d,f)   # relaxed hand: fingers curl, thumb forward
        def hand(p,c=c,d=d,f=f,s_=sdv*sd):
            o=[ell(p,c+d*.045,np.stack([s_,d,f],1),(.020,.050,.040))]
            for j in range(4):
                k=c+d*(.082-.004*abs(j-1.2))+f*(.036-.024*j);m=k+d*.034+s_*.004;e=m+d*.020-s_*.0-f*(.010+.004*j)+s_*.012*sd*0;o.append(np.minimum(cone(p,k,m,.0135,.0125),cone(p,m,e,.0125,.0105)))
            o.append(cone(p,c+d*.028+f*.030,c+d*.072+f*.054,.014,.011));return U(.006,*o)
        G.append((s+'hand',hand,lambda p:np.full(len(p),ID['skin']),[c,c+d*.15],.09))
    # head: bigger than life, one solid head with a real nose, jaw and ears, so it can turn
    hb=P['Neck']*0+cs+up*.055+chF[:,2]*.012;hc=hb+y_*.200+hd[:,2]*.020
    G.append(('neck',lambda p:cone(p,cs-up*.02,hb+y_*.07,.066,.058),lambda p:np.full(len(p),ID['skin']),[cs,hb+y_*.07],.08))
    HS=1.14;L=lambda x,y,z:hc+hd@np.array([x,y,z])*HS
    def head(p):p=hc+(p-hc)/HS;return HS*head0(p)
    L0=lambda x,y,z:hc+hd@np.array([x,y,z])
    def head0(p):return U(.022,U(.05,ell(p,L0(0,.03,-.008),hd,(.100,.125,.118)),ell(p,L0(0,-.062,.022),hd,(.080,.088,.084))),
        U(.02,cone(p,L0(0,.022,.106),L0(0,-.030,.136),.013,.024),ell(p,L0(.018,-.036,.126),hd,(.014,.012,.016)),ell(p,L0(-.018,-.036,.126),hd,(.014,.012,.016))),
        ell(p,L0(.104,-.006,-.006),hd,(.013,.034,.024)),ell(p,L0(-.104,-.006,-.006),hd,(.013,.034,.024)))
    gz=M['gaze'][i];lid=M['lid'][i]
    def hp_(p):
        q=(p-hc)@hd/HS;x,y,z=q.T;o=np.full(len(p),ID['skin']);f=z>.02
        o[f&(((np.abs(x)-.062)/.026)**2+((y+.042)/.016)**2<1)]=ID['cheek']
        ex=np.abs(x)-.045;ey=y-.020;e=f&((ex/.033)**2+(ey/.0265)**2<1);nose=(np.abs(x)<.013)&(z>.1);e&=~nose
        o[e]=ID['white'];o[e&((x-np.sign(x)*.045-gz*.015)**2+(ey+.003+.016*np.clip(lid-.3,0,.7))**2<.0125**2)]=ID['dark']
        lt=.0265-.053*lid;o[e&(ey>lt)]=ID['lidc'];o[e&(np.abs(ey-lt)<.0030)]=ID['dark'];rim=f&~nose&(np.abs((ex/.033)**2+(ey/.0265)**2-1)<.20)&(ey>-.002);o[rim]=ID['dark']
        by=.063+.009*abs(gz)-.0022*((np.abs(x)-.044)/.012)**2;o[f&(np.abs(np.abs(x)-.045)<.033)&(np.abs(y-by)<.0095-.10*np.abs(np.abs(x)-.040)*.8)]=ID['hair']
        my=-.086+9.0*x*x+.07*x;o[(z>.04)&(np.abs(x)<.040)&(np.abs(y-my)<.0028)]=ID['dark']
        o[(np.abs(x)>.05)&(z<.036)&((y>.016)|((y>-.030)&(z>.012)&(z<.034+.12*np.minimum(y,0))))]=ID['hair'];return o
    G.append(('head',head,hp_,[L(0,.1,0),L(0,-.13,.03),L(0,0,.15),L(0,0,-.1)],.09))
    hs=hl*.45
    curls=[L(*c)+hs*w for c,w in(((.092,.050,-.050),.5),((.096,.000,-.066),.9),((.074,-.045,-.090),1.2),((.030,-.060,-.108),1.3),((-.030,-.060,-.108),1.3),((-.074,-.045,-.090),1.2),((-.096,.000,-.066),.9),((-.092,.050,-.050),.5),((0,.02,-.115),.7),((.05,.03,-.1),.7),((-.05,.03,-.1),.7))]
    G.append(('hair',lambda p:U(.010,*[np.linalg.norm(p-c,axis=1)-.036 for c in curls]),lambda p:np.full(len(p),ID['hair']),curls,.05))
    ht=hc+hd@np.array([0,.128,-.012]);tl=hd@np.array([[1,0,0],[0,.985,.17],[0,-.17,.985]]).T
    def hat(p):
        q=(p-ht)@tl/1.08;r=np.hypot(q[:,0]/1.0,q[:,2]/1.12);wave=.014*np.cos(2*np.arctan2(q[:,0],q[:,2]))*(r/.19)**2
        brim=np.hypot(np.maximum(r-.186,0),np.maximum(np.abs(q[:,1]+wave)-.004,0))-.006
        cr=rbox(p,ht+tl[:,1]*.072,tl,(.120,.080,.134),.060);pin=ell(p,ht+tl@np.array([0,.168,.02]),tl,(.020,.040,.12));return np.minimum(brim*.8,U(-.0,cr) if False else np.maximum(cr,-pin))
    G.append(('hat',hat,lambda p:np.where((((p-ht)@tl)[:,1]>.008)&(((p-ht)@tl)[:,1]<.040)&(np.hypot(((p-ht)@tl)[:,0],((p-ht)@tl)[:,2])<.162),ID['band'],ID['hat']),[ht+tl[:,0]*.19,ht-tl[:,0]*.19,ht+tl[:,2]*.2,ht-tl[:,2]*.2,ht+tl[:,1]*.15],.05))
    return G,P,hc
W_,H_=1300,1330;OX,OY=330,1290            # drawing sheet, metres -> px around the start point
def trace(i):
    G,P,hc=pose(i);Z=np.full((H_,W_),-9.);C=np.zeros((H_,W_),int);S=np.zeros((H_,W_),int);NL=np.zeros((H_,W_));Lt=n_(np.array([-.62,.50,.60]))
    for g,(nm,f,pt,B,r) in enumerate(G):
        B=np.array(B);sx=OX-B[:,0]*SC;sy=OY-B[:,1]*SC;x0,x1=int(max(0,sx.min()-r*SC)),int(min(W_,sx.max()+r*SC));y0,y1=int(max(0,sy.min()-r*SC)),int(min(H_,sy.max()+r*SC))
        gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));gx,gy=gx.ravel(),gy.ravel();p=np.stack([(OX-gx)/SC,(OY-gy)/SC,np.full(len(gx),B[:,2].max()+r+.02)],1);zmin=B[:,2].min()-r-.02
        act=np.arange(len(p));hit=[]
        for _ in range(46):
            d=f(p[act]);h=d<.0009;hit.append(act[h]);act=act[~h];p[act,2]-=np.maximum(d[~h]*.9,.0007);act=act[p[act,2]>zmin]
            if not len(act):break
        k=np.concatenate(hit);k=k[p[k,2]>Z[gy[k],gx[k]]]
        if not len(k):continue
        q=p[k];e=.002;N=np.stack([f(q+e*a)-f(q-e*a) for a in np.eye(3)],1);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
        Z[gy[k],gx[k]]=q[:,2];C[gy[k],gx[k]]=pt(q);S[gy[k],gx[k]]=g+1;NL[gy[k],gx[k]]=N@Lt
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
    face={ID[k] for k in('white','dark','lidc','cheek','band')}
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
    out['_masks']=(sil,jump,mat,C,S);out['fold']=folds(i,P,Z);out['P']={k:[round(float(OX-v[0]*SC),1),round(float(OY-v[1]*SC),1)] for k,v in P.items()};return out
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
    a=sys.argv[1]
    idx=[int(v) for v in a.split(',')] if ',' in a else list(range(int(a),len(M['T']),int(sys.argv[2])));R={}
    for i in idx:
        o=cel(i);sil,jump,mat,C,S=o.pop('_masks');o['ink']=lines(sil,jump,mat,C>0);R[i]=o
    json.dump(R,open(sys.argv[4] if len(sys.argv)>4 else f'cels_{a.replace(",","_")}.json','w'),separators=(',',':'))
