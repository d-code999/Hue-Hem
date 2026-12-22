import sys; sys.path.insert(0,'/home/user/parenting/puppet')
from puppet import Puppet
from PIL import Image
bg=Image.open('bgs/living.jpg').convert('RGBA').resize((1920,1080))
cs=['ARAV','MEERA','DAD','MOM','BUA','LARAV','PIHU']
for mode in ('rest','talk'):
    fr=bg.copy()
    for i,c in enumerate(cs):
        p=Puppet(f'parts/{c}',f'rig_{c}.json')
        P=dict(mouth=.8 if mode=='talk' else 0, round=.2, blink=(mode=='talk' and i%2==0), armF=-25 if mode=='talk' else 0)
        lay=Image.new('RGBA',(1920,1080)); p.draw(lay,960,700 if c in('LARAV','PIHU') else 620,P)
        bb=lay.getbbox(); feet=bb[3]
        fr.alpha_composite(lay,(int(140+i*270-960),int(1000-feet)))
    fr.convert('RGB').save(f'/tmp/claude-0/s/150566073075/scratchpad/lineup_{mode}.jpg')
