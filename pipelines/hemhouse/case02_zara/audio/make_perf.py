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
("visits","reveal","One report counted. Seventeen visits a year.",None,1.0,0,.22,["Seventeen"],"can't believe it"),
("avg","build","The average shop got three or four.",None,1.0,0,.34,["average"],"flat comparison"),
("look","setup","I was just looking.",None,1.08,.6,.62,[],"too quick, fake innocent"),
("seventeen","land","Seventeen times.",None,.88,-.6,.50,[],"deadpan, caught"),
("ask","turn","So before you pay, ask.",None,.96,0,.62,["ask"],"warm, direct"),
("card","reveal","Do I love it? Or do I just feel behind?",None,.90,-.3,.55,["love"],"asking herself, really"),
("send","build","I'm sending that to my sister. She's just looking right now.",None,1.08,.3,.32,["sister"],"mock worry"),
("hardly","setup","Zara hardly shows you ads.",None,1.0,0,.28,["hardly"],"to camera, quiet"),
("walk","land","You walk into one.",None,.88,-.4,.10,["into"],"dry, settles"),]
o=[]
for i,j,t,s,sp,pi,pa,em,d in L:
    K=dict(hook=.90,door=.90,bill=.90,card=.88,walk=.90,ask=.92,gone=.90,avg=.92,look=.95,send=.97)
    x=dict(id=i,job=j,text=t,speed=round(sp*K.get(i,.95),3),pitch=pi,pause=pa,emphasis=em,direction=d)
    if s:x["spoken"]=s
    if i=="seventeen":x["gain"]=-.8
    o.append(x)
json.dump(dict(lang="en-us",engine="kokoro",voice="af_bella",speed=1.0,format="short",lead=.1,tail=.25,lines=o),open("audio/performance.json","w"),indent=1)
