"""Quicker telling, same performance. Shortens each pause by a share (long ones stay longest), then lifts tempo with pitch untouched.
tighten.py out.wav tempo keep in1.wav [in2.wav ...]   e.g. 1.06 0.55   (keep = share of each pause left, never under 0.15 s)"""
import sys,subprocess,numpy as np,soundfile as sf
out,tempo,keep,files=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4:]
parts=[];sr=None
for i,f in enumerate(files):
    y,sr=sf.read(f);y=y if y.ndim==1 else y.mean(1);parts+=[y]+([np.zeros(int(.45*sr))] if i<len(files)-1 else [])
y=np.concatenate(parts);h=int(.01*sr);n=len(y)//h;r=20*np.log10(np.sqrt((y[:n*h].reshape(n,h)**2).mean(1))+1e-9);q=r<-42
segs=[];i=0
while i<n:
    j=i
    while j<n and q[j]==q[i]:j+=1
    segs.append((bool(q[i]),i*h,j*h));i=j
o=[];fade=int(.012*sr);rep=[]
for k,(s,a,b) in enumerate(segs):
    d=(b-a)/sr
    if s and d>.17 and 0<k<len(segs)-1:
        t=max(.15,d*keep);rep.append((round(d,2),round(t/tempo,2)));g=min(int(.10*sr),int(t*sr*.66));m=int(t*sr)-g;L,R=y[a:a+m].copy(),y[b-g:b].copy()   # room before the next word: its b, p, t and k start very quietly
        f=min(fade,m);L[-f:]*=np.linspace(1,0,f);R[:f]*=np.linspace(0,1,f);o+=[L,R]
    elif s and k in(0,len(segs)-1):o.append(y[a:b][:int(.12*sr)] if k else y[a:b][-int(.05*sr):])
    else:o.append(y[a:b])
sf.write(out+'.tmp.wav',np.concatenate(o),sr)
subprocess.run(['ffmpeg','-v','error','-y','-i',out+'.tmp.wav','-af',f'rubberband=tempo={tempo}:formant=preserved:pitchq=quality,loudnorm=I=-16:TP=-1.5','-ar','44100',out],check=True)
subprocess.run(['rm',out+'.tmp.wav']);print(out,'pauses before/after:',rep)
