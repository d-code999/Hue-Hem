// Proof scene: the hotel that said no. Our palette: peach light, plum shadow, and only the hero wears cobalt.
const LIT={wall:'#F7A98C',wall2:'#F4987C',trim:'#FBC3A2',dark:'#7A2F63',floor:'#FFC2A0',wood:'#E8795E',gold:'#F2B63C'},SHA={wall:'#6B3A86',wall2:'#5C2F78',trim:'#7F4B9C',dark:'#33154A',floor:'#7C4796',wood:'#4E2568',gold:'#A8649A'};
const DEN='#2F62C9',DEN2='#2450A8',STI='#F2B63C';
function hero(f={},o={}){const sk='#F2957F',sk2='#DE6F62';
 const legs=p('M-212 880C-226 1250 -206 1600 -204 1880L-34 1880C-26 1560 -16 1300 0 1140C16 1300 26 1560 34 1880L204 1880C206 1600 226 1250 212 880Z',DEN,7)
 +L('M0 1140C-4 1060 0 980 0 900M-196 960C-150 1010 -110 1010 -84 940M196 960C150 1010 110 1010 84 940',6)+L('M-184 1000C-190 1300 -180 1600 -180 1850M184 1000C190 1300 180 1600 180 1850M-14 910C-18 980 -14 1040 -10 1090',4,STI,'stroke-dasharray="12 10"')
 +flick(-200,1020,170,800,46,34,1.4,3,'#123a86',4)+flick(30,1020,170,800,46,34,1.7,3,'#123a86',90)+flick(-190,1300,150,260,14,60,.2,3,'#8fb4ff',33,.6)+flick(40,1300,150,260,14,60,-.2,3,'#8fb4ff',44,.6)
 +[[-176,966],[-92,944],[176,966],[92,944]].map(q=>E(q[0],q[1],8,8,STI,3)).join('')
 +p('M-212 1846h186v60h-186ZM26 1846h186v60h-186Z','#9CBBF2',6)+p('M-216 1906C-262 1930 -276 1960 -270 1984H-30V1906ZM216 1906C262 1930 276 1960 270 1984H30V1906Z','#8A4A2E',7)+L('M-270 1984h240M30 1984h240',12)+L('M-150 1916q30 14 60 0M-160 1936q30 14 60 0M150 1916q-30 14 -60 0M160 1936q-30 14 -60 0',4,'#F7D9B0');
 const belt=R(-214,868,428,46,'#5B2A1E',6)+R(-36,862,72,58,STI,6)+R(-18,876,36,30,'#5B2A1E',4);
 const torso=p('M-110 300C-250 330 -300 400 -306 540C-300 700 -250 800 -236 896L236 896C250 800 300 700 306 540C300 400 250 330 110 300Z',DEN2,7);
 const shirt=p('M-112 296L-54 896H54L112 296Z','#FFF0DC',5)+L('M0 420V890',4)+[520,620,720,820].map(y=>E(0,y,8,8,'#FFF0DC',4)).join('');
 const lap=p('M-118 280L-216 372L-150 470L-70 896H-240C-250 800 -300 700 -306 540C-300 420 -240 330 -118 280Z',DEN,7)+p('M118 280L216 372L150 470L70 896H240C250 800 300 700 306 540C300 420 240 330 118 280Z',DEN,7)
 +R(-236,560,112,96,DEN,5)+p('M-240 556h120v26l-60 34l-60 -34Z',DEN2,5)+R(124,560,112,96,DEN,5)+p('M120 556h120v26l-60 34l-60 -34Z',DEN2,5)+E(-180,592,8,8,STI,3)+E(180,592,8,8,STI,3)
 +L('M-160 480L-92 880M160 480L92 880M-232 370l60 88M232 370l-60 88',4,STI,'stroke-dasharray="12 10"')+flick(-290,440,170,420,34,40,1.3,3,'#123a86',7)+flick(130,440,150,420,34,40,1.8,3,'#123a86',70);
 const arm=m=>`<g transform="scale(${m} 1)">`+p('M-262 372C-330 420 -372 600 -392 720C-396 800 -330 900 -246 966L-168 930C-220 860 -262 800 -262 740C-250 660 -230 560 -236 480Z',DEN2,7)+p('M-262 978C-236 940 -200 920 -164 914L-140 956C-176 960 -216 984 -238 1010Z','#F2957F',6)+L('M-380 700q40 20 100 6M-366 640q36 24 90 14M-300 868q30 -30 60 -36',4)+flick(-370,460,100,300,20,34,1.9,3,'#123a86',21)+`</g>`;
 const neck=p('M-84 210C-84 270 -96 296 -128 316C-60 400 60 400 128 316C96 296 84 270 84 210Z',sk2,6);
 const col=p('M-86 268L-132 300L-86 412L-8 352ZM86 268L132 300L86 412L8 352Z','#FFF0DC',6);
 return `<g>${legs}${belt}${torso}${shirt}${neck}${col}${lap}${arm(1)}${arm(-1)}</g>`+heroHead(f)}
