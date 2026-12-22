/* Tia's Case Files 03: the snub. House format from film 02, with a second character and one real scream. */
const SNOB={sk:'#C99A7B',sh:'#A87A5E',hr:'#43283A',c:['#2C2832','#1f1b24','#39333F'],foot:'#8A1024',style:'bun',ear:'#F3EBDC',ex:`<path d="M244,590Q300,640 356,590L344,740H256Z" fill="#2C2832"/>${Array.from({length:11},(_,i)=>{const a=Math.PI*(.12+.076*i);return`<circle cx="${300-Math.cos(a)*84}" cy="${590+Math.sin(a)*62}" r="10" fill="#F6EFE2" stroke="#BFB3A0" stroke-width="3"/>`}).join('')}`};
const PROF={sk:'#BF8B6C',sh:'#9B6C50',hr:'#5A463A',c:['#7E97AB','#64798b','#7089a0'],foot:'#F3EBDC',style:'crop',ear:'#BF8B6C',ex:`<path d="M262,582L300,600L338,582L338,740H262Z" fill="#7E97AB"/><path d="M137,1040H463L486,1700H114Z" fill="#3E5C86"/><path d="M137,1040H463V1072H137Z" fill="#33507A"/><path d="M300,1072V1700M176,1090q30,60 0,96M424,1090q-30,60 0,96" stroke="#2A4367" stroke-width="7" fill="none"/>`};
const P2={sk:'#E0B48F',sh:'#BB8D69',hr:'#7A4A22',c:['#D98A4A','#b86f34','#cc7f41'],foot:'#5d3b26',style:'bob'},P3={sk:'#6E4630',sh:'#573522',hr:'#1C1512',c:['#4E8C88','#39706d','#468280'],foot:'#F3EBDC',style:'crop',ear:'#6E4630',ex:'<path d="M262,582L300,600L338,582L338,740H262Z" fill="#4E8C88"/>'};
const REST=[[0,RL,RR]],K=(...a)=>a;
const LIN=(t,a,b)=>cl((t-a)/(b-a));
let C=[],F1=0;
function init(tm,vs,scr){tm.lines.forEach(l=>T[l.id]=l);V=vs;ENV=scr;END=tm.duration;
 TS=e('fine')+1.12;F1=e('fine')+.2;const c=(i,o=.16)=>s(i)-o;
 C=[0,c('why'),c('fine'),F1,TS-.02,TS+1.2,c('know'),c('leave'),c('prof'),c('bought'),c('tested'),c('school'),c('weeks'),c('bag',.3),c('wait'),c('send'),c('let'),c('slow',.1),999];
 const up=[540,640],lo=[70,790],ro=[530,790];
 GK=[[0,RL,RR],[C[1],RL,up,-3],[W('why','want'),[210,800],[390,800],3],[W('why','more')-.05,[128,470],[472,470],0],
 [C[2],RL,RR,0],[W('fine','fine'),lo,ro,3],[W('fine','totally'),[128,560],[472,560],-4],[e('fine'),[90,900],[510,900],0],
 [C[3],[150,985],[450,985],0],[TS-.5,[196,800],[404,800],0],[C[4],[66,440],[534,440],0],[C[5],[104,520],[496,520],0],[C[5]+.42,[232,800],[368,800],5],[s('sorry')-.1,[236,486],[364,486],5],
 [C[6],RL,RR,0,0],[C[7],lo,RR,-4,-5],[W('leave','but'),RL,up,3,2],[W('leave','buy'),RL,[590,600],4,5],[W('leave','show')-.05,[150,945],[450,945],-4,0],
 [C[8],RL,RR,0],[W('bought','so')-.1,RL,RR,-3],[W('bought','bought')-.05,[128,470],[472,470],0],
 [C[10],RL,up,-3],[W('tested','rude'),lo,RR,3],[W('tested','dreamed'),RL,[560,620],-2],[W('tested','more')-.05,[60,600],[540,600],3],
 [C[11],[210,840],[390,840],-3],[W('school','ignore'),[210,840],[390,840],5,-2],[W('school','seat'),[210,840],[560,700],-4,4],
 [C[12],RL,up,-3],[W('weeks','faded')-.05,lo,ro,4],
 [C[13],RL,RR,4],[W('bag','her')-.05,RL,RR,-3],[W('bag','wrong'),[262,820],[350,850],6],
 [C[14],RL,[545,600],-3],[W('wait','still'),lo,[545,640],3],[W('wait','then'),RL,[540,600],-3],
 [C[15],RL,RR,-3],[W('send','cousin'),RL,RR,3],[W('send','angry'),RL,RR,-4],
 [C[17],RL,RR,0],[C[17]+.35,RL,[545,600],-5]];
 KEY=[[0,'worried'],[C[1],'sceptical'],[W('why','want'),'worried'],[W('why','more'),'shocked'],
 [C[2],'happy'],[W('fine','totally'),'strain'],[C[3],'strain'],[C[3]+.45,'frozen'],[C[4]-.066,'scream'],[C[5]-.066,'frozen'],[C[5]+.42,'embarrassed'],
 [C[6],'worried'],[W('know','wrong'),'down'],[C[7],'worried'],[W('leave','but'),'sceptical'],[W('leave','just'),'smug'],
 [C[8],'neutral'],[C[9],'neutral'],[W('bought','bought'),'shocked'],[C[10],'neutral'],[W('tested','rude'),'sceptical'],[W('tested','dreamed'),'happy'],[W('tested','more'),'shocked'],
 [C[11],'happy'],[W('school','ignore'),'down'],[W('school','so'),'worried'],[C[12],'sceptical'],[W('weeks','later'),'worried'],[W('weeks','faded'),'shocked'],
 [C[13],'down'],[W('bag','you',2),'neutral'],[W('bag','her'),'worried'],[W('bag','wrong'),'down'],[C[14],'neutral'],[W('wait','love'),'happy'],[W('wait','buy'),'smug'],
 [C[15],'happy'],[W('send','angry'),'smug'],[C[16],'neutral'],[C[17],'smug'],[W('slow','slower')+.25,'happy']]}
