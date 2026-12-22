import soundfile as sf,numpy as np,json,glob,subprocess,os
from script import S
SR=48000
meta=json.load(open('spk/meta.json'))
FX={'N':"highpass=f=70,equalizer=f=180:t=q:w=1:g=2",'D':"highpass=f=60,equalizer=f=150:t=q:w=1:g=2",
'M':"highpass=f=90",'ME':"highpass=f=100",'AA':"highpass=f=80",'B':"highpass=f=90",'A':"highpass=f=120",'P':"highpass=f=130"}
cache={}
def conv(sp):
    if sp not in cache:
        f=f'spk/fixed_{sp}.wav' if os.path.exists(f'spk/fixed_{sp}.wav') else glob.glob(f'spk/out_{sp}/*.wav')[0]
        subprocess.run(f"ffmpeg -loglevel error -y -i {f} -ar {SR} -ac 1 spk/{sp}_48.wav",shell=True,check=True)
        cache[sp]=sf.read(f'spk/{sp}_48.wav',dtype='float32')[0]
    return cache[sp]
os.makedirs('tmp',exist_ok=True)
out=[np.zeros(int(.6*SR),np.float32)];t=.6;L=[]
for id_,sc,sp,d,txt,p in S:
    _,off,n=meta[id_];a=conv(sp)[off:off+n]
    sf.write('tmp/i.wav',a,SR)
    fx=FX[sp]+",afade=t=in:d=0.02"
    if id_=='e3': fx+=",lowpass=f=3200,aecho=0.8:0.6:120|240:0.35|0.2,apad=pad_dur=0.6"
    subprocess.run(f"ffmpeg -loglevel error -y -i tmp/i.wav -af \"{fx}\" tmp/o.wav",shell=True,check=True)
    a=sf.read('tmp/o.wav',dtype='float32')[0]
    nz=np.where(np.abs(a)>.008)[0];a=a[max(0,nz[0]-240):nz[-1]+1200]
    a=a*np.minimum(1,np.arange(len(a))[::-1]/(0.03*SR))
    L.append(dict(id=id_,scene=sc,sp=sp,text=txt,start=round(t,3),end=round(t+len(a)/SR,3)))
    out+=[a,np.zeros(int(p*SR),np.float32)];t+=len(a)/SR+p
sf.write('vo_raw.wav',np.concatenate(out),SR);json.dump(L,open('lines.json','w'),ensure_ascii=False,indent=1)
subprocess.run("ffmpeg -loglevel error -y -i vo_raw.wav -af \"acompressor=threshold=-20dB:ratio=3:attack=5:release=120,equalizer=f=3000:t=q:w=1:g=2,deesser,loudnorm=I=-16:TP=-1.5\" -ar 48000 -ac 1 vo.wav",shell=True,check=True)
print(round(t,2))
