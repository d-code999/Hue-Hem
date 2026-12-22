import asyncio, json, subprocess, os, numpy as np, soundfile as sf, edge_tts
from script import L, VOICES
import ssl, edge_tts.communicate as _c
_ca=os.environ.get("CA_BUNDLE")
if _c and _ca: _c.SSL_CTX=ssl.create_default_context(cafile=_ca)
SR=24000; os.makedirs('build/vo',exist_ok=True)
async def one(i,sp,txt):
    v,r,p=VOICES[sp]; mp=f'build/vo/{i}.mp3'
    if not os.path.exists(mp): await edge_tts.Communicate(txt,v,rate=r,pitch=p).save(mp)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',mp,'-ar',str(SR),'-ac','1',f'build/vo/{i}.wav'],check=True)
async def main():
    for i,sp,txt,_ in L: await one(i,sp,txt)
asyncio.run(main())
def squeeze(a,thr=.01,keep=.2):
    q=np.abs(a)>thr; win=int(.02*SR); env=np.convolve(q.astype(float),np.ones(win),'same')>0
    out=[];i=0;n=len(a)
    while i<n:
        j=i
        if not env[i]:
            while j<n and not env[j]: j+=1
            out.append(a[i:i+min(j-i,int(keep*SR))]); i=j
        else:
            while j<n and env[j]: j+=1
            out.append(a[i:j]); i=j
    return np.concatenate(out)
t=.35; out=[np.zeros(int(.35*SR),np.float32)]; meta=[]
for i,sp,txt,pa in L:
    a,_=sf.read(f'build/vo/{i}.wav',dtype='float32'); nz=np.where(np.abs(a)>.008)[0]; a=a[max(0,nz[0]-240):nz[-1]+600]; a=squeeze(a)
    meta.append(dict(id=i,sp=sp,text=txt,start=round(t,3),end=round(t+len(a)/SR,3)))
    pa=pa if pa>=.8 else pa*.7
    out+=[a,np.zeros(int(pa*SR),np.float32)]; t+=len(a)/SR+pa
sf.write('build/vo.wav',np.concatenate(out),SR); json.dump(meta,open('build/lines.json','w'),ensure_ascii=False,indent=1)
print('total',round(t,2))
