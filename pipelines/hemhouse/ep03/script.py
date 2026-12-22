# The Hem House Ep 3 "Midnight Visitor": Mr. Markdown's episode. Night, Tia's bedroom, full-length characters.
# He tiptoes in, freezes when she mumbles, takes her phone, sends "deals", then whispers 7 real fashion-industry secrets.
# Sources (brand/episodes/ep03_midnight_visitor.md):
#  1 Burberry destroyed £28.6m of unsold goods in one year (annual report, July 2018); it pledged to stop in Sept 2018.
#  2 Ellen MacArthur Foundation, A New Textiles Economy (2017): one garbage truck of textiles landfilled or burned every second.
#  3 Same report: less than 1% of material used for clothing is recycled into new clothing.
#  4 Consumers' Checkbook (US): half of 40 outlet brands sold made-for-outlet goods, often with cheaper materials.
#  5 Textile Exchange, Materials Market Report 2025: polyester = 59% of global fibre production in 2024.
#  6 IUCN, Primary Microplastics in the Oceans (2017): ~35% of primary microplastics released to oceans come from washing synthetic textiles.
#  7 ASCI influencer guidelines (2021): promotional posts must carry a label such as #ad.
REF = {'HEM': ('en-GB-SoniaNeural', '-4%', '-6Hz', ''), 'TIA': ('en-US-AvaMultilingualNeural', '+8%', '+6Hz', ''), 'MM': ('en-GB-RyanNeural', '-8%', '-6Hz', '')}
BOOT = {'HEM': '', 'TIA': '', 'MM': ''}
POST = {'NAR': (1.0, 1.0, 'equalizer=f=200:t=q:w=1:g=2'), 'PIN': (1.03, 1.0, ''), 'HEM': (1.0, 1.0, ''), 'TIA': (1.0, 1.04, ''), 'MM': (0.96, 1.0, '')}
L = [
 ('n1','NAR',"Psst. It's midnight. Tia is fast asleep. Shh... don't wake her up. Because tonight... someone else is awake.",.75,.35,0),
 ('t1','TIA',"Mmm... seventy percent off...",.4,.3,0.8),
 ('m1','MM',"Shh. She's dreaming of me. How sweet.",.75,.35,5.0),
 ('m2','MM',"Now... let's send her a few little reminders.",.8,.35,0.9),
 ('m3','MM',"She can't hear me. But you can. So let me tell you seven secrets fashion brands never say out loud.",.8,.35,3.3),
 ('m4','MM',"Secret one. When clothes don't sell, some brands destroy them. Burberry destroyed twenty-eight million pounds of its own stock in one year. To protect the brand.",.8,.35,0.6),
 ('m4b','MM',"They stopped after the outrage. Spoilsport.",.85,.35,0.2),
 ('m5','MM',"Secret two. Every single second, a whole garbage truck of clothes is burned, or buried in a landfill.",.8,.35,0.6),
 ('m6','MM',"Secret three. Less than one percent of old clothes get recycled into new clothes. Less than one!",.85,.35,0.6),
 ('m7','MM',"Secret four. That outlet store bargain? A US study found half the outlet brands it checked sold clothes made just for the outlet. Often with cheaper fabric.",.8,.35,0.6),
 ('m8','MM',"Secret five. Almost six out of every ten fibres made in the world is polyester. That's plastic, sweetie.",.8,.35,0.6),
 ('m9','MM',"Secret six. Every wash sheds tiny bits of plastic. About a third of the microplastics that go straight into the ocean come from washing synthetic clothes.",.8,.35,0.6),
 ('m10','MM',"And secret seven. When an influencer just loves a dress... in India, if it's paid, the rules say it must be labelled. Hashtag ad. But who reads hashtags?",.85,.35,0.6),
 ('t2','TIA',"Mmm... who's there?",.5,.3,0.9),
 ('m11','MM',"Nobody, sweetie. Just a sale. Sleep tight.",.8,.35,1.0),
 ('n2','NAR',"Save this, and send it to the friend who trusts every sale. Next time on The Hem House... Ms. Hem finds out.",.75,.35,3.0),
]
