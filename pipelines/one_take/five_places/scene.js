// The opening, 12.8 s, one moving camera. Everything is drawn from the clock t, so any frame can be redrawn alone.
const W=1080,H=1920,S=.95,PXM=570,CHG=[0,.5,1,34/24,44/24],DUR=12.8,TB=6.75,TC=8;
const ez=u=>{u=Math.min(1,Math.max(0,u));return u*u*(3-2*u)},cl=(u,a=0,b=1)=>Math.min(b,Math.max(a,u)),back=u=>{u=cl(u);const k=1.9;return 1+(k+1)*Math.pow(u-1,3)+k*Math.pow(u-1,2)};
function key(K,t){let i=0;while(i<K.length-1&&K[i+1][0]<=t)i++;if(t<=K[0][0])return K[0].slice(1);if(i==K.length-1)return K[i].slice(1);const u=ez((t-K[i][0])/(K[i+1][0]-K[i][0]));return K[i].slice(1).map((v,j)=>v+(K[i+1][j+1]-v)*u)}
function cam(c,x,y,z){c.setTransform(1,0,0,1,0,0);c.translate(W/2,H/2);c.scale(z,z);c.translate(-x,-y)}
const far=(c,[x,y,z],k)=>cam(c,540+(x-540)*k,960+(y-960)*k,1+(z-1)*k);
function fig(c,cel,outfit,x,y,s,seed,o={}){if(!cel)return;c.save();c.translate(x,y);
 if(!o.noshadow){c.save();c.scale(s,s);c.transform(1,0,.55,.10,0,0);c.translate(-650,-1290);c.fillStyle=o.shadow||'#4E2568';c.globalAlpha=.8;c.beginPath();for(const[n,ps]of cel.fills)if(!['white','dark','lidc','cheek','lip','gold'].includes(n))for(const q of ps){q.forEach((v,i)=>i?c.lineTo(...v):c.moveTo(...v));c.closePath()}c.fill('nonzero');c.restore()}
 c.scale(s*(o.sx||1),s*(o.sy||1));c.translate(-650,-1290);drawCel(c,cel,outfit,seed,o.lw||1);if(o.tint)mul(c,()=>{c.beginPath();for(const[,ps]of cel.fills)for(const q of ps){q.forEach((v,i)=>i?c.lineTo(...v):c.moveTo(...v));c.closePath()}c.fillStyle=o.tint;c.fill('nonzero')},.72);c.restore()}
