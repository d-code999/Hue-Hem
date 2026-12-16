const SK='#F4EFE6';
function face(o){ // head centred 0,0 r100
 const bl=o.blink||0, ry=16*(1-bl)+1.5, ey=(o.down?12:0), lx=(o.look||0)*8;
 let m={smile:'M-30 44 Q0 74 30 44',soft:'M-22 50 Q0 60 22 50',flat:'M-20 52 L20 52',open:''}[o.mouth||'smile'];
 let mouth=o.mouth==='open'?`<ellipse cx="0" cy="54" rx="${16+(o.mo||0)*4}" ry="${10+(o.mo||0)*10}" fill="#3a1010"/>`:`<path d="${m}" stroke="#2a1a1a" stroke-width="7" fill="none" stroke-linecap="round"/>`;
 let lids='';
 return `<circle r="100" fill="url(#skin)"/><ellipse cx="-52" cy="30" rx="20" ry="12" fill="#f3a3a3" opacity=".55"/><ellipse cx="52" cy="30" rx="20" ry="12" fill="#f3a3a3" opacity=".55"/>
 <ellipse cx="${-38+lx}" cy="${-8+ey}" rx="11" ry="${ry}" fill="#111"/><ellipse cx="${38+lx}" cy="${-8+ey}" rx="11" ry="${ry}" fill="#111"/>
 <circle cx="${-34+lx}" cy="${-14+ey}" r="3.5" fill="#fff" opacity="${bl>.5?0:1}"/><circle cx="${42+lx}" cy="${-14+ey}" r="3.5" fill="#fff" opacity="${bl>.5?0:1}"/>${lids}${mouth}`;}
function P(o){ // puppet
 const w=o.who; let back='',hair='',body='',extra='';
 if(w==='uditi'){back=`<path d="M70 -60 Q190 40 120 220 Q100 120 60 40Z" fill="#2b1a12"/>`;
  hair=`<path d="M-104 10 Q-110 -110 0 -112 Q110 -110 104 10 Q90 -70 30 -82 Q-50 -66 -104 -6Z" fill="#2b1a12"/><circle cx="-98" cy="30" r="7" fill="#e7b84a"/><circle cx="98" cy="30" r="7" fill="#e7b84a"/>`;
  body=`<path d="M-95 120 Q-120 330 -110 520 H110 Q120 330 95 120 Q0 80 -95 120Z" fill="#F2C230"/><path d="M-40 112 Q0 150 40 112" stroke="#d9a21a" stroke-width="10" fill="none"/>`;}
 if(w==='mom'){hair=`<circle cx="0" cy="-112" r="38" fill="#8f8f8f"/><path d="M-104 0 Q-104 -104 0 -106 Q104 -104 104 0 Q60 -70 0 -72 Q-60 -70 -104 0Z" fill="#9a9a9a"/><circle cx="0" cy="-48" r="7" fill="#d2141e"/>`;
  body=`<path d="M-100 120 Q-130 330 -120 520 H120 Q130 330 100 120 Q0 80 -100 120Z" fill="#7a1f3d"/><path d="M-100 125 Q-10 260 110 470" stroke="#d9a441" stroke-width="34" fill="none" opacity=".9"/>`;}
 if(w==='qazi'){hair=`<path d="M-100 -20 Q-104 -108 0 -110 Q104 -108 100 -20 Q80 -80 0 -84 Q-80 -80 -100 -20Z" fill="#111"/>`;
  extra=`<path d="M-92 20 Q-90 100 0 104 Q90 100 92 20 Q70 70 0 74 Q-70 70 -92 20Z" fill="#1d1d1d" opacity=".92"/><path d="M-26 58 Q0 50 26 58" stroke="#1d1d1d" stroke-width="12" fill="none"/>
  <g fill="none" stroke="#111" stroke-width="7"><rect x="-74" y="-36" width="62" height="50" rx="14"/><rect x="12" y="-36" width="62" height="50" rx="14"/><path d="M-12 -14 h24 M-74 -18 l-26 -6 M74 -18 l26 -6"/></g>
  <path d="M-64 -30 l18 0" stroke="#fff" stroke-width="5" opacity="${o.glint||0}"/><path d="M22 -30 l18 0" stroke="#fff" stroke-width="5" opacity="${o.glint||0}"/>`;
  body=`<path d="M-105 120 Q-130 330 -120 520 H120 Q130 330 105 120 Q0 80 -105 120Z" fill="#161616"/><path d="M-38 112 L0 260 L38 112Z" fill="#eee"/><path d="M-38 112 L-70 300 L-10 200Z M38 112 L70 300 L10 200Z" fill="#262626"/>`;}
 if(w==='fam'){body=`<path d="M-95 120 Q-120 330 -110 520 H110 Q120 330 95 120 Q0 80 -95 120Z" fill="${o.c||'#222'}"/>`;
  return `<g transform="translate(${o.x},${o.y}) scale(${o.s||1}) rotate(${o.r||0})">${body}<circle r="100" fill="${o.c||'#222'}"/></g>`;}
 const arms = o.hug? `<path d="M-95 150 Q-200 250 -40 300" stroke="${o.who==='mom'?'#7a1f3d':'#F2C230'}" stroke-width="44" fill="none" stroke-linecap="round"/>`:'';
 return `<g transform="translate(${o.x},${o.y}) scale(${o.s||1}) rotate(${o.r||0})"><g transform="rotate(${o.tilt||0})">${back}${body}${arms}<g transform="translate(0,${o.bob||0})">${face(o)}${hair}${extra}${o.down?'<path d="M-64 -30 L-24 -44 M64 -30 L24 -44" stroke="#2b1a12" stroke-width="8" stroke-linecap="round"/>':''}</g></g></g>`;}
