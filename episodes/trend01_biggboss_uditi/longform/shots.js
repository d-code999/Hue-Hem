CAST.didi={hair:'#1a0f0f',style:'bob',outfit:'#FF1E1E',ear:'#FFE600'};
const OFF=7.8, SH=[];
let TRC=0;const TRS=['diag','cut','whip','cut','zoom','cut','cut','diag','cut','whip'];
function A(t0,t1,o){o.t0=t0;o.t1=t1;if(!o.tr)o.tr=TRS[(TRC++)%TRS.length];SH.push(o);return o}
function V(t0,t1,o){return A(t0+OFF,t1+OFF,o)} // VO-time shot
// split a span into n shots cycling given builders
function SEQ(t0,t1,builders,caps){const n=builders.length,d=(t1-t0)/n;builders.forEach((b,i)=>{const o=b();if(caps&&caps[i])o.cap=caps[i];V(t0+i*d,t0+(i+1)*d,o)})}
const DIDI=(ex,cam,extra)=>Object.assign({set:'room',cam:cam||[[0,0,1,0],[0,-30,1.12,0]],cast:[{who:'didi',x:540,y:1050,s:2.3,ex:ex||'smile',talk:true}]},extra||{});
const DIDIc=(ex,r)=>DIDI(ex,[[0,-170,1.7,r||0],[0,-185,1.85,(r||0)*0.5]]);
const DIDIlow=(ex)=>DIDI(ex,[[60,-40,1.1,-6],[0,-60,1.2,-3]]);
const CARD=(lines,bg)=>({set:'card',lines,bg,cam:[[0,0,1,0],[0,0,1.06,0]]});
const BIG=(txt,col,bg)=>CARD([[txt,0,col||'#F4EFE6',150]],bg);
// ======== COLD OPEN (final time)
A(0,2.4,{tr:'cut',set:'bokeh',cam:[[0,0,1.05,-8],[0,0,1.2,-5]],cast:[{who:'uditi',x:540,y:1000,s:2.6,ex:'cry',talk:true}],cap:'She <b>admitted</b>. She said <b>sorry</b>.'});
A(2.4,4.6,{set:'living',cam:[[0,-200,1.25,0],[0,-260,1.35,4]],cast:[{who:'hm1',x:200,y:820,s:1,ex:'angry',sil:0},{who:'mahhi',x:420,y:780,s:1,ex:'flat'},{who:'qazi',x:660,y:790,s:1,ex:'angry'},{who:'arishfa',x:880,y:820,s:1,ex:'flat'},{who:'uditi',x:540,y:1350,s:1.2,ex:'cry'}],cap:'लेकिन फिर भी…'});
A(4.6,7.2,{set:'living',cctv:'CAM 03 · DAY 89',cam:[[0,-60,1.05,0],[0,-60,1.15,0]],cast:[{who:'uditi',x:200,y:1050,s:1,ex:'sad'},{who:'hm1',x:600,y:1050,s:1,ex:'angry'},{who:'qazi',x:760,y:1030,s:1,ex:'angry'},{who:'hm4',x:920,y:1060,s:1,ex:'angry'}],bubbles:[[700,700,'DRAMA!',0.3,'#FFE600'],[880,860,'FOOTAGE!',0.9,'#fff']],cap:'पूरा घर <b>उसके ख़िलाफ़</b>'});
A(7.2,OFF,{tr:'cut',set:'card',lines:[['CASE FILE #01',0,'#FF1E1E',150],['UDITI × QAZI',0.15,'#F4EFE6',90]],cam:[[0,0,1.2,-4],[0,0,1,-2]]});
// ======== INTRO
V(0,4.5,DIDI('smile',null,{cast:[{who:'didi',x:540,y:1050,s:2.3,ex:'smile',talk:true,arm:'r'}],cap:'Hi guys 👋'}));
V(4.5,9.5,{set:'board',cam:[[0,0,1,0],[0,-40,1.12,2]],items:[{who:'uditi',x:300,y:780,r:-5,label:'UDITI',ex:'smile',t0:.1},{who:'qazi',x:780,y:820,r:4,label:'QAZI',ex:'smile',t0:.4}],strings:[[[300,640],[780,680],.8]],tags:[[150,1180,'THE FIASCO',1.4]],cap:'Uditi × Qazi <b>fiasco</b>'});
V(9.5,15,{set:'exterior',cam:[[60,-80,1.15,-3],[-60,80,1.4,0]],fg:null,cap:'<b>BIGG BOSS 20</b>'});
V(15,20.3,DIDIlow('smile',{}));SH[SH.length-1].cap='चलो, शुरू करते हैं';
// ======== FAMILY WEEK (style-test beats)
V(20.3,21.45,{set:'card',lines:[['◀◀ REWIND',0,'#F4EFE6',120]],cap:'तो हुआ क्या था?'});
V(21.45,23.1,{set:'exterior',cam:[[60,-80,1.15,-3],[-60,80,1.4,0]],cap:'<b>BIGG BOSS 20</b> में'});
V(23.1,25.5,{set:'entrance',cam:[[0,-40,1.08,2],[0,20,1.2,2]],cap:'एक <b>FAMILY WEEK</b>'});
V(25.5,28.7,{set:'living',par:-40,cam:[[80,0,1.05,-4],[-80,0,1.2,2]],cast:[{who:'mom',x:450,y:1030,s:1.25,ex:'smile',tilt:8,hug:1},{who:'uditi',x:630,y:1030,s:1.25,ex:'smile',tilt:-8,hug:1,look:-1,bobAmp:6}],cap:'उदिती की <b>MOM</b> आई थी'});
V(28.7,30.3,{set:'living',cctv:'CAM 07 · DAY 88',cam:[[0,-60,1.02,0],[0,-60,1.14,0]],cast:[{who:'mom',x:430,y:1030,s:1.2,tilt:8},{who:'uditi',x:610,y:1030,s:1.2,tilt:-8},{who:'qazi',x:930,y:1080,s:1.1,look:-1},{who:'hm1',x:150,y:1100,s:1.05}],cap:'और जब mom आई थीं'});
V(30.3,34.0,{set:'bokeh',cam:[[0,0,1,-9],[0,0,1.22,-6]],cast:[{who:'qazi',x:540,y:1000,s:2.7,ex:'smile',talk:true,glintAt:1.6,look:.5}],cap:'उसी के आसपास <b>क़ाज़ी जी</b> ने'});
V(34.0,34.6,{set:'bokeh',cam:[[0,0,1,-12],[0,0,1.05,-12]],cast:[{who:'qazi',x:430,y:900,s:2.3,talk:true,look:1}],cap:'<b>×1</b>'});
V(34.6,35.2,{tr:'cut',set:'bokeh',pal:['#ff5fa2','#c77dff'],cam:[[0,0,1,10],[0,0,1.05,10]],cast:[{who:'qazi',x:650,y:900,s:2.9,talk:true,look:-1}],cap:'<b>×2</b>'});
V(35.2,35.8,{tr:'cut',set:'bokeh',pal:['#ffd27a'],cam:[[0,0,1,-5],[0,0,1.05,-5]],cast:[{who:'qazi',x:540,y:900,s:3.8,talk:true}],cap:'<b>×3</b> बहुत बार compliment'});
V(35.8,38.0,{set:'living',blurBg:20,cam:[[-0,-60,1.5,2],[-0,-80,1.7,0]],cast:[{who:'uditi',x:540,y:1060,s:2.6,ex:'soft'}],cap:'"आप बहुत <b>ख़ूबसूरत</b> लग रही हो"'});
// ======== CHAI
V(38.0,42.7,{set:'living',cam:[[-120,0,1.2,-5],[-60,0,1.3,-2]],cast:[{who:'qazi',x:380,y:1030,s:1.4,talk:true,look:1},{who:'hm2',x:760,y:1060,s:1.2,ex:'smile',look:-1},{who:'hm3',x:950,y:1080,s:1.1,ex:'smile',look:-1}],cap:'"very <b>beautiful</b>"'});
V(42.7,46.3,{set:'kitchen',cam:[[0,0,1.05,3],[40,0,1.18,0]],cast:[{who:'qazi',x:300,y:1080,s:1.5,talk:true,look:1},{who:'uditi',x:780,y:1080,s:1.5,ex:'smile',look:-1}],cap:'और एक बार बोले'});
V(46.3,49.8,{set:'kitchen',cam:[[-200,-260,2.1,-6],[-220,-300,2.4,-4]],cast:[{who:'uditi',x:780,y:1080,s:1.5,ex:'soft',look:-1}],fgCup:1,cap:'"अपने <b>ख़ूबसूरत हाथों</b> से चाय दो" ☕'});
V(49.8,55.2,{set:'living',cam:[[0,-20,1.02,0],[0,-40,1.12,3]],cast:[{who:'hm1',x:130,y:1060,s:1,look:1},{who:'mahhi',x:330,y:1050,s:1,look:1},{who:'qazi',x:560,y:1040,s:1.15,talk:true,look:1},{who:'uditi',x:800,y:1050,s:1.1,ex:'soft',look:-1},{who:'arishfa',x:990,y:1060,s:1,look:-1}],cap:'और ये <b>सबके सामने</b> बोला'});
V(55.2,56.6,{set:'living',cam:[[0,0,1.3,-6],[0,0,1.35,-6]],cast:[{who:'hm1',x:350,y:1040,s:1.6,ex:'laugh'},{who:'hm4',x:740,y:1040,s:1.6,ex:'laugh'}],cap:'सब <b>हँसने</b> लगे 😂'});
V(56.6,58.0,{tr:'cut',set:'living',cam:[[0,0,1.3,6],[0,0,1.35,6]],cast:[{who:'mahhi',x:380,y:1040,s:1.6,ex:'laugh'},{who:'arishfa',x:720,y:1040,s:1.6,ex:'laugh'}],cap:'😂😂'});
V(58.0,61.8,{set:'living',blurBg:20,cam:[[-0,-40,1.4,0],[-0,-80,1.75,0]],cast:[{who:'uditi',x:540,y:1060,s:2.6,ex:'worried'}],cap:'लेकिन उदिती को <b>discomfort</b> हुआ'});
// ======== TOLD MAHHI (garden)
SEQ(61.8,76.4,[
 ()=>({set:'garden',cam:[[0,0,1,0],[0,-40,1.1,0]],cast:[{who:'uditi',x:380,y:1080,s:1.3,ex:'worried',talk:true,look:1},{who:'mahhi',x:700,y:1080,s:1.3,ex:'flat',look:-1}]}),
 ()=>({set:'garden',cam:[[180,-120,1.9,-4],[180,-140,2.1,-2]],cast:[{who:'uditi',x:380,y:1080,s:1.3,ex:'worried',talk:true,look:1}]}),
 ()=>({set:'garden',cam:[[-180,-120,1.9,4],[-180,-140,2.05,3]],cast:[{who:'mahhi',x:700,y:1080,s:1.3,ex:'worried',look:-1}]}),
 ()=>({set:'garden',cam:[[0,-120,0.95,0],[0,-120,1.02,0]],cast:[{who:'uditi',x:380,y:1080,s:1.3,ex:'soft',talk:true,look:1},{who:'mahhi',x:700,y:1080,s:1.3,ex:'flat',look:-1}],bubbles:[[400,600,'psst…',0.2,'#fff']]}),
 ()=>({set:'bokeh',pal:['#6cf','#c77dff','#00897b'],cam:[[0,0,1.1,-6],[0,0,1.25,-3]],cast:[{who:'uditi',x:540,y:1000,s:2.6,ex:'worried',talk:true}]})],
 ['उसने <b>क़ाज़ी</b> को नहीं…','<b>माही जी</b> को बताया','"मुझे थोड़ा <b>weird</b> लगा"','"please इतना <b>beautiful</b> मत बोलो"','"मैं <b>uncomfortable</b> हूँ"']);
