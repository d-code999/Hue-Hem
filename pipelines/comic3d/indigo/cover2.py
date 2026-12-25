"""cover from a finished drawing. python cover2.py frame.png OUT.jpg"""
import sys,os
from PIL import Image,ImageDraw,ImageFont
im=Image.open(sys.argv[1]).convert('RGB').resize((1080,1920),Image.LANCZOS); d=ImageDraw.Draw(im); FP=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../fonts/Jost-Bold.ttf')
for y,sz,line in ((1240,118,[('this ','#fff6e0'),('BLUE','#5fa8ff')]),(1400,150,[('put him in ','#ffb52e')]),(1590,230,[('JAIL','#ff6a3d')])):
    f=ImageFont.truetype(FP,sz); x=540-sum(f.getlength(t) for t,_ in line)/2
    for t,c in line: d.text((x,y),t,font=f,fill=c,anchor='ls',stroke_width=14,stroke_fill='#1c1230'); x+=f.getlength(t)
im.save(sys.argv[2],quality=92)
