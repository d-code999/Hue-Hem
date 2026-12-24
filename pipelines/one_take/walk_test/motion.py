"""Cut the performance out of the recorded take, and add the acting the recording has no data for (eyes, lids, cloth lag).
Data: mocap.cs.cmu.edu, take 40_10 "wait for bus" (free to use; NSF EIA-0196217), BVH conversion by B. Hahne."""
import sys,json,numpy as np
from bvh import load,fk
J,D,ft=load(sys.argv[1]);D=D[1:];N,P,R=fk(J,D);src=np.arange(len(D))*ft
H=(P[:,N['Head_end'],1]-P[:,:,1].min(1)).max();P=P/H*1.78
# performance time -> source time. One quiet second of plain standing is taken out where head and body are still.
K=[(0,3.02),(1.62,4.86),(1.78,5.72),(5.0,8.98),(5.5,9.0)]
fps=24;T=np.arange(0,5.5,1/fps);S=np.interp(T,[k[0] for k in K],[k[1] for k in K])
def samp(A):
    i=np.clip(np.searchsorted(src,S)-1,0,len(src)-2);u=((S-src[i])/ft).reshape(-1,*[1]*(A.ndim-1));return A[i]*(1-u)+A[i+1]*u
names=['Hips','Spine','Spine1','Neck','Head','Head_end']+[a+b for a in('Left','Right') for b in('UpLeg','Leg','Foot','ToeBase','ToeBase_end','Shoulder','Arm','ForeArm','Hand','FingerBase')]
X={n:samp(P[:,N[n]]) for n in names};Q={n:samp(R[:,N[n]]) for n in('Hips','Spine1','Head','LeftFoot','RightFoot','LeftHand','RightHand')}
# smooth the join over 5 frames
def sm(A,a,b):
    A=A.copy();i,j=int(a*fps),int(b*fps);u=np.linspace(0,1,j-i+1);u=(u*u*(3-2*u)).reshape(-1,*[1]*(A.ndim-1));A[i:j+1]=A[i]*(1-u)+A[j]*u;return A
X={k:sm(v,1.5,1.92) for k,v in X.items()};Q={k:sm(v,1.5,1.92) for k,v in Q.items()}
for k,v in Q.items():
    U,_,Vt=np.linalg.svd(v);Q[k]=U@Vt
g=min(X['LeftToeBase'][:,1].min(),X['RightToeBase'][:,1].min())-.03
f=Q['Hips'][:12,:,2].mean(0);a0=np.arctan2(f[0],f[2])+np.radians(-14)   # camera stands a little to one side
B=np.array([[np.cos(a0),0,-np.sin(a0)],[0,1,0],[np.sin(a0),0,np.cos(a0)]])   # x right, y up, z to the viewer
o=X['Hips'][0]*[1,0,1]+[0,g,0]
X={k:(v-o)@B.T for k,v in X.items()};Q={k:B@v for k,v in Q.items()}
# he stares at the pavement in the recording: keep every turn of the head, lift the chin to look ahead
h=Q['Head'];yw=np.unwrap(np.arctan2(h[:,0,2],h[:,2,2]));pt=np.arcsin(np.clip(h[:,1,2],-1,1));pt=np.radians(-3)+(pt-np.median(pt))*.22;r=h[:,1,0]*.35
def eul(y,p,r):
    c,s=np.cos(y),np.sin(y);a,b=np.cos(p),np.sin(p);e,f=np.cos(r),np.sin(r)
    return np.array([[c,0,s],[0,1,0],[-s,0,c]])@np.array([[1,0,0],[0,a,b],[0,-b,a]])@np.array([[e,-f,0],[f,e,0],[0,0,1]])
Q['Head']=np.array([eul(*q) for q in zip(yw,pt,r)])
yaw=np.degrees(np.unwrap(np.arctan2(Q['Head'][:,0,2],Q['Head'][:,2,2])));pit=np.degrees(np.arcsin(Q['Head'][:,1,2]))
print('height',round(H,1),'head yaw',yaw[::12].round(),'pitch',pit[::12].round(),'hips x',X['Hips'][::12,0].round(2),'z',X['Hips'][::12,2].round(2))
# lock each planted foot to one spot on the ground, then re-solve the knee so the leg keeps its length
for s in('Left','Right'):
    an,to=X[s+'Foot'],X[s+'ToeBase'];v=np.linalg.norm(np.gradient(to,axis=0)[:,[0,2]],axis=1)*fps;pl=(v<.30)&(to[:,1]<to[:,1].min()+.04);off=np.zeros((len(T),3));have=np.zeros(len(T),bool);i=0
    while i<len(T):
        if pl[i]:
            j=i
            while j<len(T) and pl[j]:j+=1
            if j-i>4:off[i:j,[0,2]]=(np.median(to[i:j],axis=0)-to[i:j])[:,[0,2]];have[i:j]=True
            i=j
        else:i+=1
    k=np.where(have)[0]
    for c in(0,2):off[:,c]=np.interp(np.arange(len(T)),k,off[k,c])
    A,B,C=X[s+'UpLeg'],X[s+'Leg'],an+off;l1=np.linalg.norm(A-B,axis=1);l2=np.linalg.norm(B-an,axis=1);d=C-A;n=np.linalg.norm(d,axis=1);n2=np.minimum(n,(l1+l2)*.9995);u=d/n[:,None]
    h=(l1**2-l2**2+n2**2)/(2*n2);r=np.sqrt(np.maximum(l1**2-h**2,0));w=B-A;w=w-u*(w*u).sum(1)[:,None];w/=np.linalg.norm(w,axis=1)[:,None]+1e-9
    X[s+'Leg']=A+u*h[:,None]+w*r[:,None];X[s+'Foot']=A+u*n2[:,None];sh=X[s+'Foot']-an;X[s+'ToeBase']=to+off;X[s+'ToeBase_end']=X[s+'ToeBase_end']+off
# eyes lead the head: look where the head will be in 4 frames
gaze=np.clip((np.roll(yaw,-4)-yaw)/28,-1,1);gaze[-4:]=0;gaze+=.35*np.exp(-((T-5.2)/.2)**2)
sp=np.abs(np.gradient(yaw));lid=np.full(len(T),.30)
for c in [i for i in range(2,len(T)-3) if sp[i]>6 and sp[i]==sp[max(0,i-9):i+10].max()]+[int(2.35*fps),int(5.3*fps)]:
    for d,v in((-1,.62),(0,1),(1,1),(2,.6)):
        if 0<=c+d<len(T):lid[c+d]=max(lid[c+d],v)
# loose things follow late: a damped spring behind the body, solved on the clock
def lag(A,w,z):
    y=A[0].copy();v=np.zeros(3);o=[]
    for a in A:
        for _ in range(4):v+=((a-y)*w*w-2*z*w*v)/fps/4;y=y+v/fps/4
        o.append(y-a)
    return np.array(o)
hem=lag(X['Hips'],13,.38);hf=X['Head']+Q['Head'][:,:,0]*.13;hair=lag(hf,17,.32)
out=dict(fps=fps,T=T.tolist(),X={k:v.round(4).tolist() for k,v in X.items()},Q={k:v.round(4).tolist() for k,v in Q.items()},gaze=gaze.round(3).tolist(),lid=lid.tolist(),hem=hem.round(4).tolist(),hair=hair.round(4).tolist(),
 credit='Motion reference: mocap.cs.cmu.edu (NSF EIA-0196217), take 40_10; BVH conversion by B. Hahne')
json.dump(out,open('motion.json','w'))