V(76.4,81.9,{set:'garden',cam:[[180,-140,2,3],[180,-170,2.3,0]],cast:[{who:'uditi',x:380,y:1080,s:1.3,ex:'sad',talk:true,look:1}],cap:'"मुझे <b>अच्छा नहीं</b> लगा"'});
// ======== QAZI ANGRY
V(81.9,85.0,{set:'living',cam:[[100,0,1.15,0],[-100,0,1.15,0]],cast:[{who:'mahhi',x:420,y:1050,s:1.3,talk:true,look:1},{who:'qazi',x:740,y:1040,s:1.35,ex:'flat',look:-1}],cap:'माही जी ने <b>क़ाज़ी</b> को बता दिया'});
V(85.0,89.1,{tr:'zoom',set:'bokeh',pal:['#ff1e1e','#b71c1c','#ff5f5f'],cam:[[0,0,1.1,-10],[0,0,1.35,-6]],cast:[{who:'qazi',x:540,y:1000,s:2.8,ex:'angry',talk:true}],cap:'क़ाज़ी <b>भड़क</b> गए 😡'});
V(89.1,93.5,{set:'bokeh',pal:['#ff1e1e','#ff8a3d'],cam:[[-0,-140,1.8,8],[-0,-160,2,6]],cast:[{who:'qazi',x:540,y:1000,s:2.8,ex:'angry',talk:true}],cap:'"मैं अपनी <b>wife</b> से प्यार करता हूँ"'});
V(93.5,96.5,{set:'living',cam:[[0,-40,1.05,-8],[0,-60,1.12,-4]],cast:[{who:'qazi',x:540,y:1040,s:1.6,ex:'angry',talk:true,arm:'r'}],cap:'"मुझे <b>bad light</b> में दिखा रही है"'});
V(96.5,99.9,{set:'living',cam:[[0,0,1.25,0],[0,-40,1.05,0]],cast:[{who:'hm1',x:200,y:1060,s:1.1,ex:'angry',enter:[-200,1060,.2]},{who:'qazi',x:540,y:1040,s:1.3,ex:'angry'},{who:'hm4',x:860,y:1060,s:1.1,ex:'angry',enter:[1300,1060,.4]},{who:'mahhi',x:370,y:1080,s:1,ex:'flat',enter:[-300,1080,.6]},{who:'hm2',x:710,y:1080,s:1,ex:'flat',enter:[1300,1080,.8]}],cap:'पूरा घर <b>क़ाज़ी</b> की तरफ़'});
// ======== WHY (family compliments)
SEQ(99.9,113.1,[
 ()=>({set:'entrance',cam:[[0,-40,1.08,-2],[0,20,1.2,-2]]}),
 ()=>({set:'living',cam:[[0,0,1.1,0],[0,0,1.2,2]],cast:[{who:'mom',x:300,y:1060,s:1.2,ex:'smile',talk:true},{who:'hm3',x:760,y:1060,s:1.2,ex:'smile',talk:true},{who:'uditi',x:540,y:1120,s:1,ex:'smile'}],bubbles:[[300,640,'sundar! 😍',0.2],[760,640,'beautiful!',0.8]]}),
 ()=>({set:'living',cctv:'CAM 02 · FAMILY WEEK',cam:[[0,-60,1.02,0],[0,-60,1.12,0]],cast:[{who:'hm1',x:200,y:1060,s:1},{who:'mom',x:400,y:1050,s:1},{who:'uditi',x:600,y:1050,s:1.05},{who:'hm3',x:820,y:1060,s:1}],bubbles:[[820,720,'so pretty!',0.4]]})],
 ['क्योंकि family week में','सबके घरवालों ने','उसके <b>looks</b> की तारीफ़ की']);
