// usage: node render_els.js page.html outdir  -> each element with [data-out] screenshotted transparent
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(300);
  for (const el of await p.$$('[data-out]')) {
    const n = await el.getAttribute('data-out');
    await el.screenshot({ path: `${process.argv[3]}/${n}.png`, omitBackground: true });
  }
  await b.close();
})();
