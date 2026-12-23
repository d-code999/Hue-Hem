import json,re,difflib,numpy as np,soundfile as sf,librosa,subprocess
from faster_whisper import WhisperModel
M=WhisperModel('small.en',compute_type='int8',cpu_threads=4);R=24000
X=dict(open="Okay, so you know what happened? My brother had this big interview, and he'd ironed his white shirt, like, twice. And I, being the helpful sister, washed it with my new red one.",
pink="So I open the machine, and everything is pink. My towel's pink, my socks are pink, and then I pull out his shirt, and, oh my god.",
b_hour="My interview's in an hour!",
ny="And the crazy thing is, this exact thing happened in New York, in 1958! There was this Indian cotton, Madras, and the seller literally warned them the colour runs, and the importer just forgot to tell the shop!",
fury="So now the customers are furious, their clothes are ruined, and the lawyers are threatening to sue the seller!",
turn="And anyone else would just say sorry, right? Nope! Hit follow, because this is genius. They take the one thing that's wrong with the shirt, and they put it in the ad.",
ad="Guaranteed to bleed! Like, yeah, it bleeds. That's what makes it special!",
want="And now people can't wait for theirs to bleed! The shop gets thousands of requests, in days! Same shirt. Same problem. It just became the reason to buy it.",
bro="So I look at my brother, sitting there, so sad, and I'm like, wait, put it on. And I swear, pink lit up his whole face!",
b_job="I got the job! I got the job!",
hue="And he found his colour by accident! You can just find yours, on Hue and Hem.",
send="And we all have that one friend who looks amazing... sometimes. Send this to them.",
b_next="Okay. Do these next.")
seq=json.load(open('g/seq.json'));n=lambda s:re.sub('[^a-z0-9]','',s.lower().replace('color','colour').replace('hugh','hue'));L=[]
y,_=librosa.load('s/bella_v4.wav',sr=R);nar=y.copy()
for q in seq:
    a,b=int(q['start']*R),int(q['end']*R)
    if q['id']=='scream': nar[a:b]=0;sc=q['start'];continue
    h=[w for s in M.transcribe(librosa.resample(np.pad(y[a:b],(0,R//2)),orig_sr=R,target_sr=16000),word_timestamps=True)[0] for w in s.words]
    W=X[q['id']].split();A=[n(w) for w in W];B=[n(w.word) for w in h];t=[None]*len(W)
    for m in difflib.SequenceMatcher(None,A,B,False).get_matching_blocks():
        for i in range(m.size):t[m.a+i]=(h[m.b+i].start,h[m.b+i].end)
    miss=[W[i] for i in range(len(W)) if t[i] is None];d=q['end']-q['start']
    i=0
    while i<len(W):
        if t[i] is None:
            j=i
            while j<len(W) and t[j] is None:j+=1
            p=t[i-1][1] if i else 0;z=t[j][0] if j<len(W) else d
            for k in range(i,j):t[k]=(p+(z-p)*(k-i)/(j-i),p+(z-p)*(k-i+1)/(j-i))
            i=j
        else:i+=1
    L.append(dict(id=q['id'],text=X[q['id']],start=q['start'],end=q['end'],words=[dict(w=w,start=round(q['start']+min(u,d),3),end=round(q['start']+min(v,d),3)) for w,(u,v) in zip(W,t)]));print(q['id'],'interpolated:',miss)
sf.write('f4/narration.wav',nar,R);dur=round(len(y)/R,3);json.dump(dict(duration=dur,scream=sc,lines=L),open('f4/raw.json','w'),indent=1);print(dur,sc)
for l in L:print(l['id'],' '.join(f"{w['w']}@{w['start']:.2f}" for w in l['words']))
open('f4/say.txt','w').write(' '.join(X.values()).replace('1958','nineteen fifty eight'))
