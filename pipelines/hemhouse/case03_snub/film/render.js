// node render.js <mode> ...   stills t1,t2,.. dir | part k n dir fps
const {chromium}=require('playwright'),fs=require('fs');const H=__dirname;(async()=>{const[m,a,b,c,f]=process.argv.slice(2);
const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});
await p.goto('file://'+H+'/film.html');await p.evaluate(([t,v,s])=>init(t,v,s),[JSON.parse(fs.readFileSync(H+'/../audio/timing.json')),JSON.parse(fs.readFileSync(H+'/visemes.json')).mouthCues,JSON.parse(fs.readFileSync(H+'/scream.json'))]);
await p.evaluate(async()=>{for(const c of C.slice(0,-1))render(c+.5);await document.fonts.ready;await Promise.all([...document.fonts].map(f=>f.load()));await Promise.all(['shop_pexels_135620.jpg','hermes_pexels_38980067.jpg','bag.png'].map(u=>{const i=new Image();i.src='../img/'+u;return i.decode()}))});await p.waitForTimeout(400);
const cdp=await p.context().newCDPSession(p);const shot=async(t,o)=>{await p.evaluate(t=>render(t),t);const r=await cdp.send('Page.captureScreenshot',{format:'jpeg',quality:93,optimizeForSpeed:true});fs.writeFileSync(o,Buffer.from(r.data,'base64'))};
if(m=='stills'){for(const t of a.split(','))await shot(+t,`${b}/s_${(+t).toFixed(2).padStart(5,'0')}.jpg`)}
else{const k=+a,n=+b,fps=+f,D=await p.evaluate(()=>END),N=Math.round(D*fps),i0=Math.floor(N*k/n),i1=Math.floor(N*(k+1)/n);for(let i=i0;i<i1;i++)await shot(i/fps,`${c}/f_${String(i).padStart(5,'0')}.jpg`);console.log(k,i1-i0,'frames of',N)}
await br.close()})()
