// ===== CASE FILE long-form engine (puppets + sets + camera + transitions)
const SK='#F4EFE6';
const DEFS=`<defs><radialGradient id="skin" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#fffdf8"/><stop offset=".7" stop-color="${SK}"/><stop offset="1" stop-color="#d9d0c2"/></radialGradient>
<filter id="b8"><feGaussianBlur stdDeviation="8"/></filter><filter id="b20"><feGaussianBlur stdDeviation="20"/></filter><filter id="b40"><feGaussianBlur stdDeviation="40"/></filter>
<radialGradient id="door" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#fff8e6"/><stop offset="1" stop-color="#ffcf7a"/></radialGradient>
<radialGradient id="spot" cx=".5" cy=".3" r=".6"><stop offset="0" stop-color="#ffe8b0" stop-opacity=".55"/><stop offset="1" stop-color="#ffe8b0" stop-opacity="0"/></radialGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05060f"/><stop offset="1" stop-color="#2a1240"/></linearGradient>
<linearGradient id="beam" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<pattern id="cork" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#14302f"/><circle cx="7" cy="9" r="2" fill="#1d4140"/><circle cx="27" cy="31" r="1.6" fill="#0f2625"/></pattern>
<pattern id="tile" width="90" height="90" patternUnits="userSpaceOnUse"><rect width="90" height="90" fill="#e9e1d0"/><rect width="88" height="88" fill="#f4eee2"/></pattern></defs>`;
const E=(t,a,d)=>{t=Math.min(1,Math.max(0,(t-a)/d));return 1-Math.pow(1-t,3)};
const L=(a,b,k)=>a+(b-a)*k;
function cam(x,y,s,r){return `translate(540 960) rotate(${r||0}) scale(${s}) translate(${-540+x} ${-960+y})`}
// ---------- cast
const CAST={
 uditi:{hair:'#2b1a12',style:'pony',outfit:'#F2C230',ear:'#e7b84a'},
 mom:{hair:'#9a9a9a',style:'bun',outfit:'#7a1f3d',dupatta:'#d9a441',bindi:1},
 qazi:{hair:'#111',style:'short',outfit:'#161616',glasses:1,beard:1,jacket:1},
 mahhi:{hair:'#4a2a18',style:'bob',outfit:'#f1f1f1'},
 arishfa:{hair:'#1c1010',style:'long',outfit:'#e75480'},
 amrapali:{hair:'#0e0e0e',style:'long',outfit:'#2e7d32',bindi:1},
 hm1:{hair:'#222',style:'short',outfit:'#3949ab',beard:1},
 hm2:{hair:'#3a2a1a',style:'short',outfit:'#8d6e63'},
 hm3:{hair:'#5b3a29',style:'long',outfit:'#00897b'},
 hm4:{hair:'#111',style:'spiky',outfit:'#c62828'},
 boy:{hair:'#1a1a1a',style:'spiky',outfit:'#1e88e5'},
 girl:{hair:'#2b1a12',style:'long',outfit:'#8e24aa'},
};
function brows(ex){const c='#2b1a12';
 if(ex==='angry')return `<path d="M-66 -48 L-22 -30 M66 -48 L22 -30" stroke="${c}" stroke-width="10" stroke-linecap="round"/>`;
 if(['soft','sad','cry','worried'].includes(ex))return `<path d="M-64 -30 L-24 -46 M64 -30 L24 -46" stroke="${c}" stroke-width="8" stroke-linecap="round"/>`;
 if(ex==='shock')return `<path d="M-64 -50 Q-44 -66 -22 -54 M64 -50 Q44 -66 22 -54" stroke="${c}" stroke-width="8" fill="none" stroke-linecap="round"/>`;
 return '';}
