# the whole voice track: narrator B pace, every other character in their own voice, gaps set by hand
import subprocess,sys,json,numpy as np,soundfile as sf
SR=44100
O=[('n1','n',0,1.15,.36),('n2','n',.16,1.19,.26),('boss','c',.50,1.06,.6),('n3','n',.34,1.23,.18),('auntie','c',.22,1.08,.35),('n4','n',.16,1.22,.20),('cousin1','c',.08,1.14,.40),('n5','n',.06,1.1,.4),('cousin2','c',.10,1.06,.5),('n6','n',.16,1.24,.16),('sister','c',.34,1.10,.40),('n7','n',.14,1.18,.26),('gran1','c',.16,1.15,.34),('n8','n',.12,1.20,.24),('gran2','c',.18,1.18,.26),('n9','n',.16,1.21,.20),('n10','n',.20,1.17,.30)]
def one(k):
    n,t,_,tp,kp=O[k];src=f'j/B_{n}_1.wav' if t=='n' else f'j/{n}_1.wav';subprocess.run([sys.executable,'/home/user/Hue-Hem/skill/one-take-story/scripts/tighten.py',f'j/T_{n}.wav',str(tp),str(kp),src],check=True,stdout=subprocess.DEVNULL)
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    list(ThreadPoolExecutor(4).map(one,range(len(O))))
    t=0;tr=[];P=[]
    for n,k,g,_,_ in O:
        y,r=sf.read(f'j/T_{n}.wav');y=y if y.ndim==1 else y.mean(1);assert r==SR
        e=np.where(np.abs(y)>.012)[0];y=y[max(0,e[0]-900):e[-1]+2600];y[:200]*=np.linspace(0,1,200);y[-1500:]*=np.linspace(1,0,1500);t+=g
        if n.startswith('gran'):y=y*1.1
        P.append([n,round(t,3),round(t+len(y)/SR,3)]);tr.append((t,y));t+=len(y)/SR-.04
    o=np.zeros(int((t+.5)*SR))
    for a,y in tr:i=int(a*SR);o[i:i+len(y)]+=y
    sf.write('j/voice.wav',np.clip(o,-1,1),SR);json.dump(P,open('j/plan.json','w'));print(round(t,1),P)
