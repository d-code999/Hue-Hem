// node render_cover.js cover.html out.jpg
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + require('path').resolve(process.argv[2])); await p.waitForTimeout(400);
  await (await p.$('#c')).screenshot({ path: process.argv[3], type: 'jpeg', quality: 92 }); await b.close(); })();
