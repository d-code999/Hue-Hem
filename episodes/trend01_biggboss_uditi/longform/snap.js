const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/long.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
await p.evaluate(a=>setEnv(a),JSON.parse(fs.readFileSync(__dirname+'/env.json')));console.log('shots',await p.evaluate(()=>SH.length));
const ts=process.argv.slice(2);for(const t of ts){await p.evaluate(t=>render(+t),t);await p.locator('#stage').screenshot({path:__dirname+`/s_${t}.jpg`,type:'jpeg',quality:70});}
await b.close()})();
