import sys,glob,torch,torchaudio as ta,perth,librosa,numpy as np,soundfile as sf
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker=perth.DummyWatermarker
torch.set_num_threads(4)
from chatterbox.vc import ChatterboxVC
from chatterbox.models.voice_encoder import VoiceEncoder
from safetensors.torch import load_file
d=glob.glob('/root/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*')[0]
m=ChatterboxVC.from_local(d,'cpu');ve=VoiceEncoder();ve.load_state_dict(load_file(d+'/ve.safetensors'));ve.eval()
emb=lambda f:ve.embeds_from_wavs([librosa.load(f,sr=16000)[0]],sample_rate=16000).mean(0)
R=emb('s/t2_bella.wav');m.set_target_voice('s/t2_bella.wav');sim=lambda f:float(np.dot(emb(f),R)/np.linalg.norm(emb(f))/np.linalg.norm(R))
for n in sys.argv[1].split(','): o=f'k/B_{n}_2.wav';ta.save(o,m.generate(f'k/new_{n}_1.wav'),m.sr);print(o,round(sim(o),2),flush=True)