// ======== HOUSE POV: drama for footage
SEQ(113.1,136.6,[
 ()=>({set:'board',cam:[[0,0,1,0],[0,-30,1.1,-2]],items:[{who:'hm1',x:260,y:640,r:-6,label:'HOUSEMATE',ex:'angry',t0:0},{who:'hm4',x:760,y:620,r:5,label:'HOUSEMATE',ex:'angry',t0:.2},{who:'mahhi',x:520,y:1120,r:-2,label:'MAHHI',ex:'flat',t0:.4}],tags:[[140,1500,'"SHE WANTS FOOTAGE"',.8]]}),
 ()=>({set:'living',cam:[[0,0,1.15,-5],[0,0,1.25,-2]],cast:[{who:'hm4',x:360,y:1040,s:1.5,ex:'flat',talk:true,look:1},{who:'hm1',x:720,y:1040,s:1.5,ex:'smile',look:-1}],bubbles:[[540,640,'DRAMA!',0.2,'#FFE600']]}),
 ()=>DIDIc('shock'),
 ()=>({set:'card',lines:[['HONESTLY?',0,'#F4EFE6',130],['SHOCKING.',0.25,'#FF1E1E',170]]}),
 ()=>DIDIlow('angry'),
 ()=>({set:'card',lines:[['THEY TOOK THE',0,'#F4EFE6',110],['WRONG',0.2,'#FFE600',200],['SIDE.',0.4,'#F4EFE6',150]]})],
 ['"वो <b>drama</b> कर रही है"','"<b>footage</b> के लिए"','honestly मुझे','बहुत <b>shocking</b> लगा','वो सब ग़लत थे','<b>wrong stand</b>']);
