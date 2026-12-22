const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const [a,b,out]=process.argv.slice(2);(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/long.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);await p.evaluate(x=>setEnv(x),JSON.parse(fs.readFileSync(__dirname+'/env.json')));
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out]);
for(let i=+a;i<+b;i++){await p.evaluate(t=>render(t),i/30);const buf=await p.locator('#stage').screenshot({type:'jpeg',quality:90});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%500==0)console.log(out,i);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();console.log('done',out)})();