const rays=(t,c,a=.5,cx=540,cy=1000)=>`<svg class=i width=1080 height=1920><g transform="translate(${cx},${cy}) rotate(${t*9})" fill="${c}" opacity="${a}">${Array.from({length:14},(_,i)=>`<path transform="rotate(${i*360/14})" d="M0,0L-150,-1700H150Z"/>`).join('')}</g></svg>`;
/* Tia's sneaker, the same one all film: scuffs, a patch, one loose lace */
const shoe=(x,y,k,r=0,fl=1)=>`<g transform="translate(${x},${y}) rotate(${r}) scale(${k*fl},${k})"><path d="M-92,-92Q-60,-78 -22,-96Q0,-56 58,-42Q112,-32 118,2V14H-104V-20Q-104,-60 -92,-92Z" fill="#E9B949" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/><path d="M60,-42Q112,-32 118,2H56Q44,-22 60,-42Z" fill="#F6EFE2" stroke="${INK}" stroke-width="5"/><path d="M-110,2H120Q128,22 116,30H-104Q-116,22 -110,2Z" fill="#F6EFE2" stroke="${INK}" stroke-width="6"/><path d="M-104,16H120" stroke="#8A1024" stroke-width="5"/><path d="M-30,-74L4,-58M-14,-86L20,-46M-2,-46L34,-46M8,-66L40,-34" stroke="#F6EFE2" stroke-width="8" stroke-linecap="round"/><path d="M-18,-80q-40,-26 -52,6q-6,26 14,38" stroke="#F6EFE2" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M78,-20l18,10M84,-6l20,4M-80,-30l22,8M-84,-16l16,8" stroke="#8b6a45" stroke-width="5" stroke-linecap="round" opacity=".75"/><path d="M-66,-50h30v26h-30z" fill="#C99435" stroke="${INK}" stroke-width="3" stroke-dasharray="6 4"/></g>`;
/* a leg from hip to a planted shoe */
const leg=(hx,hy,a,b,k=1)=>{const L=250*k,kx=hx+Math.sin(a)*L,ky=hy+Math.cos(a)*L,q=a-b,fx=kx+Math.sin(q)*L,fy=ky+Math.cos(q)*L;return{fy,h:o=>`<path d="M${hx},${hy+o}Q${kx},${ky+o} ${fx},${fy+o-30}" stroke="${INK}" stroke-width="74" fill="none" stroke-linecap="round"/><path d="M${hx},${hy+o}Q${kx},${ky+o} ${fx},${fy+o-30}" stroke="#8D5A3B" stroke-width="62" fill="none" stroke-linecap="round"/><path d="M${fx-31},${fy+o-96}h62v44h-62z" fill="#F3EBDC" stroke="${INK}" stroke-width="5"/>${shoe(fx+24,fy+o+22,1.35,Math.min(38,Math.max(-30,q*-34)))}`}};
const txt=(t,ws,x,y,sz,col,o={})=>`<div class=d style="left:${x}px;top:${y}px;font-size:${sz}px;color:${col};text-shadow:${o.sh||DS};${o.st||''}">${ws.map(w=>`<span style="opacity:${o.full?1:P(t,w.start-.06,.08)};${(o.k||[]).includes(w.w.replace(/[^A-Za-z]/g,'').toLowerCase())?`color:${o.kc}`:''}">${w.w}</span>`).join(' ')}</div>`;
const chip=(h,x,y,c=IV)=>`<div class=src style="left:${x}px;top:${y}px;color:${c};background:#1c2a22cc;padding:8px 14px;border-radius:6px;white-space:nowrap">${h}</div>`;
let SH0;
function bagAt(x,y,w,o={}){const b=$('bagd').style;b.display=w>4?'block':'none';b.transform=`translate(${x-w/2}px,${y-w/2}px) scale(${w/535*(o.fx??1)},${w/535}) rotate(${o.r||0}deg)`;if(o.fx!==undefined)b.transform=`translate(${x-w/2*o.fx}px,${y-w/2}px) scale(${w/535*o.fx},${w/535})`;b.filter=o.f||'drop-shadow(0 18px 20px #0007)';b.opacity=o.op??1}
const glow=(x,y,r,a,c='#FFE39A')=>`<div class=i style="background:radial-gradient(circle ${r}px at ${x}px ${y}px,${c},${c}00);opacity:${a}"></div>`;
const street=(t,d=1)=>`<div class=i style="background:linear-gradient(#24423a 0,#35584b 60%,#1c2f28 60.2%,#22382f)"></div><svg class=i width=1080 height=1920><g opacity="${d}"><rect x=96 y=330 width=888 height=824 fill="#E7D7B6"/><rect x=130 y=440 width=300 height=714 fill="#F6C36B" stroke="#8a6b3a" stroke-width=10 /><rect x=650 y=440 width=300 height=714 fill="#F6C36B" stroke="#8a6b3a" stroke-width=10 /><rect x=450 y=440 width=180 height=714 fill="#5d3b26" stroke="#3b2416" stroke-width=10 /><rect x=476 y=480 width=128 height=430 fill="#f0b95c"/><circle cx=608 cy=960 r=11 fill="#F1D27C"/><path d="M96,330H984V416H96Z" fill="#8A1024"/><text x=540 y=390 text-anchor=middle font-family=Bri font-weight=700 font-size=46 letter-spacing=16 fill="#F3EBDC">TRÈS CHER</text></g></svg>`;
const bird=(x,y,f)=>`<path d="M${x-34},${y-18*f}Q${x-14},${y-20*f} ${x},${y}Q${x+14},${y-20*f} ${x+34},${y-18*f}" stroke="${INK}" stroke-width="9" fill="none" stroke-linecap="round"/>`;
function render(t){let n=0;while(n<C.length-2&&C[n+1]<=t)n++;const a=C[n],z=C[n+1]>900?END:C[n+1],u=LIN(t,a,z);let bg='',mid='',fg=bug();
 const sh=$('shop').style,st=$('store').style,cam=$('cam').style;sh.display=st.display='none';$('bagd').style.display='none';cam.transform='';
 const shop=(ox,oy,k0,k1,f='')=>{sh.display='block';sh.backgroundPosition=`${ox}px ${oy}px`;sh.transform=`scale(${lerp(k0,k1,u)})`;sh.filter=f||'saturate(1.1) brightness(.8)'};
 const dk=(a=.5,b=.75)=>`<div class=i style="background:linear-gradient(rgba(30,20,14,${b}) 0,rgba(30,20,14,${a*.35}) 38%,rgba(30,20,14,${a}) 100%)"></div>`;
 /* the look: her eyes go down first, then the head; then she turns away */
 const snob=(o={})=>tia(t,{who:SNOB,u:'s',mute:1,gk:REST,key:[[0,'snob']],seed:1.3,...o});
 if(n==0){const aw=W('hook','then')-.05,lk=io(P(t,W('hook','looked',2)-.12,.4)),sad=io(P(t,W('hook','away'),.5));shop(-900,0,1.02,1.08,'saturate(1.1) brightness(.62) blur(5px)');mid=dk(.55,.7);
  const eyeY=io(P(t,.0,.45));
  fg+=snob({x:262,y:lerp(478,466,lk),w:496,l:[150,985],r:[450,985],turn:lerp(0,.62,lk),tilt:lerp(2,-9,lk),key:[[0,'snob'],[W('hook','looked',2)-.1,'snobaway']]});
  const R=176-22*sad,wob=1+.05*Math.sin(P(t,W('hook','shoes'),.3)*Math.PI);
  fg+=`<svg class=i width=1080 height=1920><g transform="translate(510,1080) scale(${wob})"><circle r=${R} fill="#F3EBDC" stroke="${CH}" stroke-width=12 /><g transform="translate(0,${8+18*sad}) rotate(${sad*5})">${shoe(-50,24,.76,-3)}${shoe(22,56,.88,2)}</g></g></svg>`;
  const w=T.hook.words;fg+=t<aw?`<div class=d style="left:100px;top:276px;font-size:112px;color:${IV};text-shadow:${DS}">She looked at<br>my <span style="color:${GO}">shoes.</span></div>`:txt(t,w.slice(5),100,276,112,IV,{k:['away'],kc:GO,st:'white-space:normal;width:660px'});}
 if(n==1){shop(-1130,60,1.05,1.12);mid=dk(.5,.55);const m=back(P(t,W('why','more')-.06,.32)),g=.35+.65*cl(m);mid+=rays(t,'#FFE39A',.16*g+.14*m,540,540)+glow(540,540,430,g*.8);
  bagAt(540,540+Math.sin(t*2.4)*7,lerp(300,430,m));fg+=caps(t,['why'],IV,DS,772,{why:['bag','more'],c:GO});fg+=tia(t,{x:320,y:858,w:440})}
 if(n==2){shop(-300,0,1.04,1.1,'saturate(1.1) brightness(.66) blur(3px)');mid=dk(.5,.6);const tr=P(t,W('fine','totally'),1.2);
  fg+=txt(t,T.fine.words.slice(0,2),110,300,130,IV)+txt(t,T.fine.words.slice(2),110,425,130,IV,{k:['totally'],kc:GO});
  fg+=tia(t,{x:lerp(250,240,u)+Math.sin(t*60)*2.2*tr,y:620,w:560,red:.35*tr})}
 if(n==3){mid=street(t);const k=io(P(t,a,.35)),b=LIN(t,TS-.75,TS);/* the door closes behind her: quiet, then pressure builds */
  fg+=tia(t,{x:lerp(330,250,b*b)+Math.sin(t*75)*(1+9*b*b),y:lerp(700,560,b*b),w:lerp(420,580,b*b),red:.25+.75*b,mute:1})+(b>0?[0,1].map(i=>{const q=(t*2.4+i*.5)%1;return`<svg class=i width=1080 height=1920 style="opacity:${b*(1-q)}"><circle cx=${540+(i?130:-130)} cy=${600-q*110} r=${16+q*26} fill="#F3EBDC"/></svg>`}).join(''):'')}
 if(n==4){const v=env(t),fr=Math.round(t*30),j=(fr%2?1:-1)*v;bg=CH;mid=rays(t*7,'#E2473B',.95,540,900)+glow(540,900,620,.55+.3*v,'#FFB347');cam.transform=`translate(${j*15}px,${-j*10}px) rotate(${j*.7}deg) scale(${1.04+.03*v})`;
  const kk=back(P(t,a,.12));fg=[0,1,2,3,4].map(i=>{const q=P(t,TS+.02+i*.03,.9);return`<svg class=i width=1080 height=1920>${bird(540+(i-2)*(130+q*150),470-q*(330+i*35),Math.sin(t*32+i))}</svg>`}).join('');
  fg+=tia(t,{x:lerp(210,60,kk)-20,y:lerp(560,470,kk),w:lerp(600,940,kk),red:1,mute:1});
  fg+=`<div class=d style="left:0;width:1080px;text-align:center;top:285px;font-size:${168+26*v}px;color:${GO};text-shadow:0 10px 0 #3a0510;transform:rotate(-4deg) scale(${lerp(.4,1,kk)})">A<span style="font-size:.95em">A</span>A<span style="font-size:1.12em">A</span>A<span style="font-size:.9em">R</span>GH!</div>`}
 if(n==5){mid=street(t);const pk=[[0,'stunned']],p=back(P(t,a,.22)),pp=P(t,e('sorry')+.05,.4);
  const g=[[0,RL,RR,0]];fg+=tia(t,{who:P2,u:'p',x:lerp(-90,86,p),y:760,w:268,mute:1,gk:g,key:pk,turn:.45,tilt:3,seed:2.1})+tia(t,{who:P3,u:'q',x:lerp(900,646,p),y:726,w:268,mute:1,gk:g,key:pk,turn:-.45,tilt:-3,seed:.4});
  const f=P(t,a,3);fg+=tia(t,{x:350,y:lerp(800,830,P(t,a+.42,.3)),w:300,red:.45});
  fg+=[0,1,2].map(i=>`<svg class=i width=1080 height=1920><path transform="translate(${400+i*130+Math.sin(t*3+i)*34},${330+f*900+i*60}) rotate(${Math.sin(t*3+i)*50})" d="M0,-26Q16,0 0,26Q-16,0 0,-26Z" fill="#F3EBDC" stroke="${INK}" stroke-width="3"/></svg>`).join('');
  fg+=caps(t,['sorry'],IV,DS,640)}
 if(n==6){bg='#1b2621';const wr=io(P(t,W('know','wrong')-.05,.4));mid=glow(540,1120,430,.5);const push=lerp(1,1.05,u);
  fg+=snob({x:540-500*push,y:-20,w:1000*push,l:[150,985],r:[450,985],tilt:2,key:[[0,'snob']]});
  fg+=`<div class=i style="background:linear-gradient(#1b262100 0,#1b262100 40%,#1b2621 50%)"></div><div class=i style="background:radial-gradient(ellipse 300px 150px at 500px 1240px,#FFE39A88,#FFE39A00)"></div>`+bug();
  const w=lerp(260,150,wr);fg+=`<svg class=i width=1080 height=1920><path d="M430,640L${500-w},1250H${500+w}L600,640Z" fill="#FFE39A" opacity=".13"/></svg>`+tia(t,{x:500-w/2,y:1250-w*1.12,w});
  fg+=`<div class=i style="background:linear-gradient(transparent 65%,#1b2621 67.5%)"></div>`+caps(t,['know'],IV,DS,846,{know:['wrong'],c:GO})}
 if(n==7){shop(lerp(-700,-1130,io(P(t,W('leave','but')-.1,.6))),40,1.04,1.1);mid=dk(.5,.6);const ex=t<W('leave','but')-.02,q=io(P(t,W('leave','but')-.05,.4)),b=back(P(t,W('leave','buy')-.05,.3));
  mid+=glow(620,530,360,q*.8);
  if(ex)fg+=pop(t,W('leave','leave')-.05,'EXIT','left:110px;top:330px;background:#2f8a57;color:#fff;font:800 92px Bri;padding:18px 40px;border-radius:14px;border:7px solid #F3EBDC');
  else bagAt(620+(1-q)*400,530+Math.sin(t*2.4)*6,lerp(290,360,b));
  if(!ex)fg+=pop(t,W('leave','show')-.05,'just to show her','left:120px;top:330px;background:#8A1024;color:#F3EBDC;font:800 54px Bri;font-stretch:78%;padding:14px 26px;box-shadow:0 10px 24px #0008;rotate:-6deg');
  fg+=caps(t,['leave'],IV,DS,772,{leave:['buy','her'],c:GO})+tia(t,{x:lerp(120,300,q),y:858,w:440})}
 if(n==8){st.display='block';st.transform=`scale(${lerp(1.02,1.14,u)})`;st.filter='saturate(1.1) brightness(.82)';mid=`<div class=i style="background:linear-gradient(#1b2621e0 0,#1b262155 32%,transparent 45%,#1b2621cc 100%)"></div>`;
  const k=out(P(t,a,.5));fg+=txt(t,T.prof.words.slice(0,5),110,292,96,IV,{k:['professor'],kc:GO,st:'white-space:normal;width:560px'});
  fg+=tia(t,{who:PROF,u:'f',back:1,mute:1,gk:REST,x:lerp(220,385,k),y:lerp(640,600,k)+Math.abs(Math.sin(t*7))*-10*(1-P(t,a+.5,.4)),w:350,tilt:Math.sin(t*1.7)*2});
  fg+=pop(t,W('prof','old')-.04,'old jeans','left:130px;top:1130px;background:#F3EBDC;color:#2A3F33;font:800 50px Bri;font-stretch:78%;padding:10px 20px;rotate:-4deg')+pop(t,W('prof','buying')-.04,'Hermès cologne','left:640px;top:800px;background:#F1D27C;color:#2A1A10;font:800 46px Bri;font-stretch:78%;padding:10px 18px;rotate:3deg');
  fg+=`<div class=src style="left:110px;top:760px;width:262px;background:#1c2a22d9;padding:12px 14px;border-radius:6px">Prof. Darren Dahl, Univ. of British Columbia. HR Reporter, 2014<br><br>Shop shown for illustration. Photo: Ar kay / Pexels</div>`}
 if(n==9){const so=W('bought','so')-.12;if(t<so){shop(-900,0,1.04,1.1,'saturate(1.1) brightness(.6) blur(4px)');mid=dk(.5,.6);const q=out(P(t,a,.45));
   fg+=snob({x:120,y:lerp(560,470,q),w:470,l:[150,985],r:[450,985],turn:.35,tilt:lerp(0,-6,q)})+tia(t,{who:PROF,u:'f',back:1,mute:1,gk:REST,x:590,y:lerp(800,850,q),w:300})+caps(t,['bought'],IV,DS,330,{bought:['down'],c:GO})}
  else{bg='#E9DFCB';mid=`<div class=i style="background:linear-gradient(transparent 77%,#D6C6A6 77.2%)"></div>`;const q=out(P(t,so,.5)),b=back(P(t,W('bought','bought')-.03,.2));fg=bug(DEEP);
   fg+=`<div style="left:255px;top:${lerp(-300,276,q)}px;width:520px;height:440px;background:#fffdf7;box-shadow:0 18px 40px #0003;padding:34px 40px;font:700 38px/1.5 Man;color:${INK}">RECEIPT<div style="left:40px;right:40px;top:100px;border-top:5px dashed #2A1A1055"></div><div style="left:40px;top:122px">1 × cologne</div><div style="left:40px;top:182px;color:#7b6a58;font-size:30px">Service: rude</div><div style="left:40px;right:40px;top:246px;border-top:5px dashed #2A1A1055"></div>${b>0?`<div style="left:88px;top:270px;font:800 118px/1 Bri;font-stretch:78%;color:${CH};border:9px solid ${CH};padding:6px 26px;transform:rotate(-8deg) scale(${lerp(1.7,1,b)});opacity:${cl(b*2)}">SOLD</div>`:''}</div>`;
   fg+=caps(t,['bought'],DEEP,NS,772,{bought:['bought'],c:CH})+tia(t,{x:320,y:858,w:440})}}
 if(n==10){bg='#E9DFCB';mid=`<div class=i style="background:linear-gradient(transparent 77%,#D6C6A6 77.2%)"></div>`;fg=bug(DEEP);const r=P(t,W('tested','rude')-.1,.4),m=out(P(t,W('tested','want')-.1,.75)),d=P(t,W('tested','dreamed')-.1,.4);
  const row=(y,l,v,c,op)=>`<div style="left:110px;top:${y}px;font:700 34px Man;color:${DEEP};opacity:${op}">${l}</div><div style="left:110px;top:${y+50}px;width:760px;height:62px;border-radius:31px;background:#d8caaa;opacity:${op}"></div><div style="left:110px;top:${y+50}px;width:${Math.max(62,760*v)}px;height:62px;border-radius:31px;background:${c};opacity:${op}"></div>`;
  const q0=1-P(t,W('tested','rude')-.18,.15);fg+=`<div class=d style="left:110px;top:330px;font-size:128px;color:${DEEP};opacity:${q0}">${pop(t,a+.05,'4 studies','position:relative')}</div><div class=d style="left:110px;top:480px;font-size:92px;color:${CH};opacity:${q0*P(t,a+.3,.15)}">about 500 people</div><div class=d style="left:110px;top:282px;font-size:56px;color:${DEEP};opacity:${cl(r)}">How much they wanted it</div>`+row(372,'Staff were nice',.36*out(d),SAGE,cl(r))+row(520,'Staff were rude',lerp(.36*out(d),.86,m),CH,cl(r))+`<div class=src style="left:110px;top:654px;color:#5b5140;font-size:24px;opacity:${r}">Direction of the result, not to scale. Luxury brands only.<br>Ward &amp; Dahl, Journal of Consumer Research, 2014</div>`;
  fg+=caps(t,['tested'],DEEP,NS,772,{tested:['Rude','more'],c:CH})+tia(t,{x:320,y:858,w:440})}
 if(n==11){bg='#8A1024';mid=`<div class=i style="background:linear-gradient(#6d0c1c,#8A1024 45%,#4b0712 78%,#36040c 78.2%)"></div>`;const ig=t>W('school','ignore')-.08,q=io(P(t,W('school','ignore')-.12,.3)),se=back(P(t,W('school','seat')-.1,.3));
  const g=[[0,RL,RR]],pr=(who,U,x,sd,tn)=>`<div style="left:0;top:0;width:1080px;height:640px;overflow:hidden">${tia(t,{who,u:U,x,y:300-(q*(1-q))*40,w:190,mute:1,gk:g,key:[[0,'happy']],seed:sd,turn:tn,back:ig})}</div>`;
  fg+=pr(P2,'a',150,.2,.5)+pr(SNOB,'b',350,.9,0)+pr(P3,'g',550,1.7,-.5);
  fg+=`<svg class=i width=1080 height=1920><rect x=128 y=590 width=604 height=140 fill="#D6C6A6" stroke="${INK}" stroke-width=5 /><rect x=110 y=560 width=640 height=44 rx=10 fill="#E7D7B6" stroke="${INK}" stroke-width=5 /><g transform="translate(830,${600}) scale(${lerp(.8,1.05,se)})"><circle r=150 cy=20 fill="#FFE39A" opacity="${.25+.4*se}"/><rect x=-62 y=0 width=124 height=28 rx=12 fill="#F1D27C" stroke="${INK}" stroke-width=5 /><path d="M-42,28L-54,120M42,28L54,120" stroke="#F1D27C" stroke-width=14 /></g></svg>`;
  const tray=`<g><rect x="190" y="800" width="220" height="24" rx="8" fill="#F3EBDC" stroke="${INK}" stroke-width="5"/><path d="M232,800v-40h44v40Z" fill="#9FD3F0" stroke="${INK}" stroke-width="4"/><circle cx="346" cy="776" r="24" fill="#E2473B" stroke="${INK}" stroke-width="4"/></g>`;
  fg+=caps(t,['school'],IV,DS,772,{school:['cool','ignore','seat'],c:GO})+tia(t,{x:320,y:858,w:440,hold:tray,front:1})}
 if(n==12){bg='#E9DFCB';mid=`<div class=i style="background:linear-gradient(transparent 77%,#D6C6A6 77.2%)"></div>`;fg=bug(DEEP);const f=io(P(t,W('weeks','faded')-.08,.7)),d=Math.round(lerp(1,14,out(P(t,W('weeks','two')-.1,.85)))),fl=(t*14)%1<.5&&d<14?1:0;
  fg+=`<div style="left:130px;top:300px;width:320px;height:360px;background:#fffdf7;border-radius:16px;box-shadow:0 16px 34px #0003;overflow:hidden"><div style="left:0;top:0;width:320px;height:84px;background:${CH};color:${IV};font:800 44px/84px Bri;text-align:center">DAY</div><div class=d style="left:0;width:320px;top:122px;text-align:center;font-size:210px;color:${INK};transform:translateY(${fl*-8}px)">${d}</div></div>`;
  mid+=glow(680,490,300,.9*(1-f));bagAt(680,490+f*26,lerp(360,270,f),{f:`grayscale(${f}) opacity(${1-.45*f}) drop-shadow(0 14px 16px #0004)`});
  fg+=caps(t,['weeks'],DEEP,NS,772,{weeks:['two','faded'],c:CH})+tia(t,{x:320,y:858,w:440})}
 if(n==13){bg='#1b2621';const h=P(t,W('bag','wanted',2)-.02,.5),hx=h<.5?1-h*2:h*2-1;mid=glow(540,520,420,.35)+(h<.5?glow(540,520,260,.5*(1-h*2)):'');
  if(h<.5)bagAt(540,520,380,{fx:Math.max(.02,io(hx)),f:'saturate(.75) drop-shadow(0 18px 20px #0007)'});
  else fg+=`<div style="left:350px;top:320px;width:380px;height:400px;transform:scaleX(${io(hx)})"><div style="left:80px;top:-52px;width:220px;height:130px;border:18px solid #C99435;border-bottom:0;border-radius:110px 110px 0 0"></div><div style="left:0;top:50px;width:380px;height:320px;background:#E0A44A;border-radius:26px;border:10px solid #C99435;overflow:hidden">${snob({x:40,y:14,w:280,l:[150,985],r:[450,985],key:[[0,'snob']]})}</div></div>`;
  fg+=caps(t,['bag'],IV,DS,772,{bag:['her','wrong'],c:GO})+tia(t,{x:320,y:858,w:440})}
 if(n==14){bg=DEEP;mid=glow(540,1050,620,.5,'#5E8A70');const k=out(P(t,a,.35)),L=(id,w,h,y,c,nn=1)=>`<div class=d style="left:52px;top:${y}px;font-size:92px;color:${c};opacity:${P(t,W(id,w,nn)-.06,.12)};transform:translateX(${lerp(-24,0,out(P(t,W(id,w,nn)-.06,.2)))}px)">${h}</div>`;
  fg+=`<div style="left:110px;top:${lerp(180,276,k)}px;width:790px;height:480px;background:${IV};transform:rotate(-1.4deg);box-shadow:0 24px 50px #0007;opacity:${k}"><div style="left:52px;top:36px;font:800 27px Man;letter-spacing:.14em;color:${DEEP}">MADE YOU FEEL SMALL?</div>${L('wait','wait',`Wait <span style="color:${CH}">2 weeks.</span>`,92,DEEP)}${L('wait','still','Still love it?',196,DEEP)}${L('wait','then',`<span style="color:${CH}">Then buy it.</span>`,300,DEEP)}<div class=src style="left:52px;top:418px;color:#5b5140">Keep your ₹ till then · Ward &amp; Dahl, J. Consumer Research, 2014</div></div>`;
  fg+=tia(t,{x:320,y:lerp(820,800,k),w:440})}
 if(n==15){bg='#E9DFCB';mid=`<div class=i style="background:linear-gradient(transparent 77%,#D6C6A6 77.2%)"></div>`;fg=bug(DEEP);const ty=Math.sin(t*26)*9*(t<W('send','she')?1:0);
  fg+=`<div class=d style="left:110px;top:284px;font-size:104px;color:${DEEP};line-height:.95">${T.send.words.slice(0,6).map(w=>`<span style="opacity:${P(t,w.start-.06,.08)};${/cousin/.test(w.w)?`color:${CH}`:''}">${w.w}</span>`).join(' ').replace('to</span>','to</span><br>')}</div>`;
  fg+=pop(t,W('send','she')-.06,`She shops when she's <span style="color:${GO}">angry.</span>`,`left:150px;top:560px;background:${CH};color:${IV};font:800 62px Bri;font-stretch:78%;padding:24px 34px;border-radius:34px 34px 34px 6px;white-space:nowrap`,'0% 100%')+pop(t,W('send','angry')+.05,'Send this to your angry shopper','left:150px;top:712px;font:800 38px Man;color:#2A3F33;white-space:nowrap','0 50%');
  fg+=tia(t,{x:300,y:800,w:440,fist:1,l:[210,770+ty],r:[390,770-ty]})+`<svg style="left:0;top:0" width=1080 height=1920><g transform="translate(520,1364) rotate(-4)"><rect x=-58 y=-95 width=116 height=200 rx=18 fill="#1d1a17"/><circle cy=-66 r=9 fill="#555"/></g></svg>`}
 if(n==16){/* the first shot again, but now the shoes are in charge */const ph=(t-a)*5.1,k=.47,X=lerp(20,318,io(u*.9)),G=1250;shop(lerp(-820,-990,u),0,1.06,1.06,'saturate(1.1) brightness(.66) blur(4px)');mid=dk(.5,.7)+`<div class=i style="background:linear-gradient(transparent 62.5%,#2a1b12 63%,#1e140e)"></div>`;
  const tl=X+141;fg+=snob({x:596,y:G-1776*.46,w:276,l:[150,985],r:[450,985],turn:lerp(-.7,-.35,u),tilt:-3,key:[[0,'snob']]});
  const A=leg(0,0,.4*Math.sin(ph),Math.max(0,Math.cos(ph))*.95),B=leg(0,0,.4*Math.sin(ph+Math.PI),Math.max(0,Math.cos(ph+Math.PI))*.95),low=Math.max(A.fy,B.fy)+60,sw=10*Math.sin(ph),sg=Math.sin(ph);
  fg+=`<svg class=i width=1080 height=1920><ellipse cx=${tl+10} cy=${G+6} rx=130 ry=13 fill="#0007"/></svg>`+tia(t,{x:X,y:G-(1130+low)*k,w:600*k,sw,turn:.42,tilt:-3+sg*2,legs:`<g transform="translate(300,1130)">${B.h(0)}${A.h(0)}</g>`,gk:[[0,[150-70*sg,1000-20*Math.abs(sg)],[450-70*sg,1000-20*Math.abs(sg)],0,2]]})+bug();
  fg+=txt(t,T.let.words,100,276,100,IV,{k:['shoes'],kc:GO,st:'white-space:normal;width:800px'})}
 if(n==17){shop(-1000,0,1.04,1.1,'saturate(1.2) brightness(.8) blur(4px)');const q=LIN(t,a,END);mid=`<div class=i style="background:linear-gradient(#1b2621dd 0,#1b262133 36%,#1b262100)"></div>`+rays(t,'#FFE39A',.22,560,1000);
  fg+=snob({x:600,y:760,w:290,l:[150,985],r:[450,985],turn:-.4,key:[[0,'stunned']]});
  fg+=tia(t,{x:lerp(110,190,q),y:640-Math.abs(Math.sin((t-a)*4.2))*12,w:540,tilt:Math.sin((t-a)*4.2)*2.5});
  const w=T.slow.words;fg+=`<div style="left:100px;top:262px;font:170px/1 Ser;color:${GO};text-shadow:${DS};white-space:nowrap;transform:scale(${lerp(.94,1.02,q)});transform-origin:0 50%">${w.map(z=>`<span style="opacity:${P(t,z.start-.05,.12)}">${z.w}</span>`).join(' ')}</div>`+bug()}
 $('bg').style.background=bg||'#1b2621';$('mid').innerHTML=mid;$('fg').innerHTML=fg}