// ======== 3 MONTHS
SEQ(136.6,152.2,[
 ()=>DIDIc('flat',-3),
 ()=>({set:'board',cam:[[0,0,1.02,0],[0,-20,1.12,2]],items:[{who:'uditi',x:300,y:640,r:-5,label:'UDITI',ex:'smile',t0:0},{who:'qazi',x:780,y:660,r:4,label:'QAZI',ex:'smile',t0:.2},{who:'arishfa',x:540,y:1160,r:-2,label:'ARISHFA',ex:'smile',t0:.4}],strings:[[[300,500],[780,520],.5],[[780,520],[540,1020],.8],[[540,1020],[300,500],1.1]],tags:[[300,1500,'GROUP · 3 MONTHS',1.2]]}),
 ()=>({set:'kitchen',cam:[[0,0,1.05,0],[0,-20,1.15,3]],cast:[{who:'uditi',x:280,y:1080,s:1.25,ex:'laugh'},{who:'qazi',x:540,y:1070,s:1.25,ex:'laugh'},{who:'arishfa',x:800,y:1080,s:1.25,ex:'laugh'}]}),
 ()=>({set:'living',cam:[[0,0,1.2,4],[0,0,1.3,2]],cast:[{who:'uditi',x:300,y:1080,s:1.3,ex:'smile'},{who:'qazi',x:540,y:1070,s:1.3,ex:'smile',talk:true},{who:'arishfa',x:780,y:1080,s:1.3,ex:'smile'}]})],
 ['वजह बताती हूँ','<b>3 महीने</b> से एक group','हमेशा साथ, हँसी-मज़ाक','साथ खाना, साथ बैठना']);
SEQ(152.2,161.9,[
 ()=>({set:'card',lines:[['DAY 1',0,'#F4EFE6',150],['→',0.2,'#FF1E1E',150],['DAY 88',0.4,'#FFE600',150]]}),
 ()=>({set:'kitchen',cam:[[100,-60,1.5,-4],[60,-80,1.6,-2]],cast:[{who:'qazi',x:420,y:1080,s:1.5,talk:true,look:1},{who:'uditi',x:820,y:1080,s:1.5,ex:'smile',look:-1}]}),
 ()=>({set:'living',blurBg:20,cam:[[-0,-40,1.4,-3],[-0,-60,1.55,0]],cast:[{who:'uditi',x:540,y:1060,s:2.4,ex:'smile'}]})],
 ['3 महीने से "<b>ख़ूबसूरत</b>"…','तब तो ठीक था','"तब uncomfortable <b>नहीं</b> लगा"']);
SEQ(161.9,178.9,[
 ()=>({set:'living',cctv:'CAM 05 · DAY 88',cam:[[0,-60,1.02,0],[0,-60,1.1,0]],cast:[{who:'hm1',x:300,y:1050,s:1.1,talk:true,look:1},{who:'hm4',x:540,y:1040,s:1.1,ex:'flat',look:-1},{who:'mahhi',x:780,y:1050,s:1.1,ex:'flat',look:-1}],bubbles:[[300,700,'अचानक?',0.2]]}),
 ()=>({set:'living',cam:[[0,0,1.3,-8],[0,0,1.4,-5]],cast:[{who:'hm4',x:400,y:1040,s:1.6,talk:true,look:1},{who:'mahhi',x:740,y:1050,s:1.5,ex:'flat',look:-1}],bubbles:[[420,600,'attention!',0.3,'#FFE600']]}),
 ()=>({set:'card',lines:[['"OUTSIDE THEY SEE',0,'#F4EFE6',90],['HER BEAUTY,',0.2,'#FFE600',120],['NOT HER GAME"',0.4,'#F4EFE6',110]]}),
 ()=>({set:'living',cam:[[0,0,1.25,6],[0,0,1.35,3]],cast:[{who:'hm1',x:380,y:1040,s:1.6,ex:'angry',talk:true,look:1},{who:'qazi',x:740,y:1040,s:1.5,ex:'flat',look:-1}],bubbles:[[380,600,'GAME!',0.2,'#FFE600']]}),
 ()=>({set:'board',cam:[[0,0,1.05,0],[0,0,1.12,-2]],items:[{who:'qazi',x:540,y:820,r:-3,label:'QAZI',ex:'flat',t0:0}],tags:[[180,1300,'"PORTRAYING HIM BAD"',.3]]})],
 ['"अचानक family week में?"','"<b>attention</b> चाहिए"','"बाहर सिर्फ़ <b>beauty</b> दिख रही है"','"अब <b>game</b> खेल रही है"','"क़ाज़ी को बुरा दिखा के"']);
