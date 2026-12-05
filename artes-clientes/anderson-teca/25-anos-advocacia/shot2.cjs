const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [f, h] of [['feed', 1350], ['story', 1920]]) {
    const p = await b.newPage({ viewport: { width: 1080, height: h }, deviceScaleFactor: 1 });
    await p.goto('file://' + process.cwd() + '/arte25b.html?f=' + f);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(600);
    await p.screenshot({ path: `anderson-teca-25-anos-${f}-1080x${h}.png` });
  }
  await b.close();
})();