function heroHead(f){const sk='#F2957F',sk2='#DE6F62',H='#2A1626',hl='#7b5170',o={hair:H,hl,lidc:'#EB8573',line:'#9c3d44',ew:62,eh:42,ex:92,by:-104};
 const tilt=f.tilt||0,hat=(f.hat||0);
 return `<g transform="rotate(${tilt} 0 250)">`+curls(5,[[-196,-60],[-214,0,.9],[-206,62,.8],[196,-60],[214,0,.9],[206,62,.8]],44,H,hl)
 +p('M-190 -30C-250 -50 -262 40 -226 86C-210 104 -190 96 -186 80ZM190 -30C250 -50 262 40 226 86C210 104 190 96 186 80Z',sk2,6)+L('M-222 0q-16 30 8 56M222 0q16 30 -8 56',4)
 +p('M-194 -140C-206 20 -204 170 -152 262C-96 348 92 352 148 264C204 170 208 20 194 -140C160 -250 -160 -250 -194 -140Z',sk,7)
 +p('M60 336C120 316 142 280 148 264C204 170 208 20 194 -140L150 -190C176 0 170 220 60 336Z',sk2,0,'opacity=".75"')
 +E(-118,74,54,32,'#E8605E',0,'opacity=".6"')+E(120,74,54,32,'#D94F56',0,'opacity=".6"')+L('M-150 66l12 26M-126 60l12 30M-102 64l10 24M100 64l12 26M124 60l12 28M148 62l8 20',3.5,'#a8323f')
 +stubble('#7c3040')+eye(-92,-26,f,1,o)+eye(92,-26,f,1,o)+brows(f,o)
 +p('M-16 -44C-26 30 -66 84 -54 116C-34 146 36 146 54 116C64 84 28 40 20 -44',"#E8786B",0)+L('M-16 -44C-26 30 -66 84 -54 116C-44 134 -20 130 -10 122M54 116C64 96 48 70 38 50M54 116C44 134 20 132 12 124',6)+L('M10 0l12 4M12 20l14 4M14 40l16 4',3)
 +mouth(f,o)+curls(9,[[-150,-176],[-92,-196,.9],[-30,-190,1.1],[40,-198],[102,-190,.9],[156,-172],[8,-158,.6],[70,-160,.7]],44,H,hl)
 +`<g transform="translate(0 ${-hat*70}) rotate(${-6+hat*5})">`+p('M-196 -214C-190 -420 -150 -500 -60 -476C-20 -462 20 -462 60 -480C150 -510 196 -420 196 -214Z','#F4E3C4',7)+p('M-198 -276C-60 -240 60 -240 198 -276L200 -206C60 -176 -60 -176 -200 -206Z','#8A1024',6)+p('M-330 -196C-250 -250 -200 -224 0 -212C200 -224 260 -250 330 -200C300 -130 120 -136 0 -138C-120 -136 -300 -130 -330 -196Z','#F4E3C4',7)+L('M-40 -470q30 60 20 130M50 -470q-20 50 -10 90',5)+flick(-170,-440,330,150,26,26,1.4,3,INK,55,.6)+`</g></g>`}