function face(o,t){const ex=o.ex||'smile', bl=o.blink||0, ry=16*(1-bl)+1.5, ey=(['sad','cry','soft'].includes(ex)&&o.down!==false?10:0)+(o.down?10:0), lx=(o.look||0)*9, mo=o.mo||0;
 let eyes;
 if(ex==='laugh') eyes=`<path d="M-52 -6 Q-38 -24 -24 -6 M24 -6 Q38 -24 52 -6" stroke="#111" stroke-width="8" fill="none" stroke-linecap="round"/>`;
 else eyes=`<ellipse cx="${-38+lx}" cy="${-8+ey}" rx="11" ry="${ex==='shock'?20:ry}" fill="#111"/><ellipse cx="${38+lx}" cy="${-8+ey}" rx="11" ry="${ex==='shock'?20:ry}" fill="#111"/>
 <circle cx="${-34+lx}" cy="${-14+ey}" r="3.5" fill="#fff" opacity="${bl>.5?0:1}"/><circle cx="${42+lx}" cy="${-14+ey}" r="3.5" fill="#fff" opacity="${bl>.5?0:1}"/>`;
 let m;
 if(o.talk||ex==='laugh'||ex==='shock'){const a=ex==='laugh'?.8+.2*Math.abs(Math.sin(t*14)):ex==='shock'?.9:mo;
   m=a<.08?`<path d="M-20 52 Q0 ${ex==='angry'?46:58} 20 52" stroke="#2a1a1a" stroke-width="7" fill="none" stroke-linecap="round"/>`:`<ellipse cx="0" cy="54" rx="${14+a*8}" ry="${3+a*18}" fill="#3a1010"/>`;}
 else m=`<path d="${{smile:'M-30 44 Q0 74 30 44',soft:'M-22 50 Q0 60 22 50',flat:'M-20 52 L20 52',sad:'M-22 60 Q0 46 22 60',cry:'M-24 62 Q0 44 24 62',angry:'M-24 58 Q0 48 24 58',worried:'M-20 56 Q0 52 20 56'}[ex]||'M-30 44 Q0 74 30 44'}" stroke="#2a1a1a" stroke-width="7" fill="none" stroke-linecap="round"/>`;
 let tears='';if(ex==='cry'){for(const s of [-1,1])for(let i=0;i<3;i++){const p=((t*0.9+i/3)%1);tears+=`<ellipse cx="${s*40}" cy="${10+p*90}" rx="7" ry="11" fill="#7fc8ff" opacity="${(1-p)*.95}"/>`}}
 const red=ex==='angry'?`<circle r="100" fill="#ff1e1e" opacity=".18"/>`:'';
 return `<circle r="100" fill="url(#skin)"/>${red}<ellipse cx="-52" cy="30" rx="20" ry="12" fill="#f3a3a3" opacity="${ex==='angry'?.9:.55}"/><ellipse cx="52" cy="30" rx="20" ry="12" fill="#f3a3a3" opacity="${ex==='angry'?.9:.55}"/>${eyes}${m}${tears}`;}
function hairBack(c){if(c.style==='pony')return `<path d="M70 -60 Q190 40 120 220 Q100 120 60 40Z" fill="${c.hair}"/>`;
 if(c.style==='long')return `<path d="M-110 -10 Q-130 160 -90 260 L90 260 Q130 160 110 -10Z" fill="${c.hair}"/>`;
 if(c.style==='bob')return `<path d="M-112 -10 Q-120 90 -80 110 L80 110 Q120 90 112 -10Z" fill="${c.hair}"/>`;return ''}
function hairFront(c){const h=c.hair;
 if(c.style==='pony')return `<path d="M-104 -6 Q-110 -110 0 -112 Q110 -110 104 10 Q90 -70 30 -82 Q-50 -66 -104 -6Z" fill="${h}"/>`;
 if(c.style==='bun')return `<circle cx="0" cy="-112" r="38" fill="${h}"/><path d="M-104 0 Q-104 -104 0 -106 Q104 -104 104 0 Q60 -70 0 -72 Q-60 -70 -104 0Z" fill="${h}"/>`;
 if(c.style==='short')return `<path d="M-100 -20 Q-104 -108 0 -110 Q104 -108 100 -20 Q80 -80 0 -84 Q-80 -80 -100 -20Z" fill="${h}"/>`;
 if(c.style==='spiky')return `<path d="M-100 -20 L-90 -100 L-60 -80 L-40 -120 L-10 -90 L20 -125 L45 -88 L75 -110 L100 -20 Q60 -70 0 -76 Q-60 -70 -100 -20Z" fill="${h}"/>`;
 if(c.style==='long')return `<path d="M-106 10 Q-108 -110 0 -112 Q108 -110 106 10 Q70 -80 0 -84 Q-70 -80 -106 10Z" fill="${h}"/>`;
 if(c.style==='bob')return `<path d="M-108 20 Q-112 -110 0 -112 Q112 -110 108 20 Q100 -40 40 -80 Q-20 -60 -108 20Z" fill="${h}"/>`;return ''}
