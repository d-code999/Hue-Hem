import json,re,difflib,importlib
from faster_whisper import WhisperModel
from emoK import P,S
tx={a:b for a,b,c in P+S}
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4)
W=[(w.start,w.end,w.word.strip()) for s in m.transcribe(__import__('soundfile').read('k/v16.wav',dtype='float32')[0],word_timestamps=True)[0] for w in s.words]
json.dump(W,open('k/words.json','w'))
for n,a,b in json.load(open('k/plan.json')):
    if n in tx:
        h=' '.join(w for s,e,w in W if a-.15<=(s+e)/2<=b+.1);N=lambda x:re.findall(r"[a-z0-9']+",x.lower());r=difflib.SequenceMatcher(None,N(tx[n]),N(h)).ratio()
        print(n,a,round(b-a,1),'wpm',round(len(N(tx[n]))/(b-a)*60),round(r,2),h if r<.97 else '')
