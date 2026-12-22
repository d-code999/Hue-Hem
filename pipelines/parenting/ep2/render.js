const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,lang,a,b]=process.argv;const dir=`fr_${lang}`;fs.mkdirSync(dir,{recursive:true});const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await br.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:8773/scene.html?w=1920&lang=${lang}`);await p.waitForFunction(()=>window.READY,{timeout:120000});
for(let i=+a;i<+b;i++){const f=`${dir}/${String(i).padStart(5,'0')}.jpg`;if(fs.existsSync(f))continue;await p.evaluate(t=>window.render(t),i/30);await p.screenshot({path:f,type:'jpeg',quality:94})}await br.close();console.log('done',lang,a,b)})();