function body(c){let b=`<path d="M-100 120 Q-125 330 -115 520 H115 Q125 330 100 120 Q0 80 -100 120Z" fill="${c.outfit}"/>`;
 if(c.jacket)b+=`<path d="M-38 112 L0 260 L38 112Z" fill="#eee"/><path d="M-38 112 L-70 300 L-10 200Z M38 112 L70 300 L10 200Z" fill="#262626"/>`;
 if(c.dupatta)b+=`<path d="M-100 125 Q-10 260 110 470" stroke="${c.dupatta}" stroke-width="34" fill="none" opacity=".9"/>`;
 if(c.outfit==='#F2C230')b+=`<path d="M-40 112 Q0 150 40 112" stroke="#d9a21a" stroke-width="10" fill="none"/>`;return b}
function P(o,t){const c=CAST[o.who]||CAST.hm1;let extra='';
 if(c.beard)extra+=`<path d="M-92 20 Q-90 100 0 104 Q90 100 92 20 Q70 70 0 74 Q-70 70 -92 20Z" fill="#1d1d1d" opacity=".92"/>`;
 if(c.glasses)extra+=`<g fill="none" stroke="#111" stroke-width="7"><rect x="-74" y="-36" width="62" height="50" rx="14"/><rect x="12" y="-36" width="62" height="50" rx="14"/><path d="M-12 -14 h24 M-74 -18 l-26 -6 M74 -18 l26 -6"/></g><path d="M-64 -30 l18 0 M22 -30 l18 0" stroke="#fff" stroke-width="5" opacity="${o.glint||0}"/>`;
 if(c.bindi)extra+=`<circle cx="0" cy="-50" r="6" fill="#d2141e"/>`;
 if(c.ear)extra+=`<circle cx="-98" cy="30" r="7" fill="${c.ear}"/><circle cx="98" cy="30" r="7" fill="${c.ear}"/>`;
 const arm=o.arm?`<path d="M${o.arm==='r'?95:-95} 150 Q${o.arm==='r'?220:-220} 120 ${o.arm==='r'?190:-190} -10" stroke="${c.outfit}" stroke-width="44" fill="none" stroke-linecap="round"/><circle cx="${o.arm==='r'?190:-190}" cy="-20" r="26" fill="${SK}"/>`:'';
 const hug=o.hug?`<path d="M-95 150 Q-200 250 -40 300" stroke="${c.outfit}" stroke-width="44" fill="none" stroke-linecap="round"/>`:'';
 const sil=o.sil?` opacity="1" style="filter:brightness(0.15)"`:'';
 return `<g transform="translate(${o.x},${o.y}) scale(${o.s||1}) rotate(${o.r||0})"${sil}><g transform="rotate(${o.tilt||0})">${hairBack(c)}${body(c)}${hug}${arm}<g transform="translate(0,${o.bob||0})">${face(o,t)}${hairFront(c)}${extra}${(['soft','sad','cry','angry','shock','worried'].includes(o.ex))?brows(o.ex):''}</g></g></g>`;}
