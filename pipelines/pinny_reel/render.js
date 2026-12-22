const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,a,b,w]=process.argv;fs.mkdirSync('fr',{recursive:true});
const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await br.newPage({viewport:{width:+w,height:Math.round(w*16/9)}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:8768/scene.html?w=${w}`);await p.waitForFunction(()=>window.READY,{timeout:120000});
for(let i=+a;i<+b;i++){const fn=`fr/${String(i).padStart(5,'0')}.jpg`;if(fs.existsSync(fn))continue;await p.evaluate(t=>window.render(t),i/30);await p.screenshot({path:fn,type:'jpeg',quality:93});}
await br.close()})();
