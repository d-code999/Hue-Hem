import json,sys,numpy as np,soundfile as sf,subprocess,os
from kokoro_onnx import Kokoro
from script import S
LANG=sys.argv[1];K='/tmp/claude-0/s/150566073075/scratchpad/kokoro/'
k=Kokoro(K+'kokoro-v1.0.onnx',K+'voices-v1.0.bin');SR=24000
SP={'hi':{'N':('hm_omega',.88,1.0,'hi'),'D':('hm_psi',.88,.88,'hi'),'K':('hm_psi',.98,1.24,'hi'),'R':('hf_alpha',1.0,1.22,'hi')},
    'en':{'N':('am_onyx',.92,1.0,'en-us'),'D':('am_michael',.9,.92,'en-us'),'K':('am_puck',1.0,1.22,'en-us'),'R':('af_bella',1.0,1.2,'en-us')}}[LANG]
os.makedirs('tmp',exist_ok=True);out=[np.zeros(int(.6*SR),np.float32)];t=.6;meta=[]
for id_,sc,sp,hi,en,p in S:
    txt=hi if LANG=='hi' else en;v,spd,pit,lg=SP[sp]
    a,_=k.create(txt,voice=v,speed=spd,lang=lg);a=np.asarray(a,np.float32)
    if pit!=1.0:
        sf.write('tmp/i.wav',a,SR);subprocess.run(['ffmpeg','-loglevel','error','-y','-i','tmp/i.wav','-af',f'rubberband=pitch={pit}','tmp/o.wav'],check=True);a,_=sf.read('tmp/o.wav',dtype='float32')
    nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-200):nz[-1]+500]
    meta.append(dict(id=id_,scene=sc,sp=sp,text=txt,start=round(t,3),end=round(t+len(a)/SR,3)))
    out+=[a,np.zeros(int(p*SR),np.float32)];t+=len(a)/SR+p
os.makedirs(LANG,exist_ok=True)
sf.write(f'{LANG}/vo_raw.wav',np.concatenate(out),SR);json.dump(meta,open(f'{LANG}/lines.json','w'),ensure_ascii=False,indent=1);print(LANG,round(t,2))