function clerk(f={},o={}){const sk='#D9A6C8',sk2='#B77FB4',H='#2A1626',c='#7B2147',O={hair:H,hl:'#7b5170',lidc:'#C98FBC',line:'#7a3f77',ew:44,eh:34,ex:70,by:-86,my:206};
 return p('M-130 420C-280 450 -330 560 -340 760L-350 1400H350L340 760C330 560 280 450 130 420Z',c,7)+flick(-310,560,620,700,80,40,1.4,3,'#3d0d28',12)+p('M-60 420L0 1400L60 420Z','#5e1637',5)+[560,680,800,920,1040].map(y=>E(-88,y,17,17,'#F2B63C',5)+E(88,y,17,17,'#F2B63C',5)).join('')+p('M-330 540q90 -70 170 -30l-14 44q-70 -30 -140 30ZM330 540q-90 -70 -170 -30l14 44q70 -30 140 30Z','#F2B63C',6)
 +p('M-62 240C-60 340 -66 400 -100 430C-40 480 40 480 100 430C66 400 60 340 62 240Z',sk2,6)+p('M-100 404L-104 470L-20 440L0 462L20 440L104 470L100 404L0 432Z','#FFF0DC',6)+p('M0 446l-60 -26v56ZM0 446l60 -26v56Z','#2A1626',5)
 +p('M-150 -20C-200 -30 -200 60 -148 76ZM150 -20C200 -30 200 60 148 76Z',sk2,6)
 +p('M-152 -200C-160 0 -160 200 -100 300C-50 352 50 352 100 300C160 200 160 0 152 -200C120 -290 -120 -290 -152 -200Z',sk,7)+p('M30 336C70 330 86 316 100 300C160 200 160 0 152 -200L116 -240C140 0 130 230 30 336Z',sk2,0,'opacity=".8"')
 +p('M-160 -150C-176 -320 -60 -350 -4 -318C60 -350 176 -320 160 -150C120 -240 40 -250 -4 -300C-40 -250 -120 -240 -160 -150Z',H,6)+L('M-120 -210q10 -70 80 -92M-90 -226q16 -50 66 -72M120 -210q-10 -70 -80 -92M90 -226q-16 -50 -66 -72',3,'#7b5170')
 +eye(-70,-16,f,1,O)+eye(70,-16,f,1,O)+brows(f,O)+E(-70,-16,60,54,'none',7)+E(70,-16,60,54,'none',7)+L('M-10 -20q10 -10 20 0M130 -20l24 -8M-130 -20l-24 -8',6)
 +p('M-8 0C-14 60 -40 110 -30 130C-10 150 20 150 32 130C38 110 16 60 12 0',sk2,0)+L('M-8 0C-14 60 -40 110 -30 130C-10 150 20 150 32 130',6)
 +p('M-86 172C-50 148 -20 158 0 166C20 158 50 148 86 172C60 178 20 184 0 178C-20 184 -60 178 -86 172Z',H,4)+mouth(f,O)+L('M-60 262q12 10 24 4M-110 120q-4 40 14 80M110 120q4 40 -14 80M-60 -140q60 -16 120 0M-50 -164q50 -12 100 0',4,'#7a3f77')}