// ---------- sets (all 1080x1920)
function S_living(p){p=p||0;return `<rect width="1080" height="1920" fill="#2b1838"/><g transform="translate(${p*0.4} 0)"><circle cx="260" cy="560" r="300" fill="#c2185b" opacity=".85"/><circle cx="860" cy="480" r="240" fill="#00897b" opacity=".85"/><path d="M-200 1100 Q540 300 1280 1100Z" fill="#e0a526" opacity=".35"/>
<rect x="420" y="250" width="240" height="420" rx="120" fill="#1a0f22" stroke="#e0a526" stroke-width="14"/><circle cx="540" cy="420" r="60" fill="#e0a526" opacity=".9"/></g>
<rect y="1150" width="1080" height="770" fill="#3d2a1f"/><ellipse cx="540" cy="1500" rx="700" ry="200" fill="#5e2b4a"/>
<g transform="translate(${p} 0)"><path d="M-60 1000 Q540 860 1140 1000 L1140 1260 H-60Z" fill="#e8457a"/><path d="M-60 1180 H1140 V1300 H-60Z" fill="#c22e60"/><g fill="#2e7d32"><ellipse cx="80" cy="900" rx="60" ry="160"/><ellipse cx="150" cy="940" rx="50" ry="130"/></g><rect x="950" y="700" width="14" height="450" fill="#222"/><circle cx="957" cy="690" r="70" fill="#ffd27a" filter="url(#b20)"/></g>`}
function S_exterior(t){let w='';for(let r=0;r<6;r++)for(let c=0;c<5;c++){const o=.45+.5*Math.abs(Math.sin(r*3.1+c*1.7+t*.7));w+=`<rect x="${170+c*150}" y="${780+r*115}" width="130" height="95" fill="#ffcf7a" opacity="${o.toFixed(2)}"/>`}
 let st='';for(let i=0;i<60;i++)st+=`<circle cx="${(i*197)%1080}" cy="${(i*131)%650}" r="${1+i%3}" fill="#fff" opacity="${(.3+.6*Math.abs(Math.sin(i+t*2))).toFixed(2)}"/>`;
 const b=(a)=>`<polygon points="0,0 -90,-1300 90,-1300" fill="url(#beam)" transform="translate(${a[0]} 1560) rotate(${a[1]})"/>`;
 return `<rect width="1080" height="1920" fill="url(#sky)"/>${st}${b([120,-18+12*Math.sin(t*1.3)])}${b([960,15-12*Math.sin(t*1.1)])}<rect x="140" y="740" width="800" height="740" fill="#0d0d14"/>${w}<rect x="120" y="700" width="840" height="50" fill="#ff2e88"/><rect x="120" y="700" width="840" height="50" fill="#ff2e88" filter="url(#b20)"/><rect y="1480" width="1080" height="440" fill="#07070c"/>
<g fill="#050507"><path d="M40 1480 L70 900 L95 1480Z"/><path d="M70 900 q-120 -20 -180 60 q100 -40 180 -60 q-60 -100 -10 -170 q20 100 10 170 q120 -60 200 -10 q-110 -10 -200 10Z"/><path d="M990 1480 L1010 960 L1040 1480Z"/><path d="M1010 960 q-130 -10 -200 60 q110 -40 200 -60 q-30 -110 30 -160 q0 100 -30 160 q110 -40 170 20 q-100 -20 -170 -20Z"/></g>`}
function S_kitchen(t){let lamps='';[260,540,820].forEach((x,i)=>lamps+=`<path d="M${x} 0 V300" stroke="#111" stroke-width="5"/><path d="M${x-70} 360 L${x-40} 300 H${x+40} L${x+70} 360Z" fill="#1d1d1d"/><circle cx="${x}" cy="380" r="${90+6*Math.sin(t*3+i)}" fill="#ffcf7a" opacity=".45" filter="url(#b20)"/>`);
 return `<rect width="1080" height="1920" fill="url(#tile)"/><rect width="1080" height="1920" fill="#2a2018" opacity=".55"/>${lamps}<rect x="60" y="500" width="300" height="220" rx="12" fill="#3e4b52"/><rect x="720" y="500" width="300" height="220" rx="12" fill="#3e4b52"/>
<rect y="1180" width="1080" height="740" fill="#5a3b22"/><rect y="1150" width="1080" height="60" fill="#d9c8a8"/><g transform="translate(820 1060)"><path d="M-60 0 h120 l-14 90 h-92z" fill="#b0b8bd"/><path d="M60 20 q40 0 30 40" stroke="#b0b8bd" stroke-width="12" fill="none"/><path d="M-20 -10 q10 -40 0 -70 M15 -10 q12 -40 0 -70" stroke="#fff" stroke-width="5" fill="none" opacity="${.3+.3*Math.sin(t*4)}"/></g>`}
function S_garden(t){let st='';for(let i=0;i<40;i++)st+=`<circle cx="${(i*233)%1080}" cy="${(i*97)%700}" r="${1+i%2}" fill="#fff" opacity=".6"/>`;let fl='';for(let i=0;i<14;i++)fl+=`<circle cx="${(i*151)%1080}" cy="${400+(i*89)%500}" r="5" fill="#fff59d" opacity="${.3+.7*Math.abs(Math.sin(t*2+i))}" filter="url(#b8)"/>`;
 return `<rect width="1080" height="1920" fill="#0b1a2a"/>${st}<circle cx="840" cy="300" r="90" fill="#f4efe6"/><circle cx="840" cy="300" r="160" fill="#f4efe6" opacity=".15" filter="url(#b20)"/><path d="M0 1000 Q300 900 540 980 T1080 960 V1920 H0Z" fill="#12361f"/><path d="M0 1200 Q400 1120 1080 1220 V1920 H0Z" fill="#0d2a17"/><rect x="200" y="1180" width="680" height="40" rx="10" fill="#6d4c41"/><rect x="230" y="1220" width="20" height="160" fill="#4e342e"/><rect x="830" y="1220" width="20" height="160" fill="#4e342e"/>${fl}`}
