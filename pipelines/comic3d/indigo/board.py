"""python board.py STILLS_DIR OUT.jpg : the new scenes on one sheet, with the line we hear"""
import sys; from PIL import Image,ImageDraw,ImageFont
L=[(108,'This blue... came from a plant'),(158,'And everybody wanted to wear it'),(283,'He grows rice, so his children can eat'),(376,'“I’ll lend you two coins”'),(486,'Now his children are hungry'),(592,'One coin. “I gave you two!”'),(692,'Till he owes a hundred and sixty-one'),(800,'He writes a play: a happy family'),(842,'And they lose everything'),(905,'The Indigo Mirror'),(1374,'He saw what blue did to families'),(1408,'His bosses were friends with them')]
w,h=540,960; P=26; T=74; F=ImageFont.truetype(__file__.replace('indigo/board.py','fonts/Jost-Bold.ttf') if '/' in __file__ else '../fonts/Jost-Bold.ttf',27)
C=Image.new('RGB',(4*(w+P)+P,3*(h+T+P)+P),'#fbf1dc'); d=ImageDraw.Draw(C)
for i,(n,s) in enumerate(L):
    x,y=P+i%4*(w+P),P+i//4*(h+T+P); C.paste(Image.open(f'{sys.argv[1]}/{n:04d}/frame.png').convert('RGB').resize((w,h),Image.LANCZOS),(x,y)); f=F
    while d.textlength(f'{i+1}. {s}',font=f)>w: f=f.font_variant(size=f.size-1)
    d.text((x,y+h+16),f'{i+1}. {s}',font=f,fill='#241a33')
C.save(sys.argv[2],quality=90)
