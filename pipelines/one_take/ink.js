// ink.js: drawing kit for one-take films. World in two lights, ink lines that boil, one camera.
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,P=(t,a,d)=>cl((t-a)/d);
const io=x=>x*x*x*(x*(6*x-15)+10),out=x=>1-(1-x)**3,back=x=>x<=0?0:x>=1?1:1+2.2*(x-1)**3+1.2*(x-1)**2;
const rnd=n=>{const v=Math.sin(n*127.1+3.7)*43758.5;return v-Math.floor(v)};
const INK='#1d1320';
// keyframes: [[time,{x,y,z,r}],...] with smooth easing; ease 'w' = whip
function keys(K,t){let i=0;while(i<K.length-1&&K[i+1][0]<=t)i++;if(i==K.length-1)return K[i][1];const [a,A]=K[i],[b,B,e]=K[i+1],k=(e=='w'?(x=>x<.5?8*x**4:1-8*(1-x)**4):e=='o'?out:e=='l'?(x=>x):io)(cl((t-a)/(b-a)));
 const o={};for(const q in A)o[q]=q=='z'?Math.exp(lerp(Math.log(A.z),Math.log(B.z),k)):lerp(A[q],B[q],k);return o}
// camera group: c.x,c.y world point at screen centre, c.z zoom, depth d (1 = subject plane, <1 far, >1 near)
const cam=(c,d,inner,blur=0)=>{const z=1+(c.z-1)*d+(d>1?(d-1)*.15:0),X=540+(540-c.x)*0;return `<g ${blur>.4?`filter="url(#b${Math.min(5,Math.round(blur))})"`:''} transform="translate(540 960) rotate(${c.r||0}) scale(${z.toFixed(4)}) translate(${(-540-(c.x-540)*d).toFixed(2)} ${(-960-(c.y-960)*d).toFixed(2)})">${inner}</g>`};
const p=(d,f='none',w=5,x='')=>`<path d="${d}" fill="${f}" stroke="${w?INK:'none'}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${x}/>`;
const L=(d,w=4,c=INK,x='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=(x,y,w,h,f,s=4,e='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" stroke="${s?INK:'none'}" stroke-width="${s}" ${e}/>`;
const E=(x,y,a,b,f,s=4,e='')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" stroke="${s?INK:'none'}" stroke-width="${s}" ${e}/>`;
// short pen flicks scattered in a box, all leaning one way: fabric, wood, skin
function flick(x,y,w,h,n,len,ang,sw=3,c=INK,seed=1,op=.8){let d='';for(let i=0;i<n;i++){const a=x+rnd(seed+i)*w,b=y+rnd(seed+i+500)*h,l=len*(.5+rnd(seed+i+900)),g=ang+(rnd(seed+i+1300)-.5)*.5;d+=`M${a.toFixed(1)} ${b.toFixed(1)}l${(Math.cos(g)*l).toFixed(1)} ${(Math.sin(g)*l).toFixed(1)}`}return L(d,sw,c,`opacity="${op}"`)}
// draws the same set twice: lit palette, then shadow palette inside the shadow shape. This is what makes the world look lit.
let uid=0;function twoLight(draw,lit,sha,shape){const id='sh'+(uid++);return `${draw(lit)}<clipPath id="${id}"><path d="${shape}"/></clipPath><g clip-path="url(#${id})">${draw(sha)}</g>`}

// ---------- the face kit. Origin = centre of face. Roughly 420 x 640.
// f: {lid 0-1, look:[x,y], brow, browT, mouth:'smug|flat|open|o|grit', open 0-1, blush, puff}
function curls(seed,pts,r,c,lc){let s='';pts.forEach(([x,y,k],i)=>{const q=r*(k||1);s+=`<circle cx="${x}" cy="${y}" r="${q}" fill="${c}" stroke="${INK}" stroke-width="4"/>`});pts.forEach(([x,y,k],i)=>{const q=r*(k||1);s+=L(`M${x-q*.5} ${y+q*.1}q${q*.1} ${-q*.7} ${q*.6} ${-q*.5}q${q*.4} ${q*.2} ${q*.1} ${q*.6}M${x-q*.1} ${y+q*.4}q${q*.4} ${q*.1} ${q*.6} ${-q*.4}`,3,lc)});return s}
function eye(x,y,f,s,o){const w=o.ew||58,h=o.eh||40,l=f.lid??.45,lx=(f.look||[0,0])[0]*16,ly=(f.look||[0,0])[1]*12,id='e'+(uid++);
 return `<clipPath id="${id}"><ellipse cx="${x}" cy="${y}" rx="${w}" ry="${h}"/></clipPath><ellipse cx="${x}" cy="${y}" rx="${w}" ry="${h}" fill="#fbf3e8"/><g clip-path="url(#${id})"><circle cx="${x+lx}" cy="${y+ly+4}" r="${f.pr||17}" fill="${INK}"/><circle cx="${x+lx+6}" cy="${y+ly-3}" r="5" fill="#fff"/><rect x="${x-w-5}" y="${y-h-5}" width="${2*w+10}" height="${(2*h+5)*l+5}" fill="${o.lidc}"/><path d="M${x-w-5} ${y-h+(2*h)*l}q${w+5} ${8+10*l} ${2*w+10} 0" fill="none" stroke="${INK}" stroke-width="8"/></g>`+
 `<ellipse cx="${x}" cy="${y}" rx="${w}" ry="${h}" fill="none" stroke="${INK}" stroke-width="5"/>`+L(`M${x-w*.8} ${y+h+12}q${w*.8} 18 ${w*1.6} 0M${x-w*.5} ${y+h+27}q${w*.5} 11 ${w} 0`,3.5,o.line)}
function mouth(f,o){const y=o.my||178,k=f.open||0;
 if(f.mouth=='o'||f.mouth=='open'){const w=f.mouth=='o'?38:86,h=14+k*(f.mouth=='o'?46:92);return p(`M${-w} ${y}C${-w} ${y-h*.7} ${w} ${y-h*.7} ${w} ${y}C${w} ${y+h} ${-w} ${y+h} ${-w} ${y}Z`,'#2a0f1c',6)+(k>.25&&f.mouth=='open'?p(`M${-w*.62} ${y-h*.42}h${w*1.24}v${h*.2}q${-w*.62} 9 ${-w*1.24} 0Z`,'#fbf3e8',3)+p(`M${-w*.5} ${y+h*.42}q${w*.5} ${-h*.5} ${w} 0q${-w*.5} ${h*.34} ${-w} 0Z`,'#e4574f',0):'')}
 if(f.mouth=='flat')return L(`M-66 ${y}q66 ${-10} 132 4M-80 ${y-6}q-6 8 0 16M80 ${y-4}q6 9 0 18M-22 ${y+30}q22 -9 44 0`,7);
 return L(`M-96 ${y-16}C-58 ${y+30} 50 ${y+36} 104 ${y-30}`,7)+L(`M-104 ${y-30}q-8 12 -2 22M112 ${y-46}q10 10 4 26M-26 ${y+44}q28 9 54 -2`,5)}
function brows(f,o){const b=f.brow||0,T=f.browT||0;const one=(x,m)=>`<g transform="translate(${x} ${(o.by||-96)+b*-34}) rotate(${m*(T*16)}) scale(${m} 1)">${p('M-66 10C-40 -22 30 -30 72 -4C66 12 60 16 54 14C20 0 -30 4 -60 26C-70 26 -72 18 -66 10Z',o.hair,4)}${L('M-50 8l10 -16M-22 -4l8 -16M8 -8l10 -13M36 -6l10 -10',3,o.hl)}</g>`;return one(-(o.ex||98),-1)+one(o.ex||98,1)}
function stubble(c,seed=3){let d='';for(let i=0;i<130;i++){const a=rnd(seed+i)*Math.PI,q=.62+rnd(seed+i+300)*.36,x=Math.cos(a)*192*q,y=112+Math.sin(a)*206*q;if(Math.abs(x)<112&&y>142&&y<216)continue;d+=`M${x.toFixed(0)} ${y.toFixed(0)}l${(rnd(i+60)*4-2).toFixed(1)} 8`}return L(d,3,c,'opacity=".75"')}
