import sys,os,json,time,base64,urllib.request,ssl,subprocess,re,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from script import S,V
import soundfile as sf, numpy as np
from faster_whisper import WhisperModel
KEY=open('/tmp/claude-0/s/150566073075/scratchpad/.gk').read().strip()
ctx=ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
wm=WhisperModel('small',compute_type='int8')
MODEL='gemini-3.8-flash-tts'
def _x(): pass
def tts(voice,prompt):
    body={"contents":[{"parts":[{"text":prompt}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
    req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":KEY})
    r=json.load(urllib.request.urlopen(req,context=ctx,timeout=180))
    raw=base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    if raw[:4]==b"RIFF": open('tmp.wav','wb').write(raw)
    else:
        open('tmp.pcm','wb').write(raw); subprocess.run("ffmpeg -loglevel error -y -f s16le -ar 24000 -ac 1 -i tmp.pcm tmp.wav",shell=True,check=True)
def norm(s): return re.sub(r'[^ऀ-ॿ]','',s).replace('़','')
def check(text):
    subprocess.run("ffmpeg -loglevel error -y -i tmp.wav -ar 16000 -ac 1 tmp16.wav",shell=True,check=True)
    a,_=sf.read('tmp16.wav',dtype='float32'); dur=len(a)/16000
    tr=' '.join(s.text for s in wm.transcribe(a,language='hi')[0])
    latin=len(re.findall(r'[A-Za-z]',tr)); r=difflib.SequenceMatcher(None,norm(tr),norm(text)).ratio()
    exp=len(norm(text))*.075+.8
    ok= latin<4 and dur<exp*2.2+1.5 and (r>.45 or len(norm(text))<8)
    return ok,tr,round(r,2),round(dur,1)
os.makedirs('lines',exist_ok=True); n429=0
for id_,sc,sp,d,txt,p in S:
    out=f'lines/{id_}.wav'
    if os.path.exists(out): continue
    voice=V[sp][0]; best=None
    for att in range(4):
        prompt=f"[{d}] {txt}"
        try: tts(voice,prompt)
        except urllib.error.HTTPError as e:
            msg=e.read().decode()
            if e.code==429:
                n429+=1
                if n429>8: print('QUOTA EXHAUSTED at',id_,msg[:600],flush=True); sys.exit(2)
                print('rate limited, waiting',flush=True); time.sleep(70); continue
            print('err',e.code,msg[:200],flush=True); time.sleep(20); continue
        n429=0; ok,tr,r,dur=check(txt); print(id_,att,ok,r,dur,tr,flush=True)
        if ok: os.rename('tmp.wav',out); break
        time.sleep(7)
    else: print('FAILED',id_,flush=True)
    time.sleep(7)
print('ALL DONE',flush=True)
