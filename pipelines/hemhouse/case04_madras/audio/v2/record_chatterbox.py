import torch,torchaudio as ta,perth,time
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker=perth.DummyWatermarker
torch.set_num_threads(2)
from full import *
from chatterbox.tts import ChatterboxTTS as C_
m=C_.from_pretrained('cpu');torch.manual_seed(5);t=time.time()
h=B.index('Hit follow');k=B.index('So I look')
P=[A,B[:h].strip(),B[h:k].strip(),B[k:],D]
ta.save('s/t2_bella.wav',torch.cat([m.generate(p,audio_prompt_path='s/bella_ref.wav',exaggeration=.75,cfg_weight=.35,temperature=.85) for p in P],1),m.sr);print('bella',round(time.time()-t))
