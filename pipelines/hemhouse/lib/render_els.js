// usage: node render_els.js page.html outdir  -> each element with [data-out] screenshotted transparent.
// Each element is shown alone at the top of the page, so transformed (skewed, rotated) elements are captured whole.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(300);
  const names = await p.$$eval('[data-out]', els => els.map(e => e.getAttribute('data-out')));
  for (const n of names) {
    await p.evaluate(n => {
      for (const e of document.querySelectorAll('[data-out]')) {
        let w = e; while (w.parentElement && w.parentElement !== document.body) w = w.parentElement;
        w.style.display = e.getAttribute('data-out') === n ? '' : 'none';
      }
      window.scrollTo(0, 0);
    }, n);
    const el = await p.$(`[data-out="${n}"]`);
    await el.screenshot({ path: `${process.argv[3]}/${n}.png`, omitBackground: true });
  }
  await b.close();
})();
