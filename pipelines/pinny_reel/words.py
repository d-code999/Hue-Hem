import json, wave, numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
w0=wave.open('vo16.wav');a=np.frombuffer(w0.readframes(w0.getnframes()),np.int16).astype(np.float32)/32768
segs,_=m.transcribe(a,word_timestamps=True,language='en')
W=[]
for s in segs:
    for w in s.words: W.append(dict(w=w.word.strip(),s=round(w.start,2),e=round(w.end,2)))
json.dump(W,open('words.json','w'));print(' '.join(x['w'] for x in W))
