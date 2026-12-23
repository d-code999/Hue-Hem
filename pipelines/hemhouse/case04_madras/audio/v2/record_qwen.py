import sys,time,torch,soundfile as sf
torch.set_num_threads(2)
from full import *
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.bfloat16)
TI="A lively American woman in her mid twenties with a warm, slightly husky, natural voice. She is telling her best friend a funny true story over coffee: fast, casual, breathless and gossipy, words running together, pitch jumping up and down, a smile and a near laugh in her voice. Not a narrator, not reading."
BI=["A young American man, 23, bright friendly tenor voice. He is panicking, voice cracking, shouting in disbelief at his sister.","A young American man, 23, bright friendly tenor voice. Bursting through the door, yelling with joy, out of breath, laughing.","A young American man, 23, bright friendly tenor voice. Smug, casual, teasing his sister, a grin in his voice."]
def go(n,t,i,s):
    torch.manual_seed(s);a=time.time();w,r=m.generate_voice_design(text=t,language='English',instruct=i,max_new_tokens=1500);sf.write(f's/{n}.wav',w[0],r);print(n,round(len(w[0])/r,1),round(time.time()-a),flush=True)
if sys.argv[1]=='tia': go('t2_%s'%sys.argv[2],' '.join([A,B,D]),TI,int(sys.argv[2]))
else:
    for k in range(3):
        for s in (1,2): go(f'bro{k}_{s}',BR[k],BI[k],s)
    go('tia_full_3',' '.join([A,B,D]),TI,3)
