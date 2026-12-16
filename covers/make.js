// usage: node make.js spec.json out.jpg
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const spec=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,(process.argv[4]||'cover.html')));await p.evaluate(()=>document.fonts.ready);
await p.evaluate(o=>window.make(o),spec);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:out,type:'jpeg',quality:95});await b.close()})();
