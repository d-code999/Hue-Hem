import numpy as np, wave, json
SR=48000;LL=json.load(open('lines.json'));L={l['id']:l for l in LL}
D=LL[-1]['end']+1.8;N=int(D*SR)
w=wave.open('vo.wav');vo=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
rng=np.random.default_rng(5)
def env(n,a=.005,r=.2):
    t=np.arange(n)/SR;return np.minimum(t/a,1)*np.exp(-t/r)
def tone(f,d,r=.2,h=(1,.35,.12),a=.004):
    n=int(d*SR);t=np.arange(n)/SR;return sum(x*np.sin(2*np.pi*f*(k+1)*t) for k,x in enumerate(h))*env(n,a,r)
def add(buf,x,t,g=1.):
    i=int(t*SR);n=min(len(x),N-i)
    if n>0:buf[i:i+n]+=x[:n]*g
def sweep(f0,f1,d):
    n=int(d*SR);f=np.geomspace(f0,f1,n);return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.005,d/2.5)
def noise(d,lp=20):
    n=int(d*SR);return np.convolve(rng.standard_normal(n),np.ones(lp)/lp,'same')
# mode timeline: segments of mode from line start to next line start
segs=[]
for i,l in enumerate(LL):
    e=LL[i+1]['start'] if i+1<len(LL) else D
    segs.append((l['start'] if i else 0,e,l['mode']))
# merge consecutive same mode
M=[]
for a,b,m in segs:
    if M and M[-1][2]==m: M[-1]=(M[-1][0],b,m)
    else: M.append((a,b,m))
