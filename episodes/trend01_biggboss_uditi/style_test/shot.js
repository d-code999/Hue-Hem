const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1});
for(const n of ['real','pup']){await p.goto('file://'+__dirname+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(700);await p.locator('#t').screenshot({path:__dirname+'/thumb_'+n+'.jpg',type:'jpeg',quality:92});}
await b.close()})();
