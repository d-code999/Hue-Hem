import json
L=[ # id job text spoken speed pitch pause emphasis direction
("hook","turn","Zara paid thirty crore rupees a year for this. It's not an ad.",None,1.12,0,.42,["thirty"],"fast and scandalised, she's just found the receipt"),
("orisit","reveal","Or is it?",None,.90,-.4,.38,[],"quiet, side-eye"),
("barely","build","Zara barely buys ads.",None,1.05,0,.16,["barely"],"matter of fact"),
("door","build","And it still got you through the door.",None,1.08,.3,.32,["you"],"teasing, pointing"),
("flag","setup","This was its Mumbai flagship.",None,1.06,0,.16,["Mumbai"],"showing a friend the place"),
("rent","build","Reported rent, about eight lakh rupees a day.",None,1.04,0,.38,["day"],"the gasp lands on day"),
("report","setup","Its owner's report calls stores the main drivers of the brand's image.",None,1.12,0,.60,["stores"],"reading it out, slowing to a thought"),
("bill","reveal","So I think the building is the billboard.",None,.95,-.5,.62,["billboard"],"slow realisation"),
("inside","turn","But the sneakier ad is inside.",None,1.0,0,.18,["inside"],"conspiratorial"),
("twice","build","New styles came in twice a week.",None,1.10,0,.16,["twice"],"quick"),
("gone","build","That top you liked might be gone by Friday.",None,1.14,.3,.36,["gone"],"mild panic"),
("visits","setup","Back in 2009, Zara shoppers visited seventeen times a year.","Back in two thousand nine, Zara shoppers visited seventeen times a year.",1.12,0,.16,["seventeen"],"impressed"),
("avg","build","The average shop got three or four.",None,1.10,0,.34,["average"],"flat comparison"),
("look","setup","I was just looking.",None,1.14,.6,.66,[],"too quick, fake innocent"),
("seventeen","land","Seventeen times.",None,.88,-.6,.55,[],"deadpan, caught"),
("fair","setup","To be fair, Zara does shoot campaigns.",None,1.14,0,.14,["does"],"straight"),
("closed","setup","And this store closed in 2025.","And this store closed in twenty twenty-five.",1.10,0,.42,["closed"],"straight, calm"),
("ask","turn","So before you pay, ask.",None,1.02,0,.40,["ask"],"warm, direct"),
("card","reveal","Would I still want this if it were here next month?",None,.96,-.3,.55,["want"],"asking herself, really"),
("send","build","I'm sending that to my sister. She's just looking right now.",None,1.14,.3,.34,["sister"],"mock worry"),
("hardly","setup","Zara hardly shows you ads.",None,1.02,0,.30,["hardly"],"to camera, quiet"),
("walk","land","You walk into one.",None,.90,-.4,.10,["into"],"dry, settles"),]
o=[]
for i,j,t,s,sp,pi,pa,em,d in L:
    K=dict(hook=.90,door=.90,bill=.90,card=.88,walk=.90,ask=.92,gone=.90,avg=.92,look=.95,send=.97)
    x=dict(id=i,job=j,text=t,speed=round(sp*K.get(i,.95),3),pitch=pi,pause=pa,emphasis=em,direction=d)
    if s:x["spoken"]=s
    if i=="seventeen":x["gain"]=-.8
    o.append(x)
json.dump(dict(lang="en-us",engine="kokoro",voice="af_bella",speed=1.0,format="short",lead=.1,tail=.25,lines=o),open("audio/performance.json","w"),indent=1)
