const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(const t of process.argv.slice(2)){await p.evaluate(t=>render(+t),t);await p.locator('#stage').screenshot({path:__dirname+`/f_${t}.jpg`,type:'jpeg',quality:80});}
await b.close()})();
