import sys,numpy as np,soundfile as sf,subprocess,librosa,re
from faster_whisper import WhisperModel
M=WhisperModel('small.en',compute_type='int8',cpu_threads=4);R=24000
def tidy(y,cap=.17,keep=()):
    """cap silences; keep=[(time,len)] are the earned ones"""
    h=240;e=np.array([np.sqrt(np.mean(y[i:i+h]**2)) for i in range(0,len(y)-h,h)]);q=e<e.max()*.022;out=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i]:j+=1
        s=y[i*h:j*h]
        if q[i]:
            c=cap
            for t,l in keep:
                if i*h/R-.15<=t<=j*h/R+.15:c=l
            m=int(c*R)
            if len(s)>m:
                a=m//2;f=min(120,a);s=np.concatenate([s[:a]*np.r_[np.ones(a-f),np.linspace(1,0,f)],s[-(m-a):]*np.r_[np.linspace(0,1,f),np.ones(m-a-f)]])
        out.append(s);i=j
    return np.concatenate(out)
def tempo(y,k):
    sf.write('/tmp/claude-0/s/503862990900/scratchpad/tts/_a.wav',y,R);subprocess.run(['ffmpeg','-v','error','-y','-i','_a.wav','-af',f'rubberband=tempo={k}' ,'_b.wav'],check=True);return sf.read('_b.wav')[0]
lev=lambda y,d=-20:y*10**((d-20*np.log10(np.sqrt(np.mean(y[np.abs(y)>.01]**2))))/20)
src,name,k=sys.argv[1],sys.argv[2],float(sys.argv[3])
y,_=librosa.load(src,sr=R);W=[w for s in M.transcribe(librosa.resample(y,orig_sr=R,target_sr=16000),word_timestamps=True)[0] for w in s.words]
c=lambda w:re.sub('[^a-z]','',w.word.lower())
print(' '.join(w.word.strip() for w in W))
def find(p,after=0):
    p=p.split()
    for i in range(len(W)-len(p)+1):
        if W[i].start>=after and all(c(W[i+j])==p[j] for j in range(len(p))):return i
    raise SystemExit('missing '+' '.join(p))
i1=find('and the crazy');i2=find('and he found');so=find('sometimes')
def cutpt(i): # quietest spot between words
    a,b=int((W[i-1].end-.05)*R),int((W[i].start+.08)*R);b=max(b,a+2400);e=[np.mean(y[q:q+240]**2) for q in range(a,b,120)];return a+120*int(np.argmin(e))
c1,c2=cutpt(i1),cutpt(i2);ea=[(W[so].start-.1,.38)]
A,B,D=y[:c1],y[c1:c2],y[c2:]
A,B=tidy(A),tidy(B);D=tidy(D,keep=[(t-c2/R,l) for t,l in ea])
A,B,D=[lev(tempo(q,k)) for q in(A,B,D)]
b=[tidy(np.trim_zeros(librosa.effects.trim(librosa.load(f's/bro{j}_{t}.wav',sr=R)[0],top_db=32)[0])) for j,t in((0,1),(1,1),(2,1))]
b=[lev(q,-18.5) for q in b];sc,_=librosa.load('/home/user/Hue-Hem/pipelines/hemhouse/case04_madras/audio/sounds/scream.wav',sr=R);sc=lev(sc,-16)
z=lambda s:np.zeros(int(s*R))
o=np.concatenate([z(.08),A,z(.12),b[0],z(.02),sc[:int(1.5*R)],z(.12),B,z(.1),b[1],z(.12),D,z(.22),b[2],z(.35)]);o=np.clip(o,-.97,.97)
sf.write(f's/{name}.wav',o,R);print(name,round(len(o)/R,1),[round(len(q)/R,1) for q in(A,B,D)])
