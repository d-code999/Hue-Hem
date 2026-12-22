import json,sys
v,sp,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]
L=[dict(id="hook",job="turn",text="Zara paid thirty crore rupees a year for this. It's not an ad.",speed=1.10*sp,emphasis=["thirty"],pause=.5,direction="fast and scandalised, she's just found the receipt"),
dict(id="hook2",job="reveal",text="Or is it?",speed=.88*sp,pitch=-.4,pause=.55,direction="quiet, suspicious, side-eye"),
dict(id="stakes",job="build",text="Zara barely buys ads. And it still got you through the door.",speed=1.06*sp,emphasis=["you"],pause=.7,direction="teasing, pointing at the viewer"),
dict(id="look",job="setup",text="I was just looking.",speed=1.12*sp,pitch=.6,pause=.65,direction="too quick, fake innocent"),
dict(id="seventeen",job="land",text="Seventeen times.",speed=.86*sp,pitch=-.6,gain=-.8,pause=.2,direction="deadpan, caught")]
json.dump(dict(lang="en-us",engine="kokoro",voice=v,speed=1.0,format="short",lead=.1,tail=.3,lines=L),open(out,"w"),indent=1)