V(178.9,183.8,{set:'living',cam:[[-0,260,1.3,0],[-0,300,1.4,3]],cast:[{who:'hm1',x:220,y:820,s:1,ex:'flat'},{who:'mahhi',x:420,y:790,s:1,ex:'flat'},{who:'qazi',x:640,y:790,s:1,ex:'flat'},{who:'hm4',x:860,y:820,s:1,ex:'flat'},{who:'uditi',x:540,y:1380,s:1.25,ex:'sad'}],cap:'सबका यही POV… <b>उदिती को छोड़कर</b>'});
// ======== ARISHFA
SEQ(183.8,205,[
 ()=>({set:'living',cam:[[0,0,1.1,0],[0,-20,1.2,2]],cast:[{who:'hm1',x:260,y:1060,s:1.15,ex:'flat'},{who:'arishfa',x:540,y:1050,s:1.2,ex:'smile',talk:true},{who:'hm4',x:820,y:1060,s:1.15,ex:'smile'}]}),
 ()=>({set:'entrance',cam:[[0,0,1.3,-4],[0,0,1.35,-4]],cast:[{who:'uditi',x:540,y:1180,s:1.7,ex:'sad',look:-1}]}),
 ()=>({set:'living',cam:[[-120,-60,1.7,4],[-140,-80,1.8,2]],cast:[{who:'arishfa',x:540,y:1050,s:1.4,ex:'smile',talk:true},{who:'hm4',x:820,y:1060,s:1.3,ex:'smile'}]}),
 ()=>({set:'board',cam:[[0,0,1.02,0],[0,0,1.1,0]],items:[{who:'uditi',x:300,y:800,r:-5,label:'UDITI',ex:'sad',t0:0},{who:'arishfa',x:780,y:820,r:4,label:'ARISHFA',ex:'flat',t0:0}],strings:[[[300,660],[540,670],.2]],stamp:[540,1300,'NOT HER STAND',.7]}),
 ()=>({set:'bokeh',pal:['#6cf','#c77dff'],cam:[[0,0,1.1,-5],[0,0,1.2,-3]],cast:[{who:'uditi',x:540,y:1000,s:2.6,ex:'sad'}]})],
 ['<b>अरिश्फ़ा</b> भी उनके साथ','उदिती को बहुत <b>disturbing</b> लगा','"हाँ में हाँ मिला रही है"','friend का <b>stand</b> नहीं लिया','जबकि वो उसकी <b>boundaries</b> जानती है']);
// ======== KITCHEN BREAKDOWN
SEQ(205,231,[
 ()=>({set:'kitchen',cam:[[0,-40,1,0],[0,-60,1.1,0]],cast:[{who:'uditi',x:380,y:1100,s:1.3,ex:'sad'},{who:'arishfa',x:740,y:1100,s:1.3,ex:'flat',look:-1}]}),
 ()=>({set:'kitchen',blurBg:8,cam:[[160,-140,1.9,-5],[160,-170,2.2,-3]],cast:[{who:'uditi',x:380,y:1100,s:1.3,ex:'cry',talk:true,look:1}]}),
 ()=>({set:'kitchen',blurBg:8,cam:[[-180,-140,1.9,4],[-180,-160,2.05,3]],cast:[{who:'arishfa',x:740,y:1100,s:1.3,ex:'worried',look:-1}]}),
 ()=>({set:'bokeh',pal:['#6cf','#7fc8ff','#c77dff'],cam:[[0,0,1.1,6],[0,0,1.25,3]],cast:[{who:'uditi',x:540,y:1000,s:2.7,ex:'cry',talk:true}]}),
 ()=>({set:'room',cam:[[0,0,1,0],[0,-20,1.08,0]],cast:[{who:'girl',x:540,y:1200,s:.9,ex:'sad'}],fgTrauma:1}),
 ()=>({set:'kitchen',cam:[[0,-40,1.15,-3],[0,-60,1.22,0]],cast:[{who:'uditi',x:380,y:1100,s:1.3,ex:'cry',talk:true,look:1},{who:'arishfa',x:740,y:1100,s:1.3,ex:'flat',look:-1}]}),
 ()=>({set:'kitchen',blurBg:8,cam:[[160,-140,2,2],[160,-150,2.1,0]],cast:[{who:'uditi',x:380,y:1100,s:1.3,ex:'cry',talk:true,look:1}]})],
 ['फिर एक बार <b>kitchen</b> में','वो <b>रो पड़ी</b>','"मुझे लगा था <b>आप</b> समझोगी"','"आप भी नहीं समझते"','कुछ चीज़ें <b>childhood trauma</b> trigger करती हैं','"मैं हर किसी को सब नहीं बता सकती"','"पता नहीं था इतना बड़ा हो जाएगा"']);