// ---------- places
const lobbyBack=C=>{let s=R(-1400,-900,4600,2700,C.wall,0);for(let x=-1300;x<3100;x+=440){s+=R(x,-900,120,2560,C.trim,5)+R(x-22,1560,164,110,C.trim,5)+R(x+34,-900,10,2450,C.wall2,0)+R(x+76,-900,10,2450,C.wall2,0)+p(`M${x+170} 1560V700C${x+170} 520 ${x+390} 520 ${x+390} 700V1560Z`,C.wall2,5)+p(`M${x+200} 1380V730C${x+200} 580 ${x+360} 580 ${x+360} 730V1380Z`,C.dark,4)+L(`M${x+280} 612V1380M${x+200} 860h160M${x+200} 1120h160`,5,C.trim)}
 return s+flick(-1300,-300,4400,1700,300,40,1.5,3,INK,3,.3)+R(-1400,1640,4600,30,C.trim,5)};
const floor=C=>{let s=R(-1600,1670,5000,1600,C.floor,5);for(let i=-9;i<20;i++)s+=L(`M${540+(i-5)*210} 1670L${540+(i-5)*760} 3000`,4,INK,'opacity=".35"');for(const y of[1716,1790,1910,2110,2420])s+=L(`M-1600 ${y}H3400`,4,INK,'opacity=".35"');return s+flick(-1200,1700,4200,900,160,46,0,3,INK,8,.35)};
const rack=C=>{let s=R(1230,640,860,640,C.wood,7);for(let i=0;i<6;i++)for(let j=0;j<4;j++){const x=1256+i*138,y=666+j*150;s+=R(x,y,116,128,C.dark,4)+L(`M${x+58} ${y+16}v34`,4,C.gold)+E(x+58,y+62,13,13,'none',5)+E(x+58,y+62,13,13,C.gold,3)+L(`M${x+58} ${y+75}v30h12`,6,C.gold)}return s+p('M1190 640C1300 560 2010 560 2130 640Z',C.wood,7)};
const counter=C=>R(1110,1290,1100,70,C.trim,7)+R(1150,1360,1020,480,C.wood,7)+[0,1,2,3].map(i=>R(1190+i*246,1410,206,360,C.wall2,5)).join('')+flick(1160,1380,1000,430,90,50,1.5,3,INK,31,.45);
const bell=E(1310,1290,76,14,'#8a5a12',5)+p('M1244 1284C1250 1190 1370 1190 1376 1284Z','#F2B63C',6)+E(1310,1204,12,12,'#F2B63C',5)+L('M1274 1262q4 -40 26 -48',6,'#fff3c8');
const chand=(t)=>`<g transform="rotate(${Math.sin(t*1.4)*1.2} 540 -900)">`+L('M540 -900V60',8)+p('M300 60H780L720 150H360Z','#F2B63C',6)+[330,440,540,640,750].map(x=>E(x,40,22,34,'#FFF0C0',5)).join('')+[380,460,540,620,700].map((x,i)=>E(x,178+((i==2)?26:i%2?12:0),13,24,'#FFE3B8',4)).join('')+`</g>`;
const WEDGE='M-1600 -900H200L-260 3200H-1600ZM980 -900H3400V3200H2500L1720 1670Z';
const street=C=>{let s=R(-1500,-1200,4200,3000,C===LIT?'#FFC7A6':'#8E5FAE',0)+E(1000,120,150,150,C===LIT?'#FFE9BE':'#B687C6',0);[[-900,560,380],[-470,300,430],[1080,240,460],[1580,520,520]].forEach(([x,y,w],k)=>{s+=R(x,y,w,1400,C.wall2,6);for(let i=0;i<3;i++)for(let j=0;j<6;j++)s+=R(x+40+i*(w-60)/3,y+70+j*180,(w-150)/3,110,C.dark,4)});return s};
const hotel=C=>{let s=R(40,-700,1000,2400,C.wall,8);for(let i=0;i<3;i++)for(let j=0;j<4;j++)s+=R(110+i*310,-560+j*330,240,230,C.trim,6)+R(136+i*310,-534+j*330,188,180,C.dark,4)+L(`M${230+i*310} ${-534+j*330}v180`,5,C.trim);
 return s+flick(50,-680,980,2300,220,44,0,3,INK,17,.3)+R(290,880,500,820,C.trim,8)+R(330,930,420,770,C.dark,6)+L('M540 930V1700',7,C.trim)+E(510,1320,12,12,C.gold,5)+E(570,1320,12,12,C.gold,5)+p('M200 800H880L960 930H120Z','#8A1024',8)+[0,1,2,3,4].map(i=>L(`M${280+i*130} 806L${240+i*150} 926`,5,'#F4E3C4')).join('')
 +R(110,330,860,170,'#F2B63C',8)+R(132,352,816,126,'none',4)+`<text x="540" y="458" text-anchor="middle" font-family="Jo" font-size="118" letter-spacing="26" fill="#4a1030">HOTEL</text>`};
