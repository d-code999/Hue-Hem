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

import os
# take, tempo, level, earned pauses (word it comes before, seconds)
S=[("1open_2",1.05,-20,[]),("2pink_2",1.08,-21.5,[("oh",.36)]),("3ny_1",1.1,-20,[]),("4sue_2",1.05,-19.5,[]),("5ads_2",1.14,-19.5,[]),("6bro_2",1.08,-21.5,[("wait",.26)]),("7hue_2",1.06,-20,[]),("8send_6",1.08,-20.5,[("sometimes",.4),("send",.3)])]
c=lambda w:re.sub('[^a-z]','',w.word.lower());seg={}
for n,k,l,ps in S:
    y,_=librosa.load(f'e/B_{n}.wav',sr=R);y=librosa.effects.trim(y,top_db=38)[0]
    W=[w for s in M.transcribe(librosa.resample(y,orig_sr=R,target_sr=16000),word_timestamps=True)[0] for w in s.words]
    keep=[(next(w.start for w in W if c(w)==p)-.08,d*k) for p,d in ps];seg[n[0]]=lev(tempo(tidy(y,keep=keep),k),l);print(n,round(len(seg[n[0]])/R,1))
b=[tidy(librosa.effects.trim(librosa.load(f's/bro{j}_1.wav',sr=R)[0],top_db=32)[0]) for j in range(3)];b=[lev(q,-18.5) for q in b]
sc=lev(librosa.load('/home/user/Hue-Hem/pipelines/hemhouse/case04_madras/audio/sounds/scream.wav',sr=R)[0],-16);z=lambda s:np.zeros(int(s*R))
seq=[("sil",.08),("open",seg['1']),("sil",.18),("pink",seg['2']),("sil",.14),("b_hour",b[0]),("sil",.02),("scream",sc[:int(1.45*R)]),("sil",.12),("ny",seg['3']),("sil",.1),("sue",seg['4']),("sil",.12),("ads",seg['5']),("sil",.25),("bro",seg['6']),("sil",.1),("b_job",b[1]),("sil",.12),("hue",seg['7']),("sil",.14),("send",seg['8']),("sil",.22),("b_next",b[2]),("sil",.35)]
o=[];t=0;T=[]
for n,v in seq:
    a=z(v) if n=="sil" else v
    if n!="sil":T.append(dict(id=n,start=round(t,3),end=round(t+len(a)/R,3)));sf.write(f'e/F_{n}.wav',a,R)
    o.append(a);t+=len(a)/R
sf.write('s/bella_v3.wav',np.clip(np.concatenate(o),-.97,.97),R);import json;json.dump(T,open('e/seq.json','w'));print(round(t,1),T)
