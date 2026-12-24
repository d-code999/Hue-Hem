"""Build one continuous performance out of several recorded takes, then add the acting on top.
Movement data: mocap.cs.cmu.edu (free to use; created with funding from NSF EIA-0196217), BVH conversion by B. Hahne.
play(clips, dur, view, keys, ...) -> motion dict for figure.py. clips: (take, src_from, src_to, speed); each is turned and moved to continue the last."""
import sys,json,numpy as np
from scipy.spatial.transform import Rotation as Ro,Slerp
sys.path.insert(0,__file__.rsplit('/',1)[0]+'/../walk_test' if '/' in __file__ else '../walk_test')
from bvh import load
FPS=24;BV={}
def take(d,n):
    if n in BV:return BV[n]
    J,D,ft=load(f'{d}/{n}.bvh');D=D[1:];k=0;L=[];root=None
    for j in J:
        r=Ro.identity(len(D))
        for c in j['c']:
            v=D[:,k];k+=1
            if 'pos' in c:
                if j['p']<0:root=np.zeros((len(D),3)) if root is None else root;root[:,'XYZ'.index(c[0])]=v
            else:r=r*Ro.from_euler(c[0].lower(),v[:,None],degrees=True)
        L.append(r.as_quat())
    o=np.array([j['o'] for j in J],float);BV[n]=(J,np.array(L).transpose(1,0,2),root,o,ft);return BV[n]
def at(T,s):
    J,L,root,o,ft=T;x=np.clip(s/ft,0,len(L)-1.001);i=int(x);u=x-i;a,b=L[i],L[i+1];b=np.where((a*b).sum(1)[:,None]<0,-b,b);q=a*(1-u)+b*u;return q/np.linalg.norm(q,axis=1)[:,None],root[i]*(1-u)+root[i+1]*u
yaw=lambda q:np.arctan2(*Ro.from_quat(q).as_matrix()[[0,2],2])
Ry=lambda a:Ro.from_euler('y',a)
def interp(K,T):   # eased keys: (time, value)
    t=[k[0] for k in K];v=[k[1] for k in K];o=[]
    for x in T:
        i=np.searchsorted(t,x,side='right')-1
        if i<0:o.append(v[0]);continue
        if i>=len(t)-1:o.append(v[-1]);continue
        u=(x-t[i])/(t[i+1]-t[i]);u=u*u*(3-2*u);o.append(v[i]*(1-u)+v[i+1]*u)
    return np.array(o,float)
