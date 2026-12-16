const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1280,height:1196}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/fl.html');await p.waitForFunction(()=>window.READY);
for(const k of ['p_ew','p_em','p_hw','p_hm','p_sw','p_sm','p_rw','p_rm']){const d=await p.evaluate(k=>window.draw(k),k);fs.writeFileSync(`../photos/${k}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
await br.close()})();
