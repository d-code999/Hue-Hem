"""Writes performance.json. b = the brother (second voice)."""
import json,re
L=[
("hook","turn","This shirt ruined people's laundry. Then everyone wanted one.",1.03,.1,0.35,["ruined","everyone"],"leaning in, a friend starting a story"),
("new","setup","One new shirt. In with the whites.",1.0,.5,.85,["whites"],"cheerful, busy; the washer runs and dings in the pause"),
("pink","build","My towel. [0.16] My socks. [0.24] My brother's... interview shirt.",0.94,-.2,0.5,["interview"],"smaller each time; the dread grows"),
("iron","land","He ironed it last night. [0.18] Twice.",0.9,-.5,0.6,["Twice"],"barely a whisper, guilt"),
("b_hour","turn","My interview's in an hour!",1.08,.8,1.35,["hour"],"panic; the real scream fills the pause"),
("same","setup","Nineteen fifty-eight, New York. Same disaster.",1.0,.1,0.25,["Same"],"gossip"),
("warn","build","The Indian seller warned the importer. [0.10] Who forgot, to tell the shop!",0.99,.2,0.38,["forgot"],"outrage on forgot"),
("sue","build","They threatened to sue the seller.",0.97,-.2,0.32,["sue"],"tense"),
("follow","build","Hit follow while he fixes his tie.",1.0,.5,0.35,["follow"],"a wink, quick aside"),
("mir","build","He called it a miracle.",0.96,.2,0.28,["miracle"],"amused, impressed"),
("ads","reveal","The ads said: [0.18] guaranteed, to bleed.",0.92,-.4,0.6,["guaranteed"],"slow, delicious; then silence"),
("all","land","Everybody wanted one.",0.99,.3,0.45,["Everybody"],"can you believe it"),
("saw","turn","They changed how people saw the shirt. [0.25] So I looked at my brother again.",0.94,-.4,0.5,["saw","again"],"quiet, tender, an idea arriving"),
("lit","reveal","And pink... [0.35] lit up his whole face.",0.88,-.3,.62,["pink","face"],"wonder, soft smile"),
("b_job","turn","I got the job!",1.0,.8,.62,["job"],"bursting, joyful"),
("acc","land","He found his colour by accident. [0.15] Find yours, on Hue and Hem.",0.97,0,0.40,["accident","yours"],"warm, to the viewer"),
("send","build","We all have a friend who looks amazing. [0.42] Sometimes.",0.98,.2,0.45,["amazing","Sometimes"],"fond, then deadpan"),
("make","land","Send this. Make it always.",0.96,.1,0.45,["always"],"kind"),
("b_next","land","Do these next.",0.94,.3,0.05,["these"],"proud, casual")]
def ln(i,j,t,sp,pi,pa,em,d):
    b=i.startswith('b_');o=dict(id=i,job=j,text=re.sub(r' ?\[[\d.]+\]','',t).replace('Nineteen fifty-eight','1958').replace('forgot, to','forgot to').replace('guaranteed, to','guaranteed to').replace('yours, on','yours on'),spoken=t,speed=round(sp*.96,3),pitch=pi,pause=pa,emphasis=em,direction=d)
    if b:o['voice']='am_puck'
    return o
json.dump(dict(lang="en-us",engine="kokoro",voice="af_bella",speed=1.0,format="short",lead=.1,tail=.5,lines=[ln(*q) for q in L]),open("audio/performance.json","w"),indent=1)
