import json,numpy as np,soundfile as sf
src=open('voice.py').read();S=eval(src[src.index('S=[')+2:src.index(']\nGEN')+1])
MIX={'P':'P','X':'P','R':'S','E':'E'};SR=48000;out=[np.zeros(int(.5*SR))];t=.5;L=[]
for id_,v,txt,p,img,emo in S:
    b,_=sf.read(f"seg/{id_}.wav",dtype='float32');md=MIX[v]
    if id_=='r2':md='S'
    if id_=='r1':md='P'
    L.append(dict(id=id_,mode=md,voice=v,emo=emo,text=txt,img=img,start=round(t,3),end=round(t+len(b)/SR,3)))
    out.append(b);t+=len(b)/SR;out.append(np.zeros(int(p*SR)));t+=p
sf.write('vo_pre.wav',np.concatenate(out),SR);json.dump(L,open('lines.json','w'),indent=1);print('total',round(t,2))