const step2=(t,t0=0)=>Math.floor((t-t0)*24+1e-6)&~1;
function plate(c,x,y,r,i){oval(c,x,y,r,r*.20,i%4==1?'#BFD0F5':CR,5,i%9);oval(c,x,y-3,r*.62,r*.11,i%4==1?CR:'#F1D9C0',3,i%7)}
function tower(c,x,n,t,seed,land){let y=G0+30;for(let i=0;i<n;i++){const th=30,tl=land(i),u=(t-tl)/.13;if(t<tl-.13)break;const drop=t<tl?-1500*(1-Math.pow(cl((t-tl+.13)/.13),2)):0,wob=Math.sin(t*9+i*.22+seed)*Math.min(26,i*.5)+jit(i+seed)*7;const Y=y-i*th-(i%6==5?14:0)+drop;if(i%6==5){poly(c,[[x+wob-70,Y-52],[x+wob+70,Y-52],[x+wob+48,Y+8],[x+wob-48,Y+8]],i%12==5?MG:RD,6,i%9);oval(c,x+wob,Y-52,70,14,'#5B2A1E',5,i%9);y-=44}else plate(c,x+wob,Y,118+jit(i*3+seed)*10,i)}}
function eyes(c,x,y,k,t,t0,o={}){if(t<t0)return;const u=cl((t-t0)/.12),bl=((t+x*.013)%2.3)<.10?0.08:1,h=30*k*u*bl,tx=510,ty=1230,a=Math.atan2(ty-y,tx-x);for(const m of[-1,1]){oval(c,x+m*30*k,y,24*k,Math.max(2,h),'#fffaf2',0);if(h>8*k)oval(c,x+m*30*k+Math.cos(a)*10*k,y+Math.sin(a)*13*k,11*k,12*k,INK,0);if(o.glass){c.strokeStyle=MG;c.lineWidth=7*k;c.beginPath();c.arc(x+m*31*k,y,31*k,0,7);c.stroke()}}}
// Grandma is in every place, in the half dark, where nobody looks: x, ground y, size, drawing, tint, hidden below
const HID='#8a6a9c',GRAN={work:[905,G0-130,.46,'gran:0.8:0.25:18:smile','#9a6f90'],lunch:[215,1390,.46,'gran:-0.8:0.25:-18:smile',HID,1192],airport:[112,1400,.44,'gran:-0.8:0.25:-18:smile','#c08c96',1206],date:[930,G0-130,.46,'gran:0.8:0.25:18:smile','#6b4a92'],party:[140,G0-132,.46,'gran:-0.8:0.25:-18:smile','#6a3f7e']};
function gran(c,g,sd,cel){c.save();if(g[5]){c.beginPath();c.rect(-900,-900,3000,900+g[5]);c.clip()}fig(c,CELS.m_sis[cel||g[3]],'gran',g[0],g[1],g[2],sd,{lw:1.5,tint:g[4],noshadow:true});c.restore()}
function drawFrame(c,t){const f=Math.round(t*24),sd=1+(Math.floor(f/3)%3);c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.fillStyle=PD;c.fillRect(0,0,W,H);
 if(t<TB){const fr=Math.min(160,step2(t)),mx=-CM.A[fr],cel=CELS.m_A,pi=CHG.filter(v=>v<=t+1e-6).length-1,k=Object.keys(cel).find(q=>q.startsWith(fr+':')),of=OUT[pi];
  const C=key([[0,560,900,1.16],[.35,540,960,1.02],[1.45,540,960,1.02],[1.95,520,1290,1.85],[2.7,520,1260,1.95],[3.02,530,960,1.0],[3.9,525,900,1.10],[4.15,515,800,1.42],[4.70,515,800,1.46],[4.95,540,960,1.0],[5.85,560,940,1.04],[6.2,540,700,1.0],[6.75,540,-1500,1.0]],t);
  if(t<3.06){const pl=ORDER[pi],s0=-CM.A[Math.min(160,Math.round(CHG[pi]*24)&~1)],dx=(mx-s0)*PXM;far(c,C,.8);c.translate(70-dx,0);PLACES[pl](c);gran(c,GRAN[pl],sd);
   cam(c,...C);fig(c,cel[k],of,500,G0,S,sd)}
  else{cam(c,...C);poly(c,[[300,-2600],[760,-2600],[960,G0+20],[60,G0+20]],'#5A2F7C',0);oval(c,510,G0+20,450,84,PE,0);
   const E=[[150,820,1,3.36],[930,980,1.1,3.55],[880,620,.9,3.66],[190,1120,1.15,3.70],[960,1290,1.2,3.80],[90,560,.85,3.86],[740,420,.8,3.92],[300,400,.8,3.98],[110,1400,1.2,3.98],[1010,780,.8,4.0],[250,690,.7,4.02],[830,1130,.9,4.03],[560,330,.65,4.05]];
   if(t<4.86){for(const e of E)eyes(c,...e.slice(0,3),t,e[3]);eyes(c,905,1480,.72,t,3.98,{glass:true})}
   const shk=t>4.76&&t<5.05?Math.sin(t*150)*9*(5.05-t)/.29:0;c.translate(0,shk);
   if(t>5.24){const u=back((t-5.26)/.22),q=Math.min(26,step2(t,5.3)),q0=Math.max(0,q);c.save();fig(c,CELS.m_sis[q0+':sister'],'sister',800,G0+640*(1-u)+20,S*.98,sd,{noshadow:true});c.restore()}
   fig(c,cel[k],'silk',500,G0,S,sd,{shadow:'#C46F72'});
   if(t>4.6){const fast=i=>i<9?4.76+i*.035:i<14?5.2+(i-9)*.12:5.88+(i-14)*.0075;tower(c,850,120,t,2,fast);tower(c,140,112,t,5,i=>i<7?4.80+i*.04:i<12?5.3+(i-7)*.13:5.94+(i-12)*.0078)}}
  for(const g of CHG.slice(1)){const u=(t-g+.13)/.26;if(u>0&&u<1){c.setTransform(1,0,0,1,0,0);const x=1700-u*2320;poly(c,[[x-330,-50],[x+330,-50],[x+190,1980],[x-470,1980]],PD,10,3);poly(c,[[x-250,-50],[x-170,-50],[x-310,1980],[x-390,1980]],PM,0)}}}
 else{const fr=Math.min(144,step2(t,TB)),k=Object.keys(CELS.m_B).find(q=>q.startsWith(fr+':')),X=-304-CM.B[fr]*PXM,bf=Math.min(114,step2(t,TC)),of=t<7.95?'shirt':'blazer';
  const C=key([[6.75,800,250,2.3],[6.92,820,455,2.3],[7.22,820,455,2.36],[7.52,150,960,1.06],[7.62,150,960,1.06],[8.45,470,950,1.08],[8.78,600,900,1.12],[9.0,745,690,1.85],[9.38,745,690,2.0],[9.62,330,1230,2.0],[9.95,330,1330,2.1],[10.18,610,770,1.42],[11.02,600,770,1.48],[11.2,335,690,1.95],[11.86,335,690,2.02],[12.3,545,950,1.04],[12.8,545,950,1.06]],t);
  far(c,C,.97);PLACES.work(c);clockAt(c,850,450,120,9,0);const gk=t>12.45&&t<12.55?'gran:0:1:0:smile':t>12.2?'gran:0:0.45:8:smile':t>9.4&&t<10.1?'gran:0.8:0.25:18:smile':'gran:-0.8:0.25:-18:smile';gran(c,[640,G0-118,.50,gk,'#9c7fa8'],sd);plant(c,655,G0-100,.98);
  cam(c,...C);if(t>8.5)fig(c,CELS.m_boss[Math.max(8,bf)+':boss'],'boss',820-CM.boss[bf]*PXM+760*(1-back((t-8.5)/.26)),G0+14,S,sd);
  if(k)fig(c,CELS.m_B[k],of,X,G0,S,sd);
  if(t>7.93&&t<8.2){const u=(t-7.93)/.27;for(let i=0;i<14;i++){const a=i*.449+.2,r0=250+140*ez(u),r1=r0+90*(1-u);poly(c,[[X+Math.cos(a)*r0,1010+Math.sin(a)*r0*1.1],[X+Math.cos(a)*r1,1010+Math.sin(a)*r1*1.1]],null,13*(1-u)+2,i,true)}}
  if(t>11.5&&t<12.05){const u=(t-11.5)/.55;c.save();c.globalAlpha=1-u;for(const[a,b,r]of[[0,0,22],[34,-10,28],[72,4,20]])oval(c,X+92+a*(.6+u)+u*70,722+b-u*16,r*(.5+u*.7),r*(.5+u*.7)*.8,CR,4,a);c.restore()}}
 c.setTransform(1,0,0,1,0,0);const cp=CAPS.find(q=>t>=q[0]&&t<q[1]);if(cp){const u=cl((t-cp[0])/.09),k=.86+.14*back(u);c.save();c.translate(540,1512);c.scale(k,k);c.font='700 86px Jost';c.textAlign='center';c.lineJoin='round';c.lineWidth=20;c.strokeStyle=INK;c.strokeText(cp[2],0,0);c.fillStyle=cp[3]?CR:MG;c.fillText(cp[2],0,0);c.restore()}
 if(GRAIN){c.globalAlpha=.07;c.globalCompositeOperation='multiply';c.drawImage(GRAIN,-(f*37%200),-(f*53%200));c.globalAlpha=1;c.globalCompositeOperation='source-over'}}
const CAPS=[[0,.62,"She's going to"],[.62,1.48,'FIVE places today'],[1.48,1.98,'in the same'],[1.98,2.95,'pair of jeans'],[3.0,3.95,'if even ONE person'],[3.95,4.68,'notices…'],[4.72,5.28,'she washes her'],[5.28,5.86,"sister's dishes"],[5.86,6.7,'for a YEAR'],[6.86,7.36,"Nine o'clock"],[7.36,7.9,'Work'],[7.92,8.52,'Blazer on'],[8.58,8.98,'and her boss'],[8.98,9.42,'looks right'],[9.42,9.95,'at her'],[10.3,11.2,'“New haircut?”',1],[11.48,12.2,'Safe.']];
let GRAIN=null;function mkGrain(){const g=document.createElement('canvas');g.width=1300;g.height=2140;const x=g.getContext('2d'),d=x.createImageData(1300,2140);let s=7;for(let i=0;i<d.data.length;i+=4){s=(s*16807)%2147483647;const v=150+(s%105);d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}x.putImageData(d,0,0);GRAIN=g}
