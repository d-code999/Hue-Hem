// paints one whole drawing: colour shapes, one shadow shape, then ink
const COL={skin:'#F2957F',jean:'#2F62C9',jacket:'#2450A8',shirt:'#FFF0DC',shoe:'#8A4A2E',sole:'#F7D9B0',cuff:'#9CBBF2',hat:'#F4E3C4',band:'#8A1024',hair:'#2A1626',white:'#fbf3e8',dark:'#1d1320',lidc:'#EB8573',cheek:'#E8605E',belt:'#5B2A1E'};
const rnd=n=>{const v=Math.sin(n*127.1+3.7)*43758.5;return v-Math.floor(v)};
function P(x,ps){x.beginPath();for(const p of ps){p.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.closePath()}}
function drawCelW(x,c,seed=1){for(const[n,ps]of c.fills){P(x,ps);x.fillStyle=COL[n];x.fill('evenodd')}
 x.save();x.globalCompositeOperation='multiply';P(x,c.shade);x.fillStyle='#a486c4';x.fill('evenodd');x.restore();
 x.strokeStyle='#1d1320';x.lineCap=x.lineJoin='round';[...c.ink,...c.fold.map(l=>[3.4,l])].forEach(([w,l],k)=>{const n=l.length;for(let i=1;i<n;i++){const e=Math.min(1,.45+Math.min(i,n-i)/7),v=.86+.28*rnd(Math.floor(i/6)+k*17+seed)*(1-(i%6)/6)+.28*rnd(Math.floor(i/6)+1+k*17+seed)*(i%6)/6;x.lineWidth=w*e*v;x.beginPath();x.moveTo(...l[i-1]);x.lineTo(...l[i]);x.stroke()}})}
