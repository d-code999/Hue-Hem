import json
L=[
("hook","turn","You know that look you get in a fancy shop?",.97,.1,.30,["look"],"leaning in, a friend starting a story"),
("hi","setup","Hi!",1.0,.6,1.05,[],"bright, friendly, to the shop assistant"),
("scan","build","My hair. [0.12] My dress. [0.16] My shoes.",.86,-.2,1.55,["shoes"],"smaller each time, feeling the eyes move down; the eye roll sits in the pause after"),
("there","land","Like I'm not even there.",.90,-.4,.50,["even"],"quiet, hurt"),
("why","reveal","So why do I want that bag even more?",.90,-.1,.55,["more"],"annoyed with herself"),
("fine","setup","I'm fine. I'm totally fine.",1.0,.3,2.45,["totally"],"too bright, holding it in; the scream sits in the pause after"),
("sorry","land","Sorry.",.86,-.5,.55,[],"tiny, embarrassed, to passers-by"),
("leave","build","You should go home. But now you want to go back in. Just to show her.",.98,0,.50,["show"],"heat rising"),
("prof","setup","A professor got that look. Old jeans, buying Hermès cologne.",.98,.1,.40,["professor"],"gossip, leaning in"),
("bought","reveal","They looked down on him. So he bought it.",.93,-.2,.65,["bought"],"deadpan surprise"),
("tested","build","Then he studied it. Rude staff made people who dreamed of a luxury brand want it more.",.95,0,.45,["more"],"explaining, incredulous"),
("school","turn","It's the cool table at school. They ignore you, so you want a seat.",.93,-.2,.50,["ignore"],"the penny drops, a bit sad"),
("weeks","reveal","But two weeks later? The wanting faded.",.90,-.1,.55,["faded"],"intrigued, lighter"),
("bag","land","You never wanted the bag. You wanted her to be wrong.",.88,-.4,.70,["her"],"quiet truth"),
("wait","build","So wait two weeks. Still love it? Then buy it.",.96,.1,.40,["two"],"warm, practical"),
("send","build","I'm sending this to my cousin. She shops when she's angry.",.99,.2,.50,["angry"],"fond, wry"),
("let","turn","Next time they stare at your shoes, ask:",.95,0,.34,["shoes"],"chin up, leaning in with a plan"),
("try","land","Want to try them on?",.88,.35,.05,["try"],"sweet as a shop assistant, straight face; the laugh lands in the silence after")]
json.dump(dict(lang="en-us",engine="kokoro",voice="af_bella",speed=1.0,format="short",lead=.1,tail=1.0,lines=[dict(id=i,job=j,text=__import__('re').sub(r' ?\[[\d.]+\]','',t),spoken=t.replace('Hermès','air-mez'),speed=round(sp*.96,3),pitch=pi,pause=pa,emphasis=em,direction=d) for i,j,t,sp,pi,pa,em,d in L]),open("audio/performance.json","w"),indent=1)
