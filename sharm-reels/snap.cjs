const { chromium } = require('playwright'); const path=require('path');
(async () => {
  const times = process.argv.slice(2).map(Number);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 720, height: 1280 } });
  await p.goto('file://' + path.resolve('captions.html')); await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  for (const [i, t] of times.entries()) {
    await p.evaluate((t) => { for (const a of document.getAnimations()) { a.pause(); a.currentTime = t; } window.VERA_DRAW && window.VERA_DRAW(); }, t);
    await p.screenshot({ path: `/tmp/claude-0/s/399966684289/scratchpad/s${String(i).padStart(3,'0')}.png` });
  }
  await b.close();
})();