SEQ(231,242,[
 ()=>({set:'bokeh',pal:['#6cf','#c77dff'],cam:[[-0,-140,1.8,-3],[-0,-160,2,-1]],cast:[{who:'uditi',x:540,y:1000,s:2.7,ex:'cry',talk:true}]}),
 ()=>({set:'card',lines:[['HER ONE',0,'#F4EFE6',130],['"MISTAKE":',0.2,'#FFE600',150],['TOLD MAHHI,',0.45,'#F4EFE6',100],['NOT QAZI.',0.65,'#F4EFE6',100]]}),
 ()=>({set:'kitchen',cam:[[0,-40,1.15,3],[0,-50,1.2,0]],cast:[{who:'uditi',x:380,y:1100,s:1.3,ex:'sad',talk:true,look:1},{who:'arishfa',x:740,y:1100,s:1.3,ex:'flat',look:-1}]})],
 ['"मेरी बस एक ग़लती थी"','"सीधे <b>क़ाज़ी जी</b> से बात करनी थी"','"माही जी से कर दी"']);
SEQ(242,249.3,[
 ()=>({set:'living',cam:[[0,-200,1.25,0],[0,-260,1.35,4]],cast:[{who:'hm1',x:200,y:820,s:1,ex:'angry'},{who:'mahhi',x:420,y:780,s:1,ex:'flat'},{who:'qazi',x:660,y:790,s:1,ex:'angry'},{who:'arishfa',x:880,y:820,s:1,ex:'flat'},{who:'uditi',x:540,y:1350,s:1.2,ex:'cry'}]}),
 ()=>({set:'living',cctv:'CAM 03 · DAY 89',cam:[[0,-60,1.05,0],[0,-60,1.15,0]],cast:[{who:'uditi',x:200,y:1050,s:1,ex:'sad'},{who:'hm1',x:600,y:1050,s:1,ex:'angry'},{who:'qazi',x:760,y:1030,s:1,ex:'angry'},{who:'hm4',x:920,y:1060,s:1,ex:'angry'}]})],
 ['उसने <b>sorry</b> बोला…','फिर भी पूरा घर <b>against</b>']);
// ======== MY POV
SEQ(249.3,268.5,[
 ()=>DIDI('flat'),
 ()=>({set:'board',cam:[[0,0,1.02,0],[0,-20,1.1,0]],items:[{who:'mahhi',x:300,y:760,r:-5,label:'MAHHI',ex:'flat',t0:0},{who:'amrapali',x:780,y:780,r:4,label:'AMRAPALI',ex:'flat',t0:.2}],tags:[[200,1260,'EVERY WOMAN IN THE HOUSE',.6]]}),
 ()=>DIDIc('flat',4),
 ()=>({set:'card',lines:[['FEMINISM?',0,'#FFE600',170],['"VERY CLEAR STANCE"',0.3,'#F4EFE6',90]]}),
 ()=>DIDIlow('worried')],
 ['अब मेरा <b>POV</b>','ये माही जी, अमरपाली के लिए','हर लड़की, हर औरत के लिए','जब <b>feminism</b> की बात आती है','तब stance बहुत clear होता है']);
SEQ(268.5,282,[
 ()=>BIG('NO MEANS NO.','#F4EFE6'),
 ()=>DIDIc('flat'),
 ()=>CARD([['ANY TIME.',0,'#F4EFE6',140],['ANY POINT.',0.25,'#F4EFE6',140],['ANY RELATIONSHIP.',0.5,'#FFE600',110]])],
 ['<b>No means no</b>','discomfort के लिए…','<b>any time, any point</b>']);
SEQ(282,291.9,[
 ()=>({set:'garden',cam:[[0,0,1.05,0],[0,-20,1.15,0]],cast:[{who:'boy',x:400,y:1080,s:1.3,ex:'smile',arm:'r'},{who:'girl',x:700,y:1080,s:1.3,ex:'smile',look:-1}]}),
 ()=>BIG('6 MONTHS','#FFE600'),
 ()=>({set:'garden',blurBg:8,cam:[[-160,-140,1.9,4],[-160,-160,2.05,2]],cast:[{who:'girl',x:700,y:1080,s:1.3,ex:'worried',look:-1}]})],
 ['जैसे अपने <b>partner</b> के साथ','चाहे <b>6 महीने</b> से','अचानक कोई gesture <b>uncomfortable</b> लगे — पूरा हक़ है']);
SEQ(291.9,311,[
 ()=>DIDI('flat',[[0,0,1.05,-3],[0,-30,1.15,0]]),
 ()=>BIG('SPEAK UP.','#F4EFE6'),
 ()=>DIDIc('worried'),
 ()=>CARD([["DON'T FEEL",0,'#F4EFE6',140],['SORRY.',0.25,'#FF1E1E',190]]),
 ()=>DIDIlow('flat'),
 ()=>CARD([['PARTNER.',0,'#F4EFE6',120],['FRIEND.',0.25,'#F4EFE6',120],['ANYONE.',0.5,'#FFE600',140]])],
 ['<b>speak up</b> करो','hesitate मत करो','<b>sorry</b> feel मत करो','कोई तुम्हें sorry feel <b>न</b> कराए','','partner हो या दोस्त']);
