const {chromium}=require('playwright');
(async()=>{const ts=process.argv[2].split(',').map(Number);const w=+(process.argv[3]||960);const lang=process.argv[4]||'hi';const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:w,height:Math.round(w*9/16)}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('C',m.text())});
await p.goto(`http://localhost:8773/scene.html?w=${w}&lang=${lang}`);await p.waitForFunction(()=>window.READY,{timeout:120000});
for(const t of ts){await p.evaluate(t=>window.render(t),t);await p.screenshot({path:`snap_${t}.png`})}await b.close()})();
