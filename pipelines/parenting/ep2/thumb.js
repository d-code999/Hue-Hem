const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const l of ['hi','en'])for(const v of ['a','b']){await p.goto(`http://localhost:8773/thumb.html?v=${v}&l=${l}&img=${v==='a'?'snap_10.png':'snap_58.png'}`);await p.waitForFunction(()=>window.OK);await p.waitForTimeout(300);
await p.screenshot({path:`../Ep02_Thumb_${l==='hi'?'Hindi':'English'}_${v.toUpperCase()}.jpg`,type:'jpeg',quality:92})}await b.close()})();
