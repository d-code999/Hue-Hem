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
S=[("g/B_1fury_2",1.04,-19.5,[]),("g/B_2turn_2",1.03,-20.5,[("nope",.28),("they",.2)]),("g/B_3ad_1",1.08,-19,[("like",.22)]),("g/B_4want_1",1.1,-20,[("same",.2),("it",.3)])]
c=lambda w:re.sub('[^a-z]','',w.word.lower());seg={}
for n,k,l,ps in S:
    y,_=librosa.load(f'{n}.wav',sr=R);y=librosa.effects.trim(y,top_db=38)[0]
    W=[w for s in M.transcribe(librosa.resample(y,orig_sr=R,target_sr=16000),word_timestamps=True)[0] for w in s.words]
    keep=[(next(w.start for w in W if c(w)==p)-.08,d*k) for p,d in ps];seg[n[4]]=lev(tempo(tidy(y,keep=keep),k),l);print(n,round(len(seg[n[4]])/R,1))
F=lambda n:sf.read(f'e/F_{n}.wav')[0];z=lambda s:np.zeros(int(s*R))
seq=[("sil",.08),("open",0),("sil",.18),("pink",0),("sil",.14),("b_hour",0),("sil",.02),("scream",0),("sil",.12),("ny",0),("sil",.08),("fury",seg['1']),("sil",.16),("turn",seg['2']),("sil",.22),("ad",seg['3']),("sil",.1),("want",seg['4']),("sil",.25),("bro",0),("sil",.1),("b_job",0),("sil",.12),("hue",0),("sil",.14),("send",0),("sil",.22),("b_next",0),("sil",.35)]
o=[];t=0;T=[]
for n,v in seq:
    a=z(v) if n=="sil" else (F(n) if isinstance(v,int) else v)
    if n!="sil":T.append(dict(id=n,start=round(t,3),end=round(t+len(a)/R,3)))
    o.append(a);t+=len(a)/R
sf.write('s/bella_v4.wav',np.clip(np.concatenate(o),-.97,.97),R);import json;json.dump(T,open('g/seq.json','w'));print(round(t,1),[(q['id'],q['start']) for q in T])
