import subprocess, json
segs=[('S02','a_1.wav',3.9,'बस दस मिनट... प्लीज़?\\Nएक गाना। बस एक।'),
      ('S05','a_2.wav',3.4,'नहीं, आरव।\\N{\\1c&H3C3CFF&}ना।'),
      ('S06','a_3.wav',7.9,'अगले 5 सेकंड में आरव जो करेगा...\\Nवो दोनों की ज़िंदगी तय करेगा।'),
      ('S11','a_4.wav',5.05,'भैया, बस!\\Nमुझे नहीं खेलना!'),
      ('S15','a_5.wav',2.5,'आरव। रुको।')]
END=8.0
def ts(t): return f"0:{int(t//60):02d}:{t%60:05.2f}"
ass=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
"Style: Cap,Mukta ExtraBold,100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,6,3,2,60,60,430,1",
"Style: Big,Mukta ExtraBold,150,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,7,3,5,60,60,0,1",
"Style: Small,Mukta Bold,70,&H004DD3FF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,4,2,5,60,60,0,1",
"Style: Btn,Mukta ExtraBold,72,&H00FFFFFF,&H00FFFFFF,&H002020D0,&H002020D0,0,0,0,0,100,100,0,0,3,18,0,5,0,0,0,1",
"","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
t=0; parts=[]
for i,(k,a,d,cap) in enumerate(segs):
    ass.append(f"Dialogue: 1,{ts(t+.1)},{ts(t+d-.05)},Cap,,0,0,0,,{{\\fad(120,100)}}{cap}")
    parts.append((k,a,d)); t+=d
ass.append(f"Dialogue: 1,{ts(t+.2)},{ts(t+END)},Big,,0,0,0,,{{\\fad(300,0)\\pos(540,760)}}आगे क्या हुआ?")
ass.append(f"Dialogue: 1,{ts(t+1.2)},{ts(t+END)},Small,,0,0,0,,{{\\fad(300,0)\\pos(540,930)}}ये फ़ैसला 16 साल पहले हो चुका था...")
ass.append(f"Dialogue: 1,{ts(t+3.0)},{ts(t+END)},Big,,0,0,0,,{{\\fad(300,0)\\pos(540,1180)\\fs100}}पूरी फ़िल्म चैनल पर")
ass.append(f"Dialogue: 1,{ts(t+3.6)},{ts(t+END)},Btn,,0,0,0,,{{\\fad(200,0)\\pos(540,1400)}}बेटे की परवरिश  ▶")
open('teaser.ass','w').write("\n".join(ass)+"\n")
# video parts: each clip stretched to its segment length, scaled to 1080x1920
v=[]
for i,(k,a,d) in enumerate(parts):
    import os
    if os.path.exists(f'clips/{k}.mp4'):
        dur=float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 clips/{k}.mp4",shell=True))
        f=d/dur
        subprocess.run(f'ffmpeg -loglevel error -y -i clips/{k}.mp4 -an -vf "setpts={f}*PTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,eq=saturation=1.08" -t {d} -c:v libx264 -crf 16 -preset veryfast v{i}.mp4',shell=True,check=True)
    else:
        N=int(d*30)+2; z0,z1=(1.0,1.12) if i%2==0 else (1.12,1.0)
        subprocess.run(f'ffmpeg -loglevel error -y -loop 1 -i {k}_916.jpg -vf "scale=2160:3840,zoompan=z=\'{z0}+({z1}-{z0})*on/{N}\':x=\'iw/2-iw/zoom/2\':y=\'ih*0.42-ih/zoom*0.42\':d=1:s=1080x1920:fps=30,eq=saturation=1.08,noise=alls=4:allf=t" -frames:v {N} -t {d} -c:v libx264 -crf 16 -preset veryfast v{i}.mp4',shell=True,check=True)
    v.append(f'v{i}.mp4')
# end card: last frame of S06 clip, dark + blur
subprocess.run(f'ffmpeg -loglevel error -y -i S06_916.jpg -frames:v 1 last.png',shell=True,check=True)
subprocess.run(f'ffmpeg -loglevel error -y -loop 1 -i last.png -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=18,eq=brightness=-0.28,fps=30" -t {END} -c:v libx264 -crf 16 -preset veryfast v{len(v)}.mp4',shell=True,check=True)
v.append(f'v{len(v)}.mp4')
open('vlist.txt','w').write("".join(f"file '{x}'\n" for x in v))
subprocess.run('ffmpeg -loglevel error -y -f concat -safe 0 -i vlist.txt -c copy vcat.mp4',shell=True,check=True)
ins=' '.join(f'-i {a}' for _,a,_ in parts)+' -i a_6.wav'
n=len(parts)+1
pads=''.join(f'[{i}]apad=whole_dur={d}[p{i}];' for i,(_,_,d) in enumerate(parts))+f'[{n-1}]apad=whole_dur={END}[p{n-1}];'
subprocess.run(f'ffmpeg -loglevel error -y {ins} -filter_complex "{pads}'+''.join(f'[p{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,loudnorm=I=-14:TP=-1.5[a]" -map "[a]" -ar 48000 acat.wav',shell=True,check=True)
subprocess.run('ffmpeg -loglevel error -y -i vcat.mp4 -i acat.wav -vf "ass=teaser.ass:fontsdir=/home/user/parenting/v3/fonts,format=yuv420p" -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 192k -shortest -movflags +faststart /home/user/parenting/Bete_Ki_Parvarish_Ep01_Shorts_Teaser.mp4',shell=True,check=True)
print('teaser ok', t+END)
