const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [f, h] of [['feed', 1350], ['story', 1920]]) {
    const p = await b.newPage({ viewport: { width: 1080, height: h } });
    await p.goto('file://' + process.cwd() + `/ano-novo.html?f=${f}`);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.screenshot({ path: `rei-do-disfarce-ano-novo-${f}-1080x${h}.png` });
  }
  await b.close();
})();
