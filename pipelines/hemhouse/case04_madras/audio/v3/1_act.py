import sys,torch,soundfile as sf
torch.set_num_threads(2)
from emo import *
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.bfloat16)
for s in map(int,sys.argv[1:]):
    for n,t,i in P:
        torch.manual_seed(s);w,r=m.generate_voice_design(text=t,language='English',instruct=V+i,max_new_tokens=400);sf.write(f'e/{n}_{s}.wav',w[0],r);print('ok',n,s,round(len(w[0])/r,1),flush=True)