function S_room(t){return `<rect width="1080" height="1920" fill="#0a0a0c"/><ellipse cx="540" cy="760" rx="520" ry="900" fill="url(#spot)"/><ellipse cx="540" cy="1500" rx="360" ry="70" fill="#ffe8b0" opacity=".12"/>`}
function S_bokeh(t,pal){pal=pal||['#ffb347','#ff5fa2','#ffd27a','#ff8a3d','#ffcf7a','#c77dff'];let bk='';[[200,500],[880,420],[640,260],[120,1000],[960,900],[420,700]].forEach(([x,y],i)=>bk+=`<circle cx="${x+30*Math.sin(t+i)}" cy="${y}" r="${90+i*12}" fill="${pal[i%pal.length]}" opacity=".55" filter="url(#b40)"/>`);return `<rect width="1080" height="1920" fill="#1a0f0a"/>${bk}<rect y="1380" width="1080" height="540" fill="#2a1a12"/>`}
function S_entrance(u){const op=E(u,.1,1.1),sw=4*Math.sin(u*3);let fam='';[[-170,'#1b1b1b',.15],[30,'#252525',0],[220,'#1e1e1e',.3]].forEach(([dx,c,d])=>{const k=E(u,.5+d,1.6);fam+=`<g transform="translate(${540+dx*(.6+.6*k)},${1120+180*k}) scale(${.35+.55*k})"><path d="M-95 120 Q-120 330 -110 520 H110 Q120 330 95 120 Q0 80 -95 120Z" fill="${c}"/><circle r="100" fill="${c}"/></g>`});
 return `<rect width="1080" height="1920" fill="#0f2a33"/><rect x="240" y="420" width="600" height="900" fill="url(#door)"/><rect x="240" y="420" width="600" height="900" fill="#fff4d6" filter="url(#b40)" opacity="${op}"/><path d="M0 1320 L1080 1320 L1080 1920 L0 1920Z" fill="#14363f"/>${[...Array(9)].map((_,i)=>`<path d="M540 1320 L${-600+i*285} 1920" stroke="#0a2329" stroke-width="5"/>`).join('')}<path d="M240 1320 L840 1320 L1180 1920 L-100 1920Z" fill="#fff4d6" opacity="${.25*op}"/>${fam}
<rect x="${240-300*op}" y="420" width="300" height="900" fill="#5a3b22" stroke="#2e1d10" stroke-width="12"/><rect x="${540+300*op}" y="420" width="300" height="900" fill="#5a3b22" stroke="#2e1d10" stroke-width="12"/><g transform="translate(540 300) rotate(${sw})"><path d="M-330 -120 L-300 0 M330 -120 L300 0" stroke="#999" stroke-width="5"/><rect x="-330" y="0" width="660" height="150" fill="#7a1f3d" stroke="#d9a441" stroke-width="10"/><text x="0" y="110" text-anchor="middle" font-family="Anton" font-size="104" fill="#d9a441" letter-spacing="8">FAMILY WEEK</text></g>`}
function cctvCam(x,y,s,r){return `<g transform="translate(${x},${y}) scale(${s}) rotate(${r})"><rect x="-20" y="0" width="40" height="300" fill="#151515"/><rect x="-160" y="-70" width="240" height="110" rx="20" fill="#e6e6e6"/><rect x="-190" y="-55" width="50" height="80" rx="10" fill="#333"/><circle cx="-165" cy="-15" r="22" fill="#0a0a0a"/><circle cx="-170" cy="-20" r="7" fill="#6cf"/><circle cx="40" cy="-40" r="9" fill="#ff1e1e"/></g>`}
function cctvOverlay(u,label){const rec=(Math.floor(u*2)%2)?1:0;return `<rect width="1080" height="1920" fill="#0f3" opacity=".08"/>${[...Array(40)].map((_,i)=>`<rect y="${i*48}" width="1080" height="2" fill="#000" opacity=".35"/>`).join('')}<g font-family="Inter" font-weight="700" font-size="40" fill="#fff"><circle cx="90" cy="300" r="16" fill="#ff1e1e" opacity="${rec}"/><text x="120" y="314">REC</text><text x="1000" y="314" text-anchor="end">${label||'CAM 07 · DAY 88'}</text><text x="1000" y="1260" text-anchor="end">21:14:${String(20+Math.floor(u*10)%40).padStart(2,'0')}</text></g><g stroke="#fff" stroke-width="6" fill="none" opacity=".8"><path d="M60 250 v-60 h60 M1020 250 v-60 h-60 M60 1240 v60 h60 M1020 1240 v60 h-60"/></g>`}
// evidence board (Kaz style): polaroids of puppets + red string + tags + stamp
function polaroid(who,x,y,r,label,ex,t){return `<g transform="translate(${x},${y}) rotate(${r})"><rect x="-130" y="-150" width="260" height="320" fill="#000" opacity=".35" transform="translate(10 14)"/><rect x="-130" y="-150" width="260" height="320" fill="#f4efe6"/><rect x="-110" y="-130" width="220" height="220" fill="#2b2433"/><g clip-path="inset(0)"><svg x="-110" y="-130" width="220" height="220" viewBox="-160 -150 320 320">${P({who,x:0,y:0,s:1,ex:ex||'flat'},t)}</svg></g><text x="0" y="140" text-anchor="middle" font-family="Special Elite" font-size="30" fill="#111">${label}</text><circle cx="0" cy="-140" r="12" fill="#d0312d"/></g>`}
function S_board(t,items,strings,stamp,tags){let s=`<rect width="1080" height="1920" fill="url(#cork)"/><rect width="1080" height="1920" fill="#000" opacity=".25"/>`;
 (strings||[]).forEach(([a,b,t0])=>{const k=E(t,t0,.5);const [x1,y1]=a,[x2,y2]=b;s+=`<path d="M${x1} ${y1} L${L(x1,x2,k)} ${L(y1,y2,k)}" stroke="#d0312d" stroke-width="6"/>`});
 items.forEach(it=>{const k=E(t,it.t0||0,.35);if(k>0)s+=`<g transform="translate(0 ${-60*(1-k)})" opacity="${k}">${polaroid(it.who,it.x,it.y,it.r||0,it.label,it.ex,t)}</g>`});
 (tags||[]).forEach(([x,y,txt,t0])=>{if(t>=t0){const n=Math.min(txt.length,Math.floor((t-t0)*28));s+=`<g transform="translate(${x},${y}) rotate(-2)"><rect x="-10" y="-46" width="${txt.length*25+20}" height="62" fill="#111"/><text x="0" y="0" font-family="Special Elite" font-size="42" fill="#f4efe6">${txt.slice(0,n)}</text></g>`}});
 if(stamp&&t>=stamp[3]){const k=E(t,stamp[3],.12);s+=`<g transform="translate(${stamp[0]},${stamp[1]}) rotate(-8) scale(${2-k})" opacity="${k}"><rect x="-300" y="-80" width="600" height="160" fill="none" stroke="#d0312d" stroke-width="12"/><text x="0" y="40" text-anchor="middle" font-family="Anton" font-size="110" fill="#d0312d">${stamp[2]}</text></g>`}
 return s}
