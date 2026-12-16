import numpy as np, wave, json, sys
lg=sys.argv[1];SR=48000;LL=json.load(open(lg+'/lines.json'));D=LL[-1]['end']+3;N=int(D*SR)
w=wave.open(lg+'/vo.wav');vo=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768;vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
rng=np.random.default_rng(5);L={l['id']:l for l in LL}
def env(n,a,r):x=np.arange(n)/SR;return np.minimum(x/a,1)*np.exp(-x/r)
def add(buf,x,s,g=1):
    i=int(s*SR)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0:buf[i:i+n]+=x[:n]*g
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
mus=np.zeros(N);fx=np.zeros(N)
def pad(s,e,chords,g=.025,bar=4.0,oct=1.0):
    bi=0;t=s
    while t<e:
        ch=chords[bi%len(chords)];dd=min(bar*1.3,e-t+1.5);n=int(dd*SR);x=np.arange(n)/SR;en=np.minimum(x/1.2,1)*np.minimum(1,np.maximum(0,(dd-x)/1.0))
        for f in ch:
            for det in (1,1.004):add(mus,np.sin(2*np.pi*f*oct*det*x)*en,t,g)
        bi+=1;t+=bar
def piano(s,e,notes,g=.035,step=1.0):
    t=s;i=0
    while t<e:
        f=notes[i%len(notes)];n=int(2.5*SR);x=np.arange(n)/SR;add(mus,(np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x))*env(n,.004,.8),t,g);t+=step;i+=1
def drone(s,e,f=55,g=.05):
    n=int((e-s)*SR);x=np.arange(n)/SR;en=np.minimum(x/2,1)*np.minimum(1,(e-s-x)/1.5);add(mus,(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*1.5*x+np.sin(x*.7)))*en,s,g)
def pulse(s,e,g=.35,rate=.5):
    t=s
    while t<e:
        n=int(.25*SR);x=np.arange(n)/SR;add(mus,np.sin(2*np.pi*48*x)*np.exp(-x*16),t,g);t+=rate
def boom(s,g=.6):
    n=int(3*SR);x=np.arange(n)/SR;add(fx,np.sin(2*np.pi*(38+60*np.exp(-x*4))*x)*np.exp(-x*1.4),s,g);add(fx,lp(rng.standard_normal(n),200)*np.exp(-x*2),s,g*.7)
def ping(s,g=.12):
    n=int(.6*SR);x=np.arange(n)/SR;add(fx,(np.sin(2*np.pi*1320*x)+np.sin(2*np.pi*1980*x))*env(n,.002,.12),s,g)
def whoosh(s,g=.22):n=int(.7*SR);add(fx,lp(rng.standard_normal(n),60)*np.sin(np.linspace(0,np.pi,n))**2,s,g)
def riser(s,d,g=.15):n=int(d*SR);x=np.arange(n)/SR;add(fx,lp(rng.standard_normal(n),30)*(x/d)**2,s,g)
Am=(220,261.6,329.6);F=(174.6,220,261.6);C=(130.8,196,261.6);G=(196,246.9,293.7);Dm=(146.8,174.6,220);E=(164.8,207.7,246.9)
st=lambda i:L[i]['start'];en=lambda i:L[i]['end']
drone(0,st('t1'),49,.05);ping(st('o3')+.9,.15);pulse(st('o4'),st('t1')-.3,.25,.75)
riser(st('t1')-2,2);boom(st('t1')-.05)
drone(st('p1')-.3,st('q1')-.3,55,.045);pulse(st('p1'),st('q1')-.5,.18,.5);[ping(st(i)+.2,.08) for i in ('p2','p3')]
whoosh(st('q1')-.6);pad(st('q1')-.3,st('r1')-.5,[Am,F,Dm,E],.02);piano(st('q2'),en('q4'),[440,523.3,659.3,523.3],.022,.75)
drone(st('q5')-.3,st('r1')-.4,49,.05);boom(st('q6')+.2,.25)
piano(st('r1')-.3,en('r2'),[523.3,659.3,784,659.3],.03,.5);boom(en('r2')+.1,.3);drone(st('r3'),en('r5')+.4,52,.05)
pad(st('r6')-.3,en('r8')+.6,[Am,F,C,G],.025);piano(st('r6'),en('r8'),[220,329.6,440,523.3],.03,.8)
pad(st('s0')-.3,en('s4')+.5,[C,G,Am,F],.022);[ping(st(i)-.1,.07) for i in ('s1','s2','s3','s4')]
pad(st('e1')-.3,D,[F,C,G,C],.03);boom(st('e2')+1.5,.3);piano(st('e1'),en('e2'),[523.3,659.3,784,1046.5],.03,.6)
ve=np.convolve(np.abs(vo),np.ones(4800)/4800,'same');mus*=1-0.5*np.clip(ve/0.04,0,1)
out=vo+mus+fx;out[-int(2.5*SR):]*=np.linspace(1,0,int(2.5*SR));out/=np.abs(out).max()*1.12
s=(np.stack([out,out],1)*32767).astype(np.int16);w=wave.open(lg+'/mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(s.tobytes());w.close();print(lg,D)
