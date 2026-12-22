const {chromium}=require('playwright');
(async()=>{const [,,port,tsS,pre]=process.argv;const ts=tsS.split(',').map(Number);const w=1080;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:w,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:${port}/scene.html?w=${w}&hero=1`);await p.waitForFunction(()=>window.READY,{timeout:120000});
for(const t of ts){await p.evaluate(t=>window.render(t),t);await p.screenshot({path:`${pre}_${t}.png`})}
await b.close()})();
