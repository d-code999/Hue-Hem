// node cover.js out.jpg   the pink-shirt moment, title in the middle 3:4 crop
const {chromium}=require('playwright'),fs=require('fs');const H=__dirname;(async()=>{
const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});
await p.goto('file://'+H+'/film.html');await p.evaluate(([t,v,s])=>init(t,v,s),[JSON.parse(fs.readFileSync(H+'/../audio/timing.json')),JSON.parse(fs.readFileSync(H+'/visemes.json')).mouthCues,JSON.parse(fs.readFileSync(H+'/scream.json'))]);
await p.evaluate(async()=>{render(1);await document.fonts.ready;const t=50;
 $('mid').innerHTML=room(0,0)+rays(0,'#F4A3BC',.28,560,1100);
 $('fg').innerHTML=tia(t,{who:BRO,u:'b',x:430,y:775,w:620,mute:1,seed:2.3,turn:-.3,red:.55,key:[[0,'shocked']],gk:[[0,[96,540],[504,540],0]]})
 +tia(t,{x:-10,y:810,w:560,mute:1,turn:.35,key:[[0,'embarrassed']],gk:[[0,[176,640],[424,640],0]],hold:shirt(300,810,1.15,PINK,{crease:'#D9708F'})})
 +btxt('It ruined<br>the laundry.',0,300,190,IV,'width:1080px;text-align:center;line-height:.92')
 +btxt('Then everyone wanted one.',0,676,88,GO,'width:1080px;text-align:center')});
await p.waitForTimeout(300);await p.screenshot({path:process.argv[2],type:'jpeg',quality:93});await br.close()})()
