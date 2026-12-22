// node render.js <mode> ...   stills t1,t2,.. dir | part k n dir fps
const {chromium}=require('playwright'),fs=require('fs');const H=__dirname;(async()=>{const[m,a,b,c,f]=process.argv.slice(2);
const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});
await p.goto('file://'+H+'/film.html');await p.evaluate(([t,v])=>init(t,v),[JSON.parse(fs.readFileSync(H+'/../audio/timing.json')),JSON.parse(fs.readFileSync(H+'/visemes.json')).mouthCues]);
await p.evaluate(async()=>{render(0);render(C[5]+1.5);await document.fonts.ready;await Promise.all([...document.fonts].map(f=>f.load()));await Promise.all([...document.images].map(i=>i.decode()))});await p.waitForTimeout(400);
const cdp=await p.context().newCDPSession(p);const shot=async(t,o)=>{await p.evaluate(t=>render(t),t);const r=await cdp.send('Page.captureScreenshot',{format:'jpeg',quality:93,optimizeForSpeed:true});fs.writeFileSync(o,Buffer.from(r.data,'base64'))};
if(m=='stills'){for(const t of a.split(','))await shot(+t,`${b}/s_${(+t).toFixed(2).padStart(5,'0')}.jpg`)}
else{const k=+a,n=+b,fps=+f,D=await p.evaluate(()=>END),N=Math.round(D*fps),i0=Math.floor(N*k/n),i1=Math.floor(N*(k+1)/n);for(let i=i0;i<i1;i++)await shot(i/fps,`${c}/f_${String(i).padStart(5,'0')}.jpg`);console.log(k,i1-i0,'frames of',N)}
await br.close()})()
