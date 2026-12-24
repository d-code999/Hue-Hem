// The five places. Peach light, plum shadow, one hard diagonal between them. Each fills x -300..1380, y -200..2120. Ground line y=1640.
const PE='#F7A98C',PE2='#FFC2A0',PL='#6B3A86',PD='#33154A',PM='#4E2568',INK='#1d1320',MG='#F2B63C',CR='#FFF0DC',GR='#1F8A66',RD='#A3203A',BL='#2F62C9';
const G0=1640;
function jit(s){return rnd(s)*2-1}
function poly(c,ps,f,lw=7,s=1,op=false){c.beginPath();ps.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));if(!op)c.closePath();if(f){c.fillStyle=f;c.fill()}if(lw){c.strokeStyle=INK;c.lineCap=c.lineJoin='round';const n=ps.length,m=op?n-1:n;for(let i=0;i<m;i++){const a=ps[i],b=ps[(i+1)%n],L=Math.hypot(b[0]-a[0],b[1]-a[1]),k=Math.max(2,L/46|0);let px=a[0],py=a[1];for(let j=1;j<=k;j++){const u=j/k,q=s*31+i*7+j,x=a[0]+(b[0]-a[0])*u+(j<k?jit(q)*1.6:0),y=a[1]+(b[1]-a[1])*u+(j<k?jit(q+.5)*1.6:0);c.lineWidth=lw*(.78+.4*rnd(q+.2));c.beginPath();c.moveTo(px,py);c.lineTo(x,y);c.stroke();px=x;py=y}}}}
const box=(c,x,y,w,h,f,lw=7,s=1)=>poly(c,[[x,y],[x+w,y],[x+w,y+h],[x,y+h]],f,lw,s+x*.01);
function oval(c,x,y,rx,ry,f,lw=7,s=1,a0=0,a1=6.2832){const p=[];for(let i=0;i<=30;i++){const a=a0+(a1-a0)*i/30;p.push([x+rx*Math.cos(a),y+ry*Math.sin(a)])}if(a1-a0>6.28)p.pop();poly(c,p,f,lw,s,a1-a0<6.28&&!f)}
const mul=(c,fn,a=1)=>{c.save();c.globalCompositeOperation='multiply';c.globalAlpha=a;fn();c.restore()};
const shade=(c,ps,col='#a486c4',a=.95)=>mul(c,()=>{c.beginPath();ps.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.fillStyle=col;c.fill()},a);
function room(c,wall,floor,skirt){c.fillStyle=wall;c.fillRect(-400,-300,1880,G0-20+300-120);c.fillStyle=floor;c.fillRect(-400,G0-140,1880,800);if(skirt){c.fillStyle=skirt;c.fillRect(-400,G0-178,1880,40);poly(c,[[-400,G0-178],[1480,G0-178]],null,5,3,true)}poly(c,[[-400,G0-138],[1480,G0-138]],null,7,4,true)}
function clockAt(c,x,y,r,h,m){oval(c,x+8,y+10,r+14,r+14,PD,0);oval(c,x,y,r+12,r+12,RD,7,5);oval(c,x,y,r,r,CR,5,6);for(let i=0;i<12;i++){const a=i*Math.PI/6;poly(c,[[x+Math.sin(a)*r*.80,y-Math.cos(a)*r*.80],[x+Math.sin(a)*r*.92,y-Math.cos(a)*r*.92]],null,i%3?5:10,i,true)}const H=(h%12+m/60)*Math.PI/6,M=m*Math.PI/30;poly(c,[[x,y],[x+Math.sin(H)*r*.5,y-Math.cos(H)*r*.5]],null,14,8,true);poly(c,[[x,y],[x+Math.sin(M)*r*.76,y-Math.cos(M)*r*.76]],null,9,9,true);oval(c,x,y,8,8,MG,4)}
function plant(c,x,y,k=1){for(let i=-3;i<=3;i++){const a=i*.30,l=(300-Math.abs(i)*28)*k,tx=x+Math.sin(a)*l,ty=y-120*k-Math.cos(a)*l,nx=Math.cos(a)*30*k,ny=Math.sin(a)*30*k,mx=x+Math.sin(a)*l*.5,my=y-120*k-Math.cos(a)*l*.5;poly(c,[[x,y-110*k],[mx-nx,my-ny],[tx,ty],[mx+nx,my+ny]],i%2?GR:'#176B50',6,i+20)}poly(c,[[x-78*k,y-130*k],[x+78*k,y-130*k],[x+56*k,y],[x-56*k,y]],MG,7,3);shade(c,[[x-78*k,y-130*k],[x-20*k,y-130*k],[x-14*k,y],[x-56*k,y]])}
const PLACES={
 work(c){room(c,PE,'#D98A7B',PL);
  box(c,60,330,560,760,'#FFD9B8',9,1);for(let i=0;i<7;i++){const h=[260,420,330,520,300,450,240][i];c.fillStyle=i%2?'#EE9A86':'#E08478';c.fillRect(66+i*79,1086-h,79,h);for(let j=0;j<h/60-1;j++){c.fillStyle='#FFD9B8';c.fillRect(82+i*79,1086-h+24+j*58,16,26);c.fillRect(112+i*79,1086-h+24+j*58,16,26)}}box(c,60,330,560,760,null,9,1);poly(c,[[340,330],[340,1090]],null,10,2,true);poly(c,[[60,700],[620,700]],null,10,3,true);box(c,30,1088,620,30,CR,7,4);
  shade(c,[[700,-300],[1480,-300],[1480,G0-140],[1010,G0-140]],'#8e6aa8');shade(c,[[1010,G0-140],[1480,G0-140],[1480,2300],[1180,2300]],'#8e6aa8')},
 lunch(c){room(c,'#F9B79A','#C8705F',RD);
  for(let i=0;i<9;i++){const x=-240+i*190;poly(c,[[x,120],[x+95,235],[x+190,120]],null,5,i,true);for(let j=0;j<=8;j++){const u=j/8,px=x+190*u,py=120+460*u*(1-u);oval(c,px,py,20,20,j%2?MG:'#F08A3C',4,i*9+j)}}
  [[90,430,220,280,GR],[380,390,180,220,RD],[880,440,240,300,PL]].forEach(([x,y,w,h,f],i)=>{box(c,x,y,w,h,MG,7,i);box(c,x+22,y+22,w-44,h-44,f,5,i+3);oval(c,x+w/2,y+h*.42,w*.17,h*.16,'#C9774F',4,i);poly(c,[[x+w*.2,y+h-24],[x+w*.32,y+h*.62],[x+w*.68,y+h*.62],[x+w*.8,y+h-24]],CR,4,i)});
  box(c,-300,1210,1780,46,CR,8,7);c.fillStyle='#8A4A2E';for(const x of[-60,1080])box(c,x,1256,46,270,'#8A4A2E',7,x);[[60,MG],[330,GR],[900,RD],[1130,MG]].forEach(([x,f],i)=>{oval(c,x,1206,92,20,CR,5,i);poly(c,[[x-66,1200],[x-34,1150],[x+34,1150],[x+66,1200]],f,6,i);poly(c,[[x-14,1130],[x-24,1100],[x-8,1070]],null,4,i,true);poly(c,[[x+18,1130],[x+8,1100],[x+24,1070]],null,4,i,true)});
  shade(c,[[-400,-300],[260,-300],[-40,G0-140],[-400,G0-140]],'#8e6aa8')},
 airport(c){room(c,PE2,'#E3A08E',PL);
  box(c,-300,360,1780,860,'#FFE3C4',10,1);c.fillStyle='#F3A184';c.fillRect(-300,1030,1780,186);
  poly(c,[[420,980],[560,880],[1050,860],[1480,860],[1480,1010],[600,1030]],CR,8,4);poly(c,[[1180,870],[1290,600],[1400,600],[1370,870]],RD,8,5);for(let i=0;i<8;i++)oval(c,650+i*66,930,15,18,PL,4,i);poly(c,[[760,980],[640,1130],[760,1130],[960,985]],'#E8D3C0',7,6);
  for(const x of[-40,330,700,1070])poly(c,[[x,360],[x,1220]],null,12,x,true);box(c,-300,1206,1780,30,CR,8,3);
  box(c,250,170,580,150,PD,8,2);c.font='600 62px Jost';c.fillStyle=MG;c.textAlign='left';c.fillText('4:00   GATE 5',300,268);
  shade(c,[[760,-300],[1480,-300],[1480,G0-140],[1120,G0-140]],'#8e6aa8')},
 date(c){room(c,PL,PM,PD);
  oval(c,860,420,110,110,PE2,8,1);c.fillStyle=PM;[[-200,900,300],[80,760,240],[300,980,260],[540,840,220],[740,960,300],[1020,800,280]].forEach(([x,y,w],i)=>{c.fillStyle=i%2?'#5A2F7C':PM;c.fillRect(x,y,w,G0-140-y);for(let j=0;j<4;j++)for(let k=0;k<3;k++)if(rnd(i*9+j*3+k)>.45){c.fillStyle=MG;c.fillRect(x+34+k*70,y+40+j*84,26,38)}});poly(c,[[-400,G0-138],[1480,G0-138]],null,7,4,true);
  poly(c,[[-300,260],[100,380],[540,400],[980,350],[1400,230]],null,6,2,true);[[-120,316],[100,380],[320,392],[540,400],[760,378],[980,350],[1200,288]].forEach(([x,y],i)=>{poly(c,[[x,y],[x,y+34]],null,5,i,true);mul(c,()=>{},1);c.save();c.globalAlpha=.28;oval(c,x,y+58,62,62,MG,0);c.restore();oval(c,x,y+58,24,28,'#FFE08A',6,i)});
  shade(c,[[-400,1000],[1480,700],[1480,2300],[-400,2300]],'#b79fd0')},
 party(c){room(c,'#7B2F78','#4A1F5C',PD);
  for(let i=0;i<46;i++){const a=rnd(i+3)*1880-400,b=rnd(i+60)*1500-100;c.save();c.translate(a,b);c.rotate(-.4);c.fillStyle=['#F59AB0',MG,PE2][i%3];c.globalAlpha=.75;c.fillRect(0,0,34,22);c.restore()}
  poly(c,[[540,-300],[540,250]],null,7,1,true);oval(c,540,400,150,150,'#F3D9E4',9,2);for(let i=-3;i<=3;i++){poly(c,[[540-Math.sqrt(Math.max(0,150*150-(i*40)**2)),400+i*40],[540+Math.sqrt(Math.max(0,150*150-(i*40)**2)),400+i*40]],null,4,i,true)}for(const k of[-.8,-.4,0,.4,.8]){const p=[];for(let i=0;i<=12;i++){const y=-150+i*25;p.push([540+k*Math.sqrt(Math.max(0,22500-y*y)),400+y])}poly(c,p,null,4,k*9,true)}shade(c,[[390,400],[450,500],[540,550],[640,520],[500,440],[430,300]],'#b79fd0');
  for(let i=0;i<8;i++){const x=-280+i*220;poly(c,[[x,90],[x+110,150],[x+220,90]],null,5,i,true);poly(c,[[x+30,106],[x+190,106],[x+110,230]],[MG,'#E0457B',PE][i%3],6,i)}
  [[-60,300],[180,250],[850,280],[1080,320]].forEach(([x,h],i)=>{const y=G0-138;c.fillStyle=PD;oval(c,x,y-h-60,62,70,PD,0);poly(c,[[x-120,y],[x-96,y-h+30],[x+96,y-h+30],[x+120,y]],PD,0);poly(c,[[x+(i%2?70:-70),y-h+60],[x+(i%2?150:-150),y-h-110],[x+(i%2?186:-186),y-h-100],[x+(i%2?100:-100),y-h+120]],PD,0)})}};
const ORDER=['work','lunch','airport','date','party'],OUT=['blazer','kurta','sweater','shirt','silk'];