// kinetic text card
function S_card(t,lines,bg){let s=`<rect width="1080" height="1920" fill="${bg||'#0B0B0B'}"/>`;const tot=lines.reduce((a,l)=>a+(l[3]||130)*1.12,0);let y=860-tot/2;
 lines.forEach(([txt,t0,col,size])=>{size=size||130;y+=size*1.12;const k=E(t,t0,.18);s+=`<text x="540" y="${y-size*0.12+(1-k)*40}" text-anchor="middle" font-family="Anton" font-size="${size}" fill="${col||'#F4EFE6'}" opacity="${k}" letter-spacing="2">${txt}</text>`;});return s}
// ---------- shot renderer
function setSvg(sh,u,t){switch(sh.set){case'living':return S_living(sh.par||0);case'exterior':return S_exterior(u);case'kitchen':return S_kitchen(u);case'garden':return S_garden(u);case'room':return S_room(u);case'bokeh':return S_bokeh(u,sh.pal);case'entrance':return S_entrance(u);
 case'board':return S_board(u,sh.items||[],sh.strings,sh.stamp,sh.tags);case'card':return S_card(u,sh.lines||[],sh.bg);default:return `<rect width="1080" height="1920" fill="#0B0B0B"/>`}}
function drawShot(sh,u,t,env){const d=sh.t1-sh.t0, k=E(u,0,d)*0+Math.min(1,u/d);const c0=sh.cam?sh.cam[0]:[0,0,1,0], c1=sh.cam?sh.cam[1]:c0;const ke=1-Math.pow(1-k,2);
 const C=cam(L(c0[0],c1[0],ke),L(c0[1],c1[1],ke),L(c0[2],c1[2],ke),L(c0[3],c1[3],ke));
 let cast='';(sh.cast||[]).forEach((o,i)=>{const oo=Object.assign({},o);if(o.talk)oo.mo=env;if(o.bobAmp)oo.bob=-o.bobAmp*Math.abs(Math.sin(u*6));const bl=((u+i*.7)%3.1)<.12?1:0;if(!oo.blink)oo.blink=bl;if(o.glintAt!=null)oo.glint=Math.max(0,1-Math.abs(u-o.glintAt)*5);
   if(o.enter){const e=E(u,o.enter[2]||0,.4);oo.x=L(o.enter[0],o.x,e);oo.y=L(o.enter[1],o.y,e)}cast+=P(oo,t)});
 const bgBlur=sh.blurBg?` filter="url(#b${sh.blurBg})"`:'';
 const fg=(sh.fgCup?fgCup(u):'')+(sh.fgRose?fgRose(u):'')+(sh.fgTrauma?fgTrauma(u):'');
 const ov=sh.cctv?cctvOverlay(u,sh.cctv):'';
 const bubbles=(sh.bubbles||[]).map(([x,y,txt,t0,col])=>{if(u<t0)return'';const e=E(u,t0,.15);const w=txt.length*30+60;return `<g transform="translate(${x},${y}) scale(${.6+.4*e})" opacity="${e}"><rect x="${-w/2}" y="-70" width="${w}" height="110" rx="55" fill="${col||'#fff'}"/><path d="M-20 38 L-40 90 L20 38Z" fill="${col||'#fff'}"/><text x="0" y="8" text-anchor="middle" font-family="Mukta" font-weight="800" font-size="56" fill="#111">${txt}</text></g>`}).join('');
 return `<svg viewBox="0 0 1080 1920" width="1080" height="1920">${DEFS}<g transform="${C}"><g${bgBlur}>${setSvg(sh,u,t)}</g>${cast}${bubbles}${fg}</g>${ov}</svg>`}