const pave=C=>R(-1600,1700,5000,1600,C.floor,7)+L('M-1600 1880H3400',7)+R(-1600,1884,5000,1400,C.wall2,0)+flick(-1200,1730,4000,120,60,60,0,3,INK,61,.4)+flick(-1200,1920,4000,700,120,60,0,3,INK,71,.4)+[0,1,2,3,4,5].map(i=>L(`M${-700+i*500} 1700l-60 180`,4,INK,'opacity=".5"')).join('');
const shadow=(x,y,w)=>p(`M${x-w*.5} ${y}L${x+w*.5} ${y}L${x+w*2.6} ${y+230}L${x+w*1.3} ${y+280}Z`,'#4E2568',0,'opacity=".8"');
const suitcase=(x,y)=>p(`M${x+86} ${y}q0 -52 64 -52t64 52`,'none',16)+R(x,y,300,200,'#B4552F',8)+R(x+36,y,34,200,'#7c3319',5)+R(x+230,y,34,200,'#7c3319',5)+R(x+122,y+70,60,40,'#F2B63C',5)+flick(x+10,y+10,280,180,26,30,.3,3,INK,14,.5);
// ---------- action, timed to the voice (T filled by init)
let T={},W=[],END=13;
const blink=(t,n)=>{const c=(t+n)%3.1;return c<.14?1:0};
const place=(g,x,y,s,sx=1,sy=1,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s*sx} ${s*sy})">${g}</g>`;
function lobby(t){const c=keys(T.cam,t),br=Math.sin(t*2.1);
 const up=P(t,T.up,.35),dn=io(P(t,T.down,1.5)),look=t<T.look?[0,0]:[-1,lerp(lerp(0,-.9,up),1,dn)];
 const hf={lid:Math.max(blink(t,1),t<T.look?.42:.36),look:t<T.look-.3?[0,.1]:[.9,-.1],brow:P(t,T.no+.35,.25)*1.1,browT:-.1,mouth:t>T.no+.3?'flat':'smug',hat:P(t,T.no+.15,.18)*(1-P(t,T.no+.5,.5))*.8,tilt:br*.8-3*io(P(t,1.2,.8))};
 const no=t>T.no-.02&&t<T.no+.42,ant=P(t,T.no-.45,.4)*(t<T.no?1:0);
 const cf={lid:t<T.no?lerp(.34,.2,up)+dn*.18:.5,look:t>T.no?[-.2,.1]:look,brow:t<T.no?up*1.1-dn*1.2:-.4,browT:t>T.down?.7:.1,mouth:no?'o':'flat',open:no?Math.sin(Math.PI*P(t,T.no,.42)):0,pr:13};
 const hy=640+br*4,CL=place(clerk(cf),1650,800-ant*26,.66,1+ant*.03,1-ant*.04,(t>T.no?Math.sin((t-T.no)*16)*3*(1-P(t,T.no,.7)):0));
 return cam(c,.55,twoLight(lobbyBack,LIT,SHA,WEDGE))+cam(c,.8,chand(t))+cam(c,1,twoLight(floor,LIT,SHA,WEDGE)+twoLight(rack,LIT,SHA,'M1500 400H2400V1400H1150Z')+shadow(560,1834,330)+place(hero(hf),540,hy,.6,1,1+br*.003)+CL+twoLight(counter,LIT,SHA,'M1400 1200H2400V2000H1240Z')+bell)
 +cam(c,1.5,p('M-520 2400C-560 1900 -480 1560 -330 1540C-180 1560 -110 1900 -140 2400Z','#33154A',0)+E(-330,1440,120,140,'#33154A',0)+p('M-470 1390h280l-30 -110h-220Z','#33154A',0),5)}
