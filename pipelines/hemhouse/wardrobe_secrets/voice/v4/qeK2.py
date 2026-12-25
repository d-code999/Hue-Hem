import sys,torch,soundfile as sf
torch.set_num_threads(4)
from emoK import *
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.float32)
s=int(sys.argv[1])
for n,t,i in [(a,b,V+'Speaking slowly, every word clear, taking her time. '+c) for a,b,c in P if a in sys.argv[2].split(',')]:
    torch.manual_seed(s);w,r=m.generate_voice_design(text=t,language='English',instruct=i,max_new_tokens=300);sf.write(f'k/new_{n}_1.wav',w[0],r);print('ok',n,s,round(len(w[0])/r,1),flush=True)