P=np.zeros(N);Nn=np.zeros(N);E=np.zeros(N);fx=np.zeros(N)
# P: bouncy pluck 104bpm
b=60/104;prog=[(261.6,329.6,392),(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7)];k=0;t=0.
while t<D:
    ch=prog[(k//8)%4];add(P,tone(ch[[0,2,1,2,0,2,1,2][k%8]]*2,.4,.12),t,.10)
    if k%4==0:add(P,tone(ch[0]/2,.5,.25,(1,.2)),t,.22)
    if k%2==1:add(P,noise(.04,3)*env(int(.04*SR),.001,.01),t,.05)
    k+=1;t+=b/2
# N: music box arpeggio slow + warm pad (A minor -> F -> C -> G)
b2=60/72;prog2=[(220,261.6,329.6),(174.6,220,261.6),(261.6,329.6,392),(196,246.9,293.7)];k=0;t=0.
while t<D:
    ch=prog2[(k//6)%4];add(Nn,tone(ch[[0,1,2,1,2,1][k%6]]*4,1.2,.5,(1,.08,.3),.002),t,.07)
    if k%6==0:
        for f in ch:add(Nn,tone(f,b2*6,b2*3,(1,.25),.6),t,.05)
    k+=1;t+=b2/2
# E: low drone
tt=np.arange(N)/SR;E[:]=(np.sin(2*np.pi*55*tt)*.06+np.sin(2*np.pi*82.4*tt)*.03)
Sd=np.zeros(N);b3=1.0;k=0;t=0.
while t<D:
    ch=[(146.8,174.6,220),(116.5,146.8,174.6)][(k//2)%2]
    for f in ch:add(Sd,tone(f,b3*4,b3*2.5,(1,.3,.1),.8),t,.06)
    add(Sd,tone(ch[2]*2,b3*2,b3,(1,.1),.05),t+b3,.04);k+=1;t+=b3*2
bed=np.zeros(N)
for a,bb,m in M:
    i0,i1=int(a*SR),int(bb*SR);src={'P':P,'N':Nn,'E':E,'S':Sd}[m]
    g=np.ones(i1-i0);f=int(.35*SR)
    if len(g)>2*f:g[:f]=np.linspace(0,1,f);g[-f:]=np.linspace(1,0,f)
    bed[i0:i1]+=src[i0:i1]*g
ve=np.convolve(np.abs(vo),np.ones(4800)/4800,'same');bed*=1-0.5*np.clip(ve/0.05,0,1)
# sfx
def whoosh(t,g=.16):x=noise(.45,40);add(fx,x*np.sin(np.linspace(0,np.pi,len(x)))**2,t,g)
def boom(t,g=.5):
    add(fx,sweep(90,38,1.2),t,g);add(fx,noise(.3,200)*env(int(.3*SR),.002,.08)*.5,t,g)
def chime(t,g=.12):
    for f,dt in [(1568,0),(2093,.09),(2637,.18)]:add(fx,tone(f,.8,.3),t+dt,g)
def ching(t,g=.14):add(fx,tone(2349,.7,.25)+tone(3136,.7,.18)*.6,t,g)
add(fx,sweep(180,900,.35),0.1,.3)
for i,l in enumerate(LL):
    prev=LL[i-1] if i else None
    if l['img'] and (not prev or prev['img']!=l['img']): whoosh(l['start']-.2,.12)
    if l['mode']=='E' and (not prev or prev['mode']!='E'): boom(l['start']-.15,.45)
    if l['mode']=='N' and prev and prev['mode']!='N': chime(l['start']-.3,.1)
def womp(t,g=.2):
    for k,(f,d) in enumerate([(392,.32),(370,.32),(349,.32),(330,1.1)]):
        n=int((d+.15)*SR);tt=np.arange(n)/SR;vib=1+(.012*np.sin(2*np.pi*6*tt) if k==3 else 0)
        x=sum(h*np.sin(2*np.pi*f/2*(i+1)*np.cumsum(vib*np.ones(n))/SR) for i,h in enumerate((1,.6,.4,.2)))*env(n,.03,d*.7)
        add(fx,x,t+k*.36,g)
def tada(t,g=.16):
    for f,dt in [(523.3,0),(659.3,.07),(784,.14),(1046.5,.21)]:add(fx,tone(f,1.4,.6,(1,.4,.2)),t+dt,g)
    for i in range(14):add(fx,tone(2000+rng.random()*3000,.25,.08),t+.25+i*.05,.05)
def whoop(t,g=.2):add(fx,sweep(300,1400,.5),t,g);tada(t+.35,.12)
def drumroll(t0,t1,g=.35):
    t=t0
    while t<t1:
        k=(t-t0)/(t1-t0);add(fx,noise(.05,2)*env(int(.05*SR),.001,.015),t,g*(.25+.75*k));t+=.07-.035*k
    add(fx,noise(1.2,1)*env(int(1.2*SR),.002,.35),t1,g*.8);add(fx,sweep(110,50,.6),t1,g)
def deflate(t,g=.18):
    n=int(1.0*SR);add(fx,sweep(700,90,1.0)*(1+.5*np.sin(np.linspace(0,60,n))),t,g)
def washer(t0,t1,g=.12):
    n=int((t1-t0)*SR);tt=np.arange(n)/SR;x=noise(t1-t0,60)[:n]*(0.6+0.4*np.sin(2*np.pi*1.6*tt))+np.sin(2*np.pi*48*tt)*.3
    x*=np.clip(np.minimum(tt/.4,(tt[-1]-tt)/.4),0,1);add(fx,x,t0,g)
def tick(t0,t1,g=.08):
    t=t0
    while t<t1:add(fx,noise(.02,1)*env(int(.02*SR),.0005,.004),t,g);t+=.5
washer(L['wash']['start'],L['wash']['end']+.3)
tick(L['judge']['start'],L['judge']['end'])
drumroll(L['drum']['end']-.1,L['r1']['start']-.05)
tada(L['r1']['end']-.6,.16)
womp(L['r2']['end']+.05,.22)
whoop(L['r3']['end']-.2,.18)
deflate(L['ouch']['end']+.05,.15)
for id_ in ['t1','t2','t3']: ching(L[id_]['start']+.1,.12)
add(fx,sweep(300,1200,.4),L['follow']['start']+.3,.2)
out=vo+bed+fx;out[-int(1.4*SR):]*=np.linspace(1,0,int(1.4*SR));out/=np.abs(out).max()*1.08
s=(np.stack([out,out],1)*32767).astype(np.int16)
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(s.tobytes());w.close();print(D,M)