function outside(t){const k=t-T.cut,c=keys(T.cam2,t),land=back(P(t,T.cut+.1,.35)),br=Math.sin(t*2.1);
 const hf={lid:Math.max(blink(t,.4),.45-.45*(1-P(k,1.1,.3))),look:[lerp(0,-.1,P(k,1.4,.3)),.05],brow:lerp(1,0,P(k,1.1,.3)),mouth:k<1.15?'flat':'smug',hat:Math.sin(Math.PI*P(k,.3,.5))*.9,tilt:br*.7+(k>1.2?-3:0)};
 return cam(c,.35,twoLight(street,LIT,SHA,'M1000 -1200H3000V2000H1300Z'))+cam(c,.8,twoLight(hotel,LIT,SHA,'M620 -800H1200V1800H200Z'))+cam(c,1,twoLight(pave,LIT,SHA,'M700 1700H3600V3300H-200Z')+shadow(560,1860,330)+suitcase(-20,1650)+place(hero(hf),560,665+br*4,.6,1+.05*(1-land),1-.07*(1-land)))}
function denim(t,k){ // the cloth fills the frame: the cut is hidden inside it
 let s=R(-200,-200,1480,2320,DEN,0);const o=(t*260)%60;for(let i=-40;i<62;i++)s+=L(`M${i*40+o} -200l-700 2400`,5,'#1f4aa5','opacity=".8"');s+=flick(-100,-100,1280,2120,260,46,1.9,4,'#8fb4ff',Math.floor(t*12),.5)+L('M360 -100C340 700 380 1300 350 2100M410 -100C390 700 430 1300 400 2100',9,STI,'stroke-dasharray="44 26"')+E(760,820,64,64,'#C98a1e',9)+E(760,820,38,38,STI,7);return `<g opacity="${k}">${s}</g>`}
function render(t){uid=0;const n=Math.floor(t*8)%6;let s=t<T.cut?lobby(t):outside(t);const k=t<T.cut?P(t,T.cut-.26,.12):1-P(t,T.cut+.12,.16);if(k>0)s+=denim(t,k);
 const g=(a)=>`<filter id="b${a}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="${a*2}"/></filter>`;
 document.getElementById('v').innerHTML=`<defs>${[1,2,3,4,5].map(g).join('')}<filter id="ink" x="0" y="0" width="1080" height="1920" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="${n+2}"/><feDisplacementMap in="SourceGraphic" scale="9" xChannelSelector="R" yChannelSelector="G"/></filter></defs><g filter="url(#ink)">${s}</g>`;
 const w=W.find(q=>t>=q.a-.03&&t<q.b);const el=document.getElementById('cap');el.textContent=w?w.t:'';el.style.opacity=w?.35+.65*P(t,w.a-.03,.1):0;
 document.getElementById('gr').style.transform=`translate(${rnd(n)*50}px,${rnd(n+9)*50}px)`}
function init(d){T=d.T;W=d.W;END=d.END;const c=document.getElementById('gr'),x=c.getContext('2d'),I=x.createImageData(1200,2040);for(let i=0;i<I.data.length;i+=4){const v=90+Math.random()*130;I.data[i]=I.data[i+1]=I.data[i+2]=v;I.data[i+3]=255}x.putImageData(I,0,0)}
