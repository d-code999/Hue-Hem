const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const FPS=30,N=Math.round(18.5*FPS);const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-r',''+FPS,'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',__dirname+'/v.mp4']);
for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/FPS);const buf=await p.locator('#stage').screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('frames',N)})();