def play(d,clips,dur,view=0,keys={},height=1.72,cross=.35,out=None,armw=0):
    T=np.arange(0,dur,1/FPS);seq=[];end=None;off=0.;tt=0.
    for n,a,b,sp in clips:
        K=take(d,n);seq.append([tt,tt+(b-a)/sp,K,a,sp]);tt+=(b-a)/sp
    q=[];p=[];A=[];prev=None                              # A: turn and shift that carry each clip on from the one before
    for i,(t0,t1,K,a,sp) in enumerate(seq):
        qa,ra=at(K,a);s=1/_H(K)*height
        if i==0:A.append((-yaw(qa[0]) if not clips[0][3]<0 else 0,ra*[1,0,1],np.zeros(3),s))
        else:
            _,_,K0,a0,sp0=seq[i-1];q0,r0=at(K0,a0+(t0-seq[i-1][0])*sp0);ps=A[-1];y=yaw(q0[0])+ps[0]-yaw(qa[0]);A.append((y,ra*[1,0,1],Ry(ps[0]).apply((r0-ps[1])*[1,0,1]*ps[3])+ps[2],s))
    g0=None
    def pose(i,t):
        t0,t1,K,a,sp=seq[i];Q_,r=at(K,a+(t-t0)*sp);y,c,o,s=A[i];Q_=Q_.copy();Q_[0]=(Ry(y)*Ro.from_quat(Q_[0])).as_quat();return Q_,Ry(y).apply((r-c)*s)+o
    for t in T:
        i=max(k for k in range(len(seq)) if seq[k][0]<=t+1e-9);Q_,r=pose(i,t)
        if i and t-seq[i][0]<cross:
            u=(t-seq[i][0])/cross;u=u*u*(3-2*u);Qb,rb=pose(i-1,t);Qb=np.where((Q_*Qb).sum(1)[:,None]<0,-Qb,Qb);Q_=Qb*(1-u)+Q_*u;Q_/=np.linalg.norm(Q_,axis=1)[:,None];r=rb*(1-u)+r*u
        q.append(Q_);p.append(r)
    J=seq[0][2][0];s=A[0][3];N={j['n']:i for i,j in enumerate(J)};q=np.array(q);p=np.array(p);n=len(T);R=[];P=[]
    V=Ry(np.radians(view)+(0))
    for k,j in enumerate(J):
        m=Ro.from_quat(q[:,k]).as_matrix()
        if j['p']<0:P.append(V.apply(p));R.append(V.as_matrix()@m)
        else:P.append(P[j['p']]+np.einsum('nij,j->ni',R[j['p']],j['o']*s));R.append(R[j['p']]@m)
    P=np.array(P).transpose(1,0,2);R=np.array(R).transpose(1,0,2,3)
    names=['Hips','Spine','Spine1','Neck','Head','Head_end']+[a+b for a in('Left','Right') for b in('UpLeg','Leg','Foot','ToeBase','ToeBase_end','Shoulder','Arm','ForeArm','Hand','FingerBase')]
    X={k:P[:,N[k]].copy() for k in names};Q={k:R[:,N[k]].copy() for k in('Hips','Spine1','Head')}
    g=min(X['LeftToeBase'][:,1].min(),X['RightToeBase'][:,1].min())-.03;o=X['Hips'][0]*[1,0,1]+[0,g,0]
    for k in X:X[k]=X[k]-o
    K=lambda k,v=0:interp(keys[k],T) if k in keys else np.full(n,float(v))
    # acting on the body: sink (knees give), shrug (shoulders up), lean (from the hips, sideways and forward)
    sink,shr,lx,lz=K('sink'),K('shrug'),K('leanx'),K('leanz');hy=X['Hips'][:,1].copy()
    for k in X:
        if any(w in k for w in('Leg','Foot','Toe')) and 'UpLeg' not in k:continue
        h=np.clip(X[k][:,1]-hy+.02,0,None);X[k][:,1]-=sink;X[k][:,0]+=lx*h;X[k][:,2]+=lz*h
        if any(w in k for w in('Arm','Hand','Finger','Shoulder')):X[k][:,1]+=shr
    # reach: keyed hand targets relative to the chest (x across, y up, z to viewer), arm solved to get there
    for s_ in('Left','Right'):
        if s_+'reach' not in keys:continue
        W=interp([(k[0],k[1]) for k in keys[s_+'reach']],T);tg=np.stack([interp([(k[0],k[2][c]) for k in keys[s_+'reach']],T) for c in range(3)],1);S=X[s_+'Arm'];E,H_=X[s_+'ForeArm'],X[s_+'Hand'];l1=np.linalg.norm(E-S,axis=1);l2=np.linalg.norm(H_-E,axis=1)
        chest=(X['LeftArm']+X['RightArm'])/2;G=H_*(1-W)[:,None]+(chest+tg)*W[:,None];d=G-S;m=np.linalg.norm(d,axis=1);m2=np.minimum(m,(l1+l2)*.995);u=d/m[:,None];h=(l1**2-l2**2+m2**2)/(2*m2);r=np.sqrt(np.maximum(l1**2-h**2,0))
        pole=np.array([.5 if s_=='Left' else -.5,-1,-.35]);w=pole-u*(u@pole)[:,None];w/=np.linalg.norm(w,axis=1)[:,None];E2=S+u*h[:,None]+w*r[:,None];X[s_+'ForeArm']=E*(1-W)[:,None]+E2*W[:,None];X[s_+'Hand']=S+u*m2[:,None];X[s_+'FingerBase']=X[s_+'Hand']+.09*(X[s_+'Hand']-X[s_+'ForeArm'])/l2[:,None]
    # head: keep the recorded life in it, aim it where the story needs
    H=Q['Head'];yw=np.unwrap(np.arctan2(H[:,0,2],H[:,2,2]));pt=np.arcsin(np.clip(H[:,1,2],-1,1));by=np.unwrap(np.arctan2(Q['Hips'][:,0,2],Q['Hips'][:,2,2]));res=pt-np.median(pt)
    aim=K('aim');ha=np.radians(K('hyaw'));ypr=np.array([yw*(1-aim)+(ha+(yw-by)*.18)*aim,np.radians(K('hpitch',3))+res*.25,H[:,1,0]*.35+np.radians(K('hroll'))]).T
    def eul(y,p_,r):
        c,s,a,b,e,f=np.cos(y),np.sin(y),np.cos(p_),np.sin(p_),np.cos(r),np.sin(r);return np.array([[c,0,s],[0,1,0],[-s,0,c]])@np.array([[1,0,0],[0,a,b],[0,-b,a]])@np.array([[e,-f,0],[f,e,0],[0,0,1]])
    Q['Head']=np.array([eul(*e) for e in ypr]);yd=np.degrees(np.unwrap(ypr[:,0]))
    for s_ in('Left','Right'):   # planted feet stay planted, legs keep their length
        an,to=X[s_+'Foot'].copy(),X[s_+'ToeBase'].copy();v=np.linalg.norm(np.gradient(to,axis=0)[:,[0,2]],axis=1)*FPS;pl=(v<.34)&(to[:,1]<to[:,1].min()+.045);of=np.zeros((n,3));hv=np.zeros(n,bool);i=0
        while i<n:
            if pl[i]:
                j=i
                while j<n and pl[j]:j+=1
                if j-i>3:of[i:j,[0,2]]=(np.median(to[i:j],axis=0)-to[i:j])[:,[0,2]];hv[i:j]=True
                i=j
            else:i+=1
        k=np.where(hv)[0]
        if len(k):
            for c in(0,2):of[:,c]=np.interp(np.arange(n),k,of[k,c])
        A_,B,C=X[s_+'UpLeg'],X[s_+'Leg'],an+of;l1=np.linalg.norm(P[:,N[s_+'UpLeg']]-P[:,N[s_+'Leg']],axis=1);l2=np.linalg.norm(P[:,N[s_+'Leg']]-P[:,N[s_+'Foot']],axis=1);dd=C-A_;m=np.linalg.norm(dd,axis=1);m2=np.minimum(m,(l1+l2)*.9995);u=dd/m[:,None];h=(l1**2-l2**2+m2**2)/(2*m2);r=np.sqrt(np.maximum(l1**2-h**2,0));w=B-A_;w=w-u*(w*u).sum(1)[:,None];w/=np.linalg.norm(w,axis=1)[:,None]+1e-9
        X[s_+'Leg']=A_+u*h[:,None]+w*r[:,None];X[s_+'Foot']=A_+u*m2[:,None];X[s_+'ToeBase']=to+of;X[s_+'ToeBase_end']=X[s_+'ToeBase_end']+of
    gz=K('gaze',99);auto=np.clip((np.roll(yd,-4)-yd)/28,-1,1);auto[-4:]=0;gaze=np.where(gz>50,auto,gz)
    lid=K('lid',.28)
    for b in keys.get('blink',[]):
        c=int(b*FPS)
        for e,v in((-1,.62),(0,1),(1,1),(2,.6)):
            if 0<=c+e<n:lid[c+e]=max(lid[c+e],v)
    def lag(A,w,z):
        y=A[0].copy();v=np.zeros(3);o=[]
        for a in A:
            for _ in range(4):v+=((a-y)*w*w-2*z*w*v)/FPS/4;y=y+v/FPS/4
            o.append(y-a)
        return np.array(o)
    walk=X['Hips'].copy();base=np.stack([np.convolve(np.pad(walk[:,c],12,mode='edge'),np.ones(25)/25,'valid') for c in range(3)],1)
    hem=np.clip(lag(X['Hips']-base*[1,0,1],13,.38),-.12,.12);hair=np.clip(lag((X['Head']+Q['Head'][:,:,0]*.13)-base*[1,0,1],15,.28),-.10,.10)
    M=dict(fps=FPS,T=T.round(4).tolist(),X={k:v.round(4).tolist() for k,v in X.items()},Q={k:v.round(4).tolist() for k,v in Q.items()},gaze=gaze.round(3).tolist(),lid=lid.round(3).tolist(),hem=hem.round(4).tolist(),hair=hair.round(4).tolist(),
      face={k:K(k,v).round(3).tolist() for k,v in dict(brow=0,frown=0,eye=1,open=0,wide=.5,smile=.5,puff=0).items()},x=base[:,0].round(4).tolist(),yaw=yd.round(1).tolist(),credit='Motion reference: mocap.cs.cmu.edu (NSF EIA-0196217)')
    if out:json.dump(M,open(out,'w'),separators=(',',':'))
    return M
def _H(K):
    J,L,root,o,ft=K;n=[j['n'] for j in J];l=lambda *k:sum(np.linalg.norm(o[n.index(x)]) for x in k);return l('LeftLeg','LeftFoot','LowerBack','Spine','Spine1','Neck','Neck1','Head','Head_end')*1.075
