import glob,torch,torchaudio as ta,perth,librosa,numpy as np,soundfile as sf
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker=perth.DummyWatermarker
torch.set_num_threads(4)
from chatterbox.vc import ChatterboxVC
from chatterbox.models.voice_encoder import VoiceEncoder
from safetensors.torch import load_file
d=glob.glob('/root/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*')[0]
m=ChatterboxVC.from_local(d,'cpu');ve=VoiceEncoder();ve.load_state_dict(load_file(d+'/ve.safetensors'));ve.eval()
emb=lambda f:ve.embeds_from_wavs([librosa.load(f,sr=16000)[0]],sample_rate=16000).mean(0)
R=emb('s/t2_bella.wav');m.set_target_voice('s/t2_bella.wav');sim=lambda f:float(np.dot(emb(f),R)/np.linalg.norm(emb(f))/np.linalg.norm(R))
print('new voice A vs Bella',round(sim('s/t2_3.wav'),2),' old Bella film',round(sim('s/bella_ref.wav'),2))
for f in sorted(glob.glob('e/[1-8]*_[12].wav')):
    o=f.replace('e/','e/B_');ta.save(o,m.generate(f),m.sr);print(o,'bella-likeness',round(sim(f),2),'->',round(sim(o),2),flush=True)