// extras
function fgCup(u){return `<g transform="translate(780 1260)"><path d="M-70 -60 h140 l-18 120 h-104z" fill="#f4efe6" stroke="#c9b89a" stroke-width="6"/><path d="M70 -30 q45 0 38 40 q-6 30 -44 22" fill="none" stroke="#f4efe6" stroke-width="14"/><ellipse cx="0" cy="-60" rx="70" ry="14" fill="#8d5a2b"/>${[-30,10].map(x=>`<path d="M${x} -80 q14 -40 0 -80" stroke="#fff" stroke-width="7" fill="none" opacity="${.35+.25*Math.sin(u*4+x)}"/>`).join('')}<circle cx="-92" cy="0" r="34" fill="${SK}"/><circle cx="92" cy="10" r="34" fill="${SK}"/></g>`}
function fgRose(u){const k=E(u,.2,.6);return `<g transform="translate(${L(480,600,k)} 1000) rotate(-20)"><path d="M0 0 V180" stroke="#2e7d32" stroke-width="10"/><path d="M0 90 q40 -20 50 10 q-30 10 -50 -10z" fill="#43a047"/><circle r="38" fill="#d81b60"/><path d="M-20 -6 q20 -30 40 0 q-20 20 -40 0z" fill="#ad1457"/></g>`}
function fgTrauma(u){let s='';for(let i=0;i<7;i++){const a=i*0.9+u*.6;s+=`<path d="M${540+Math.cos(a)*420} ${1000+Math.sin(a)*520} q${40*Math.sin(u*3+i)} -60 ${-80} -${120}" stroke="#d0312d" stroke-width="5" fill="none" opacity=".5"/>`}
 return s+`<g opacity=".85"><ellipse cx="300" cy="700" rx="120" ry="200" fill="#000" opacity=".7" filter="url(#b20)"/><ellipse cx="800" cy="760" rx="110" ry="190" fill="#000" opacity=".7" filter="url(#b20)"/></g><text x="540" y="560" text-anchor="middle" font-family="Special Elite" font-size="54" fill="#d0312d" opacity="${.5+.5*Math.sin(u*6)}">childhood</text>`}
