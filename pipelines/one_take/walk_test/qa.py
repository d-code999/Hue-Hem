"""Numbers a robotic walk fails: feet that slide, limbs that change length, joints that snap, parts that all start together."""
import json,numpy as np
M=json.load(open('motion.json'));X={k:np.array(v) for k,v in M['X'].items()};Q={k:np.array(v) for k,v in M['Q'].items()};f=24;ok=lambda b:'PASS' if b else 'LOOK'
for s in('Left','Right'):
    a=X[s+'ToeBase'];v=np.linalg.norm(np.gradient(a,axis=0)[:,[0,2]],axis=1)*f;pl=(v<.25)&(a[:,1]<a[:,1].min()+.035);sl=0;r=[]
    i=0
    while i<len(pl):
        if pl[i]:
            j=i
            while j<len(pl) and pl[j]:j+=1
            if j-i>5:r.append((round(i/f,2),round(j/f,2),round(100*np.linalg.norm((a[j-1]-a[i])[[0,2]]),1)))
            i=j
        else:i+=1
    print(ok(max(x[2] for x in r)<2),s,'foot planted from, to, slide in cm:',r)
for s in('Left','Right'):
    for a,b in(('UpLeg','Leg'),('Leg','Foot'),('Arm','ForeArm'),('ForeArm','Hand')):
        l=np.linalg.norm(X[s+a]-X[s+b],axis=1);print(ok(np.ptp(l)/l.mean()<.03),s,a,'length varies',f'{100*np.ptp(l)/l.mean():.1f}%')
yaw=lambda R:np.degrees(np.unwrap(np.arctan2(R[:,0,2],R[:,2,2])));h,c,p=yaw(Q['Head']),yaw(Q['Spine1']),yaw(Q['Hips']);w=slice(int(1.7*f),int(3.4*f))
half=lambda y:(np.argmax(np.abs(y[w]-y[w][0])>.5*np.abs(y[w][-1]-y[w][0]))+w.start)/f
a=[half(M_) for M_ in(np.cumsum(M['gaze'])*0+h,c,p)];print(ok(a[0]<a[1]<=a[2]+.05),'turn order, half-way times: head %.2f chest %.2f hips %.2f'%tuple(a))
print('biggest head turn per frame',round(np.abs(np.diff(h)).max(),1),'deg; hips',round(np.abs(np.diff(p)).max(),1));hy=X['Hips'][int(2.2*f):int(4.3*f),1];print('hip rise and fall while walking',round(100*np.ptp(hy),1),'cm')
