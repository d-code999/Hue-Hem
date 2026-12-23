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


import json
TX="Because the seller goes, every time you wash it, you get a new pattern! So everyone thinks you bought a new shirt!"
y,_=librosa.load('g/B_5new_2.wav',sr=R);y=lev(tempo(tidy(librosa.effects.trim(y,top_db=38)[0],cap=.15),1.07),-19.5)
W=[w for s in M.transcribe(librosa.resample(np.pad(y,(0,R//2)),orig_sr=R,target_sr=16000),word_timestamps=True)[0] for w in s.words];tw=TX.split();print([w.word for w in W]);assert len(W)==len(tw)
d=json.load(open('f4/raw.json'));L=d['lines'];k=[l['id'] for l in L].index('ad');cut=L[k]['end']+.05;g=.12
D=len(y)/R+g;st=cut+.05
ins=lambda f,o:sf.write(o,np.clip(np.concatenate([(a:=sf.read(f)[0])[:int(cut*R)],np.zeros(int(.05*R)),y,np.zeros(int(g*R)-int(.05*R)),a[int(cut*R):]]),-.97,.97),R)
ins('s/bella_v4.wav','s/bella_v5.wav');ins('f4/narration.wav','f5/narration.wav')
for l in L[k+1:]:
    l['start']=round(l['start']+D,3);l['end']=round(l['end']+D,3)
    for w in l['words']:w['start']=round(w['start']+D,3);w['end']=round(w['end']+D,3)
e=len(y)/R;L.insert(k+1,dict(id='why',text=TX,start=round(st,3),end=round(st+e,3),words=[dict(w=a,start=round(st+min(b.start,e),3),end=round(st+min(b.end,e),3)) for a,b in zip(tw,W)]))
d['duration']=round(d['duration']+D,3);job=dict(open='setup',pink='turn',b_hour='turn',ny='build',fury='build',turn='turn',ad='reveal',why='build',want='land',bro='turn',b_job='turn',hue='land',send='build',b_next='land')
for i,l in enumerate(L):l.update(job=job[l['id']],pause_after=round((L[i+1]['start'] if i+1<len(L) else d['duration'])-l['end'],3),match=1.0,heard=l['text'])
d.update(format='short',lang='en-us',target_seconds=None,aligned=True);json.dump(d,open('f5/timing.json','w'),indent=1)
open('f5/say.txt','w').write(' '.join(l['text'] for l in L).replace('1958','nineteen fifty eight'))
print(d['duration'],[(w['w'],w['start']) for w in L[k+1]['words']],L[k+2]['start'])
