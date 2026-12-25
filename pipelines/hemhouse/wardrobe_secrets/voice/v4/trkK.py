# voice track for script v4: slower, a breath between scenes. gap before, tempo, longest pause kept
import subprocess,sys,json,numpy as np,soundfile as sf
SR=44100
T=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
O=[('n01',0,.45),('n02',.45,.45),('n03',.45,.35),('r1',.18,.35),('n04',.5,.4),('n05',.45,.35),('r2',.2,.4),('n06',.28,.35),('n07',.5,.5),('n08',.45,.45),('r3',.2,.4),('n09',.3,.45),('n10',.6,.45),('n11',.5,.45),('n12',.5,.35),('p1',.25,.35),('n13',.25,.35),('n14',.45,.35),('r4',.28,.45),('n15',.5,.45),('j1',.25,.4),('n16',.5,.45),('n17',.6,.55),('n18',.5,.45),('n19',.5,.4),('n20',.55,.5),('n21',.6,.5),('n22',.45,.4),('n23',.45,.35),('n24',.5,.3)]
NEW='n03 n10 n11 n14 n22 n23'.split()
import emoK
TX={a:b for a,b,c in emoK.P+emoK.S}
def one(k):
    n,_,kp=O[k];src=f'k/B_{n}_{2 if n in NEW else 1}.wav' if n[0] in 'nr' else f'k/{n}_1.wav';subprocess.run([sys.executable,'/home/user/Hue-Hem/skill/one-take-story/scripts/tighten.py',f'k/T_{n}.wav',str(tempo(src,n)),str(kp),src],check=True,stdout=subprocess.DEVNULL)
def tempo(src,n):   # bring any line above 180 words a minute down towards it, never by more than 14%
    if n[0]!='n': return 1.0
    y,r=sf.read(src);y=y if y.ndim==1 else y.mean(1);e=np.where(np.abs(y)>.012)[0];d=(e[-1]-e[0])/r;w=len(TX[n].split())/d*60
    return round(max(.86,min(1.0,180/w)),3)
def level(y): a=np.abs(y);v=y[a>.02];return y*(.10/np.sqrt((v**2).mean()))
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    list(ThreadPoolExecutor(4).map(one,range(len(O))))
    t=0;tr=[];P=[]
    for n,g,_ in O:
        y,r=sf.read(f'k/T_{n}.wav');y=y if y.ndim==1 else y.mean(1);assert r==SR
        e=np.where(np.abs(y)>.012)[0];y=level(y[max(0,e[0]-900):e[-1]+2600]);y[:200]*=np.linspace(0,1,200);y[-1500:]*=np.linspace(1,0,1500);t+=g
        P.append([n,round(t,3),round(t+len(y)/SR,3)]);tr.append((t,y));t+=len(y)/SR-.04
    t+=.35;n=int(.85*SR);k=np.fft.rfftfreq(n,1/SR);w=np.fft.irfft(np.fft.rfft(np.random.default_rng(3).normal(size=n))*np.exp(-((k-3300)/1500)**2),n);x=np.arange(n)/SR
    y=w/np.abs(w).max()*.16*np.minimum(1,x/.09)*np.minimum(1,(.85-x)/.35);P.append(['shh',round(t,3),round(t+.85,3)]);tr.append((t,y));t+=.85   # the postman's "Shhh"
    o=np.zeros(int((t+.5)*SR))
    for a,y in tr:i=int(a*SR);o[i:i+len(y)]+=y[:len(o)-i]
    sf.write('k/voice.wav',np.clip(o,-1,1),SR);json.dump(P,open('k/plan.json','w'));print(round(t,1),P)