SEQ(311,325.2,[
 ()=>CARD([['HYPOCRISY.',0,'#FF1E1E',150],['DOUBLE',0.3,'#F4EFE6',150],['STANDARDS.',0.45,'#F4EFE6',150]]),
 ()=>DIDIc('angry',-3),
 ()=>({set:'garden',cam:[[0,0,1.05,0],[0,-20,1.12,0]],cast:[{who:'girl',x:380,y:1080,s:1.3,ex:'flat',talk:true,look:1},{who:'boy',x:700,y:1080,s:1.3,ex:'flat',talk:true,look:-1}]})],
 ['बहुत <b>hypocrisy</b> और double standards','हम सिखाते हैं — लड़कियाँ <b>mind change</b> कर सकती हैं','और लड़के भी — <b>खुलकर</b> express करो']);
V(325.2,329.2,DIDIc('flat'));SH[SH.length-1].cap='अगर उसे <b>discomfort</b> है…';
V(329.2,331.2,BIG('BACK OFF.','#FFE600'));SH[SH.length-1].cap='तो <b>back off</b>. बस।';
SEQ(331.2,343.6,[
 ()=>({set:'board',cam:[[0,0,1.02,0],[0,0,1.1,0]],items:[{who:'qazi',x:540,y:760,r:-3,label:'QAZI',ex:'flat',t0:0}],tags:[[200,1240,'INTENTION?  ✕',.4],[200,1360,'THE WORD:  "BEAUTIFUL"',1.2]]}),
 ()=>CARD([['IT WAS',0,'#F4EFE6',120],['THE WORD.',0.25,'#FFE600',170]]),
 ()=>({set:'garden',cam:[[180,-140,2,-3],[180,-160,2.1,-1]],cast:[{who:'uditi',x:380,y:1080,s:1.3,ex:'worried',talk:true,look:1}]})],
 ['उन्होंने उसके <b>intention</b> पर नहीं कहा','उस <b>word</b> से discomfort था','और ये उसने साफ़ <b>explain</b> किया']);
SEQ(343.6,366.5,[
 ()=>DIDI('flat'),
 ()=>({set:'living',cctv:'PLAYBACK ◀◀',cam:[[0,-60,1.02,0],[0,-60,1.1,0]],cast:[{who:'uditi',x:400,y:1050,s:1.2,ex:'flat',talk:true,look:1},{who:'arishfa',x:700,y:1050,s:1.2,ex:'flat',look:-1}]}),
 ()=>({set:'card',lines:[['"I HAVE NO',0,'#F4EFE6',120],['PROBLEM',0.2,'#FFE600',160],['WITH HIM."',0.4,'#F4EFE6',120]]}),
 ()=>DIDIc('worried',3),
 ()=>({set:'room',cam:[[0,0,1,0],[0,-20,1.08,0]],cast:[{who:'girl',x:540,y:1200,s:.9,ex:'sad'}],fgTrauma:1})],
 ['वो कोई <b>narrative</b> नहीं बना रही थी','episode देखो — कुछ नहीं बोला क़ाज़ी के ख़िलाफ़','उल्टा clarification दिया','"मुझे उनसे कोई दिक्कत नहीं"','बचपन की कुछ चीज़ें <b>trauma</b> trigger करती हैं']);
// ======== TAKEAWAY
SEQ(366.5,379,[
 ()=>DIDIc('flat'),
 ()=>BIG('3 MONTHS','#F4EFE6'),
 ()=>BIG('3 YEARS','#FFE600'),
 ()=>BIG('30 YEARS','#FF1E1E')],
 ['<b>takeaway</b>: discomfort कभी भी express करो','3 महीने की दोस्ती','3 साल की','या <b>30 साल</b> की']);
V(379,386.4,CARD([['INTENT',0,'#F4EFE6',170],['≠',0.25,'#FF1E1E',170],['IMPACT',0.45,'#FFE600',170]]));SH[SH.length-1].cap='intention ≠ <b>impact</b>';
SEQ(386.4,398.8,[
 ()=>({set:'garden',cam:[[0,0,1.05,0],[0,-20,1.12,0]],cast:[{who:'girl',x:380,y:1080,s:1.3,ex:'smile',arm:'r'},{who:'boy',x:720,y:1080,s:1.3,ex:'smile',look:-1}],fgRose:1}),
 ()=>({set:'garden',blurBg:8,cam:[[-170,-140,1.9,4],[-170,-160,2.05,2]],cast:[{who:'boy',x:720,y:1080,s:1.3,ex:'worried',look:-1}]}),
 ()=>DIDIc('flat',-3)],
 ['जैसे मैं किसी के लिए <b>rose</b> 🌹 ले गई','intention अच्छा… पर उसे <b>पसंद नहीं</b> आ सकता','ज़रूरी नहीं वो उसी तरह ले']);
SEQ(398.8,423.8,[
 ()=>DIDI('flat'),
 ()=>CARD([['LIKES.',0,'#F4EFE6',130],['DISLIKES.',0.25,'#F4EFE6',130],['TRAUMA.',0.5,'#FF1E1E',150]]),
 ()=>({set:'room',cam:[[0,0,1,0],[0,-20,1.08,0]],cast:[{who:'girl',x:540,y:1200,s:.9,ex:'sad'}],fgTrauma:1}),
 ()=>DIDIc('worried',3),
 ()=>BIG('BE CONSIDERATE.','#FFE600'),
 ()=>DIDIlow('soft'),
 ()=>DIDIc('smile',-2),
 ()=>({set:'garden',cam:[[0,0,1.1,0],[0,-20,1.15,0]],cast:[{who:'boy',x:400,y:1080,s:1.3,ex:'worried',talk:true,look:1},{who:'girl',x:700,y:1080,s:1.3,ex:'flat',look:-1}]})],
 ['सामने वाले की भी <b>likes</b>-dislikes होती हैं','childhood <b>trauma</b> होते हैं','हमें पता भी नहीं चलता','हम कुछ <b>trigger</b> कर सकते हैं','<b>considerate</b> रहो','','बस इतना कहो…','']);