const DEFS=`<defs><radialGradient id="skin" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#fffdf8"/><stop offset=".7" stop-color="${SK}"/><stop offset="1" stop-color="#d9d0c2"/></radialGradient>
<filter id="b8"><feGaussianBlur stdDeviation="8"/></filter><filter id="b20"><feGaussianBlur stdDeviation="20"/></filter><filter id="b40"><feGaussianBlur stdDeviation="40"/></filter>
<radialGradient id="door" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#fff8e6"/><stop offset="1" stop-color="#ffcf7a"/></radialGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05060f"/><stop offset="1" stop-color="#2a1240"/></linearGradient>
<linearGradient id="beam" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>`;
const E=(t,a,b,d)=>{t=Math.min(1,Math.max(0,(t-a)/d));return b?1-Math.pow(1-t,3):t}; // easeOut
function cam(x,y,s,r){return `translate(540 960) rotate(${r||0}) scale(${s}) translate(${-540+x} ${-960+y})`}
// ---- sets
function livingRoom(p){p=p||0;return `<rect width="1080" height="1920" fill="#2b1838"/>
<g transform="translate(${p*0.4} 0)"><circle cx="260" cy="560" r="300" fill="#c2185b" opacity=".85"/><circle cx="860" cy="480" r="240" fill="#00897b" opacity=".85"/><path d="M-200 1100 Q540 300 1280 1100Z" fill="#e0a526" opacity=".35"/>
<rect x="420" y="250" width="240" height="420" rx="120" fill="#1a0f22" stroke="#e0a526" stroke-width="14"/><circle cx="540" cy="420" r="60" fill="#e0a526" opacity=".9"/></g>
<rect y="1150" width="1080" height="770" fill="#3d2a1f"/><ellipse cx="540" cy="1500" rx="700" ry="200" fill="#5e2b4a"/>
<g transform="translate(${p} 0)"><path d="M-60 1000 Q540 860 1140 1000 L1140 1260 H-60Z" fill="#e8457a"/><path d="M-60 1180 H1140 V1300 H-60Z" fill="#c22e60"/>
<g fill="#2e7d32"><ellipse cx="80" cy="900" rx="60" ry="160"/><ellipse cx="150" cy="940" rx="50" ry="130"/></g><rect x="950" y="700" width="14" height="450" fill="#222"/><circle cx="957" cy="690" r="70" fill="#ffd27a" filter="url(#b20)"/></g>`}
