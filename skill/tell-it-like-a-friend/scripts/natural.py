"""Is it told or read? Pace, pauses and pitch movement of a voice file. Needs faster-whisper and librosa; use NUMBA_NUM_THREADS=1. Run: python natural.py a.wav b.wav"""
import sys,glob,numpy as np,soundfile as sf,librosa
from faster_whisper import WhisperModel
M=WhisperModel('small.en',compute_type='int8',cpu_threads=4)
for f in sys.argv[1:]:
    y,r=librosa.load(f,sr=16000);S=list(M.transcribe(y,word_timestamps=True)[0]);w=[x for s in S for x in s.words]
    e=librosa.feature.rms(y=y,frame_length=640,hop_length=160)[0];q=e<e.max()*.03;runs=[];n=0
    for v in q:
        if v:n+=1
        else:
            if n>=25:runs.append(n/100)
            n=0
    f0,_,_=librosa.pyin(y,fmin=90,fmax=600,sr=16000,frame_length=1024);s=12*np.log2(f0[~np.isnan(f0)]);d=w[-1].end-w[0].start
    print(f"{f:20s} {d:5.1f}s wpm {60*len(w)/d:4.0f} | pauses>.25s per 10s {10*len(runs)/d:3.1f} longest {max(runs or [0]):.2f} | pitch sd {s.std():.1f} st range {np.percentile(s,95)-np.percentile(s,5):.1f}\n   ",' '.join(x.word.strip() for x in w)[:420])
