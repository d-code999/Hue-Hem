import json, numpy as np, soundfile as sf, subprocess, os, torch
from chatterbox.tts import ChatterboxTTS
torch.manual_seed(11)
m = ChatterboxTTS.from_pretrained(device="cpu")
# id, voice, text, pause_after, card, emo
S=[
('hook','X',"A forty thousand rupee T-shirt... came twenty-eighth. Out of forty-seven.",0.5,'c_hook','shock'),
('myth','P',"Fashion's biggest myth? Pay more, and your clothes will last longer.",0.35,'c_myth','smug'),
('believe','E',"Two out of three people believe it. Scientists decided to check.",0.35,'c_67','serious'),
('q','P',"Their question was simple. If you pay more for a T-shirt... does it really last longer?",0.35,'c_q','curious'),
('buy','P',"So they bought forty-seven T-shirts. The cheapest cost four pounds, about four hundred rupees. The most expensive, three hundred and ninety-five pounds. About forty thousand rupees!",0.35,'c_buy','teach'),
('wash','P',"Then they washed and tumble dried every single one, fifty times. That's like a whole year of wearing it.",0.35,'p_wash','focus'),
('judge','P',"Then they checked. Which shirts still looked new? And which ones got fuzzy little balls, shrank, or lost their shape?",0.4,'c_judge','curious'),
('drum','E',"And the results... were shocking.",1.3,None,'serious'),
('r1','E',"Six of the top ten cost less than fifteen pounds.",0.6,'c_610','happy'),
('r2','E',"The most expensive one? Twenty-eighth.",0.9,'c_28','sad'),
('r3','X',"A four pound tee... beat it.",0.6,'c_4','shock'),
('ouch','R',"My wallet just fainted.",0.6,None,'sad'),
('lesson','E',"So, a high price does not mean high quality. The fabric decides. Not the price.",0.5,'c_lesson','serious'),
('what','P',"So what actually makes clothes last?",0.3,None,'curious'),
('t1','P',"Heavier fabric.",0.25,'c_t1','teach'),
('t2','P',"Cotton with a little polyester, or elastane.",0.25,'c_t2','teach'),
('t3','P',"And gentle care. Cooler washes, less tumble drying.",0.6,'c_t3','teach'),
('rule','E',"Price is not proof. Read the label. Feel the weight.",0.6,'c_rule','serious'),
('cta','P',"Or scan it with Hue and Hem before you buy. We check the fabric, the fit and the cost, before you pay.",0.35,None,'happy'),
('share','P',"Send this to the friend who says expensive means it lasts.",0.35,None,'smug'),
('follow','P',"Follow for more fashion myths, busted.",0.9,None,'happy')]
GEN={'P':(0.55,0.45),'E':(0.6,0.35),'X':(0.85,0.35),'R':(0.3,0.3)}
FX={'P':"anull",'E':"equalizer=f=200:t=q:w=1:g=2,volume=1.2",'X':"rubberband=pitch=1.03:formant=preserved,volume=1.1",
    'R':"rubberband=pitch=0.97:tempo=0.9:formant=preserved,volume=0.7"}
MIX={'P':'P','X':'P','R':'P','E':'E'}
os.makedirs('seg',exist_ok=True)
SR=48000;out=[np.zeros(int(.5*SR))];t=.5;meta=[]
for id_,v,txt,p,img,emo in S:
    ex,cfg=GEN[v]; w=m.generate(txt,exaggeration=ex,cfg_weight=cfg).squeeze(0).numpy()
    nz=np.where(np.abs(w)>.01)[0]; w=w[max(0,nz[0]-240):nz[-1]+600]
    sf.write(f'seg/{id_}_raw.wav',w,m.sr)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'seg/{id_}_raw.wav','-af',FX[v]+",aresample=48000",'-ac','1',f'seg/{id_}.wav'],check=True)
    b,_=sf.read(f'seg/{id_}.wav',dtype='float32')
    meta.append(dict(id=id_,mode=MIX[v],voice=v,emo=emo,text=txt,img=img,start=round(t,3),end=round(t+len(b)/SR,3)))
    out.append(b);t+=len(b)/SR;out.append(np.zeros(int(p*SR)));t+=p; print(id_, round(len(b)/SR,2), flush=True)
sf.write('vo_pre.wav',np.concatenate(out),SR)
json.dump(meta,open('lines.json','w'),indent=1);print('total',round(t,2))
