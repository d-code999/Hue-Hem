import json
L=[ # id job text spoken speed pitch pause emphasis direction
("hook","turn","Zara paid thirty crore rupees a year for this. It's not an ad.",None,1.12,0,.42,["thirty"],"fast and scandalised, she's just found the receipt"),
("orisit","reveal","Or is it?",None,.90,-.4,.38,[],"quiet, side-eye"),
("barely","build","Zara barely buys ads.",None,1.03,0,.62,["barely"],"matter of fact"),
("trap","reveal","It built a trap. And you've walked right into it.",None,.92,-.5,.55,["trap"],"low, close, a warning between friends"),
("pass","setup","You know the feeling. You're just walking past.",None,.98,.2,.22,["feeling"],"light, easy, off guard"),
("window","build","And everything in the window is new. Again.",None,1.02,.3,.40,["new"],"sparkle, then a drop on Again"),
("old","turn","And suddenly, the top you're wearing feels old.",None,.90,-.4,.50,["old"],"small, deflated, looking down at herself"),
("month","land","You bought it last month.",None,.78,-.7,.70,["last"],"deadpan, a little hurt"),
("bait","reveal","The shop is the ad. The clothes are the bait.",None,.94,-.2,.45,["bait"],"it clicks; quiet anger"),
("twice","build","New styles came in twice a week.",None,.98,.1,.18,["twice"],"quicker, wound up"),
("behind","land","So you always feel one step behind.",None,.94,-.3,.40,["behind"],"tired, honest"),
("loop","build","You buy. It changes. You go back.",None,.96,0,.40,["back"],"three beats, like a wheel turning"),
("visits","reveal","One report found Zara shoppers walked in seventeen times a year.",None,.98,-.1,.45,["seventeen"],"reading it, slowing down, eyes widening on seventeen"),
("seventeen","reveal","Seventeen!",None,.86,.5,.55,[],"the gasp: oh my god"),
("avg","build","The average shop got three or four.",None,1.0,0,.38,["average"],"flat comparison"),
("nobody","reveal","That's every three weeks. Nobody runs out of clothes that fast.",None,.95,-.3,.50,["Nobody"],"doing the sum out loud, then the penny drops"),
("look","setup","And every time, I was just looking.",None,.98,.3,.62,["just"],"small guilty voice"),
("ask","turn","So before you pay, ask.",None,.96,0,.62,["ask"],"warm, direct"),
("card","reveal","Do I love it? Or do I just feel behind?",None,.90,-.3,.55,["love"],"asking herself, really"),
("send","build","I'm sending this to my sister. She's crazy about Zara.",None,1.04,.3,.36,["crazy"],"fond, worried"),
("hardly","setup","Zara hardly shows you ads.",None,1.0,0,.28,["hardly"],"to camera, quiet"),
("walk","land","You walk into one.",None,.88,-.4,.50,["into"],"dry, settles"),
("next","turn","Next time, don't let Zara outsmart you.",None,.98,0,.32,["outsmart"],"chin up, a dare"),
("follow","build","You don't follow the trend.",None,.88,.1,.28,["follow"],"steady, proud"),
("are","land","You are the trend.",None,.80,-.2,.10,["are"],"slow, certain, a smile"),]
o=[]
for i,j,t,s,sp,pi,pa,em,d in L:
    K=dict(hook=.90,door=.90,bill=.90,card=.88,walk=.90,ask=.92,gone=.90,avg=.92,look=.95,send=.97)
    x=dict(id=i,job=j,text=t,speed=round(sp*K.get(i,.95),3),pitch=pi,pause=pa,emphasis=em,direction=d)
    if s:x["spoken"]=s
    if i=="seventeen":x["gain"]=-.8
    o.append(x)
json.dump(dict(lang="en-us",engine="kokoro",voice="af_bella",speed=1.0,format="short",lead=.1,tail=.25,lines=o),open("audio/performance.json","w"),indent=1)