V(423.8,429.1,{set:'garden',blurBg:8,cam:[[140,-140,1.9,-3],[140,-160,2.05,-1]],cast:[{who:'boy',x:400,y:1080,s:1.3,ex:'worried',talk:true,look:1}],cap:'"<b>I am so sorry</b>, I didn\'t mean to"'});
SEQ(429.1,438.7,[
 ()=>({set:'garden',cam:[[0,0,1.05,0],[0,-20,1.1,0]],cast:[{who:'boy',x:400,y:1080,s:1.3,ex:'smile',look:1},{who:'girl',x:700,y:1080,s:1.3,ex:'smile',look:-1}],bubbles:[[540,620,'✓',0.2,'#9ccc65']]}),
 ()=>({set:'card',lines:[['DRAGGED FOR',0,'#F4EFE6',110],['A WHOLE WEEK.',0.25,'#FF1E1E',140]]}),
 ()=>({set:'living',cam:[[0,-200,1.25,0],[0,-260,1.35,-4]],cast:[{who:'hm1',x:200,y:820,s:1,ex:'angry'},{who:'mahhi',x:420,y:780,s:1,ex:'flat'},{who:'qazi',x:660,y:790,s:1,ex:'angry'},{who:'hm4',x:880,y:820,s:1,ex:'angry'},{who:'uditi',x:540,y:1350,s:1.2,ex:'sad'}]})],
 ['और बात वहीं <b>ख़त्म</b>','पर उसे <b>एक हफ़्ता</b> खींचा','पूरा घर उदिती के <b>ख़िलाफ़</b>']);
// ======== MESSAGE
SEQ(438.7,466.6,[
 ()=>DIDI('smile'),
 ()=>CARD([['FOR EVERY',0,'#F4EFE6',120],['BOY & GIRL',0.25,'#FFE600',150]]),
 ()=>DIDIc('flat'),
 ()=>BIG('EXPRESS.','#F4EFE6'),
 ()=>DIDIlow('flat'),
 ()=>BIG('BACK OFF.','#FFE600'),
 ()=>DIDIc('smile',3),
 ()=>CARD([["IT'S NOT A",0,'#F4EFE6',110],['BIG DEAL.',0.25,'#F4EFE6',150]]),
 ()=>DIDI('smile',[[0,0,1.05,3],[0,-30,1.12,0]]),
 ()=>CARD([['FEELINGS',0,'#F4EFE6',150],['CAN DIFFER.',0.25,'#FFE600',150]])],
 ['ये message सबके लिए है','हर लड़के, हर लड़की के लिए','किसी भी point पर discomfort हो','<b>express</b> करो','relationship में हो या नहीं','सामने वाला <b>back off</b> करे','तुम उसकी जगह हो — back off करो','ये कोई <b>बड़ी बात</b> नहीं','ये human nature है','<b>feelings differ</b> करती हैं']);
SEQ(466.6,473.8,[
 ()=>({set:'living',blurBg:20,cam:[[-0,-40,1.4,0],[-0,-60,1.5,0]],cast:[{who:'uditi',x:540,y:1060,s:2.4,ex:'smile'}]}),
 ()=>DIDIc('smile')],
 ['जिसने ये बहुत बार सुना है','I <b>resonate</b> with you ❤️']);
SEQ(473.8,491.9,[
 ()=>DIDI('flat'),
 ()=>BIG("DON'T GASLIGHT.",'#FF1E1E'),
 ()=>DIDIc('worried'),
 ()=>CARD([['DISCOMFORT IS NOT',0,'#F4EFE6',100],['AN ATTACK',0.25,'#FFE600',150],['ON YOUR IMAGE.',0.45,'#F4EFE6',100]]),
 ()=>({set:'garden',cam:[[0,0,1.05,0],[0,-20,1.12,0]],cast:[{who:'boy',x:400,y:1080,s:1.3,ex:'smile',look:1},{who:'girl',x:700,y:1080,s:1.3,ex:'smile',look:-1}]})],
 ['कभी किसी को <b>gaslight</b> मत करो','जब वो discomfort express करे','','इससे किसी की <b>image</b> ख़राब नहीं होती','दोनों genders के लिए <b>important</b>']);
SEQ(491.9,509.86,[
 ()=>DIDI('smile'),
 ()=>DIDIc('smile',3),
 ()=>({set:'card',lines:[['NEXT:',0,'#F4EFE6',110],['CASE FILE #02',0.2,'#FF1E1E',150],['HOT TAKES ON',0.45,'#F4EFE6',90],['BOYS & GIRLS',0.6,'#FFE600',110]]}),
 ()=>DIDI('laugh',null,{cast:[{who:'didi',x:540,y:1050,s:2.3,ex:'smile',talk:true,arm:'r'}]})],
 ['अगली video में मिलते हैं','<b>hot topics</b>, hot takes','<b>SUBSCRIBE</b> 🔔','bye bye 👋']);
const TOTAL=OFF+509.86;
