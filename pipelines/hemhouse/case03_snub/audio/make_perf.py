import json
L=[
("hook","turn","She looked at my shoes. Then she looked away.",.98,.1,.45,["shoes"],"hurt, telling a friend, disbelief"),
("why","reveal","So why do I want that bag even more?",.90,-.1,.55,["more"],"annoyed with herself"),
("fine","setup","I'm fine. I'm totally fine.",1.0,.3,2.45,["totally"],"too bright, holding it in; the scream sits in the pause after"),
("sorry","land","Sorry.",.86,-.5,.55,[],"tiny, embarrassed, to passers-by"),
("know","turn","You know that look. Suddenly, you're wearing the wrong shoes.",.92,-.3,.55,["wrong"],"low and close, remembering"),
("leave","build","You should leave. But now you want to buy something. Just to show her.",.98,0,.55,["show"],"heat rising"),
("prof","setup","A professor got that look. Old jeans, buying Hermès cologne.",.98,.1,.40,["professor"],"gossip, leaning in"),
("bought","reveal","They looked down on him. So he bought it.",.93,-.2,.65,["bought"],"deadpan surprise"),
("tested","build","Then he studied it. Rude staff made people who dreamed of a luxury brand want it more.",.95,0,.45,["more"],"explaining, incredulous"),
("school","turn","It's the cool table at school. They ignore you, so you want a seat.",.93,-.2,.50,["ignore"],"the penny drops, a bit sad"),
("weeks","reveal","But two weeks later? The wanting faded.",.90,-.1,.55,["faded"],"intrigued, lighter"),
("bag","land","You never wanted the bag. You wanted her to be wrong.",.88,-.4,.70,["her"],"quiet truth"),
("wait","build","So wait two weeks. Still love it? Then buy it.",.96,.1,.40,["two"],"warm, practical"),
("send","build","I'm sending this to my cousin. She shops when she's angry.",.99,.2,.50,["angry"],"fond, wry"),
("let","turn","Next time they look at your shoes,",.93,0,.30,["shoes"],"chin up"),
("slow","land","walk slower.",.80,-.3,.10,["slower"],"a dare, a smile, all the time in the world")]
json.dump(dict(lang="en-us",engine="kokoro",voice="af_bella",speed=1.0,format="short",lead=.1,tail=.3,lines=[dict(id=i,job=j,text=t,spoken=t.replace('Hermès','air-mez'),speed=round(sp*.96,3),pitch=pi,pause=pa,emphasis=em,direction=d) for i,j,t,sp,pi,pa,em,d in L]),open("audio/performance.json","w"),indent=1)
