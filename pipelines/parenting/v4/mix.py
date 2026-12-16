import numpy as np, wave, json
SR=48000;LL=json.load(open('lines.json'));D=LL[-1]['end']+3;N=int(D*SR)
w=wave.open('vo.wav');vo=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
if w.getnchannels()==2: vo=vo[::2]
vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
rng=np.random.default_rng(3)
L={l['id']:l for l in LL}
def env(n,a,r):x=np.arange(n)/SR;return np.minimum(x/a,1)*np.exp(-x/r)
def add(buf,x,s,g=1):
    i=int(s*SR)
    if i<0: x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0: buf[i:i+n]+=x[:n]*g
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
def seg(a,b):return L[a]['start']-.35, L[b]['end']+.6
# --- layers
mus=np.zeros(N)
def party(s,e,g=.22):   # muffled party beat (heard through a wall)
    bpm=104;bt=60/bpm;t=s
    while t<e:
        n=int(.35*SR);x=np.arange(n)/SR;kick=np.sin(2*np.pi*(50+90*np.exp(-x*30))*x)*np.exp(-x*9);add(mus,kick,t,g)
        n2=int(.25*SR);x2=np.arange(n2)/SR;b=np.sin(2*np.pi*55*x2)*np.exp(-x2*6);add(mus,b,t+bt/2,g*.6)
        t+=bt
def pad(s,e,chords,g=.03,bar=4.0,oct=1.0):
    bi=0;t=s
    while t<e:
        ch=chords[bi%len(chords)];n=int(min(bar*1.3,e-t+1.5)*SR);x=np.arange(n)/SR;dd=n/SR
        en=np.minimum(x/1.2,1)*np.minimum(1,np.maximum(0,(dd-x)/1.0))
        for f in ch:
            for det in (1,1.004):add(mus,np.sin(2*np.pi*f*oct*det*x)*en,t,g)
        bi+=1;t+=bar
def piano(s,e,notes,g=.05,step=1.0):
    t=s;i=0
    while t<e:
        f=notes[i%len(notes)];n=int(2.5*SR);x=np.arange(n)/SR
        add(mus,(np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)+.12*np.sin(6*np.pi*f*x))*env(n,.004,.8),t,g);t+=step;i+=1
def drone(s,e,f=55,g=.06):
    n=int((e-s)*SR);x=np.arange(n)/SR;en=np.minimum(x/2,1)*np.minimum(1,(e-s-x)/1.5)
    add(mus,(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*1.5*x+np.sin(x*.7)))*en,s,g)
def heart(s,e,g=.5,rate=1.15):
    t=s
    while t<e:
        for d,a in((0,1),(.22,.7)):
            n=int(.25*SR);x=np.arange(n)/SR;add(mus,np.sin(2*np.pi*48*x)*np.exp(-x*18),t+d,g*a)
        t+=rate
fx=np.zeros(N)
def boom(s,g=.7):
    n=int(3*SR);x=np.arange(n)/SR;add(fx,np.sin(2*np.pi*(38+60*np.exp(-x*4))*x)*np.exp(-x*1.4),s,g)
    add(fx,lp(rng.standard_normal(n),200)*np.exp(-x*2),s,g*.8)
def whoosh(s,g=.25):n=int(.7*SR);x=lp(rng.standard_normal(n),60)*np.sin(np.linspace(0,np.pi,n))**2;add(fx,x,s,g)
def riser(s,d,g=.18):
    n=int(d*SR);x=np.arange(n)/SR;add(fx,lp(rng.standard_normal(n),30)*(x/d)**2,s,g)
def chime(s,g=.06):
    for f,dl in [(1046.5,0),(1568,.08),(2093,.16)]:nn=int(1.5*SR);xx=np.arange(nn)/SR;add(fx,np.sin(2*np.pi*f*xx)*env(nn,.003,.5),s+dl,g)
def tick(s,e,g=.06):
    t=s
    while t<e:
        n=int(.03*SR);add(fx,rng.standard_normal(n)*np.exp(-np.arange(n)/SR*200),t,g);t+=.5
Am=(220,261.6,329.6);F=(174.6,220,261.6);C=(130.8,196,261.6);G=(196,246.9,293.7);Dm=(146.8,174.6,220);E=(164.8,207.7,246.9)
# cold open: party
s,e=0,L['o6']['end']+.2;party(s,e)
crowd=lp(rng.standard_normal(int((e-s)*SR)),400)*.5;add(fx,crowd,s,.25)
# freeze: everything cuts, heartbeat + drone + clock
fz=L['o6']['end']+.25;boom(fz,.45);heart(fz+.3,L['o9']['end']+.4);drone(fz,L['o9']['end']+.6,49,.05);tick(fz+.4,L['o9']['end'])
riser(L['t1']['start']-2.2,2.2);boom(L['t1']['start']-.05,.8)
# childhood: warm & playful
s,_=seg('a1','a1');piano(s,L['a5']['end'],[523.3,659.3,784,659.3],.035,.5);pad(s,L['a8']['end']+.5,[C,F,G,C],.018)
whoosh(L['a1']['start']-.8)
# adults laughing -> lesson: darkens
s,e=seg('a9','a10');drone(s,e+.6,55,.05);pad(s,e,[Am,F],.02,oct=.5)
# mom: silence then soft
s=L['m1']['start'];boom(s-.05,.25);pad(L['m2']['start'],L['m7']['end'],[Am,F,C,G],.02);piano(L['m3']['start'],L['m6']['end'],[440,523.3,659.3,523.3],.025,1.0)
riser(L['m8']['start']+.5,2.5,.1)
# hug: light comic
s,e=seg('b1','b6');piano(s,e,[392,493.9,587.3,493.9],.03,.5);pad(s,e,[G,C],.015)
s,e=seg('b7','b7');pad(s,e,[F,C,G,Am],.025)
# ball
s,e=seg('c1','c6');piano(s,L['c3']['end'],[523.3,587.3],.02,.75);chime(L['c5']['end']-.4,.05)
# sunset with papa: emotional
s,e=seg('d1','d4');pad(s,e+1,[Am,F,C,E],.03,bar=4);piano(s+1,e,[220,329.6,440,523.3,440,329.6],.035,.6)
# back to party: beat again, then cuts at "ना"
s=L['e1']['start']-.4;whoosh(s-.3);party(L['e1']['end'],L['e2']['start']-.1,.2)
add(fx,lp(rng.standard_normal(int(3*SR)),400)*.5,L['e1']['end'],.2)
heart(L['e2']['end']+.1,L['e4']['start'],.6,1.0);drone(L['e2']['start'],L['e4']['start']+.5,49,.06)
# release
s=L['e4']['start'];chime(s-.2,.05);pad(s,L['f3']['end']+.5,[C,G,Am,F],.03);piano(L['f1']['start'],L['f3']['end'],[523.3,659.3,784,1046.5,784,659.3],.03,.5)
s=L['g1']['start'];pad(s,D,[F,C,G,C],.03);boom(L['g2']['start']+.9,.3)
# duck music under voice
ve=np.convolve(np.abs(vo),np.ones(4800)/4800,'same');mus*=1-0.5*np.clip(ve/0.04,0,1)
out=vo+mus+fx;out[-int(2.5*SR):]*=np.linspace(1,0,int(2.5*SR));out/=np.abs(out).max()*1.12
s=(np.stack([out,out],1)*32767).astype(np.int16);w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(s.tobytes());w.close();print(D)
