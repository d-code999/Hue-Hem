import numpy as np
def load(p):
    L=open(p).read().split('\n');J=[];st=[];i=0;ch=[]
    while 'MOTION' not in L[i]:
        w=L[i].split()
        if w and w[0] in('ROOT','JOINT'):J.append(dict(n=w[1],p=st[-1] if st else -1,o=None,c=[]));cur=len(J)-1
        elif w and w[0]=='End':J.append(dict(n=J[cur]['n']+'_end',p=cur,o=None,c=[]));cur=len(J)-1
        elif w and w[0]=='{':st.append(cur)
        elif w and w[0]=='}':st.pop();cur=st[-1] if st else -1
        elif w and w[0]=='OFFSET':J[cur]['o']=np.array(list(map(float,w[1:4])))
        elif w and w[0]=='CHANNELS':J[cur]['c']=w[2:]
        i+=1
    n=int(L[i+1].split()[1]);ft=float(L[i+2].split()[-1]);D=np.array([list(map(float,l.split())) for l in L[i+3:i+3+n] if l.strip()]);return J,D,ft
def rot(a,d):
    a=np.radians(a);c,s=np.cos(a),np.sin(a);z=np.zeros_like(a);o=z+1
    return np.stack(dict(X=[o,z,z,z,c,-s,z,s,c],Y=[c,z,s,z,o,z,-s,z,c],Z=[c,-s,z,s,c,z,z,z,o])[d],-1).reshape(-1,3,3)
def fk(J,D):
    k=0;R=[];P=[]
    for j in J:
        t=np.tile(j['o'],(len(D),1)).astype(float);r=np.tile(np.eye(3),(len(D),1,1))
        for c in j['c']:
            v=D[:,k];k+=1
            if 'pos' in c:t[:,'XYZ'.index(c[0])]+=v if j['p']<0 else 0
            else:r=r@rot(v,c[0])
        if j['p']<0:R.append(r);P.append(t)
        else:R.append(R[j['p']]@r);P.append(P[j['p']]+np.einsum('nij,nj->ni',R[j['p']],t))
    return {j['n']:i for i,j in enumerate(J)},np.array(P).transpose(1,0,2),np.array(R).transpose(1,0,2,3)
