// node topdf.js in.html out.pdf [png_prefix]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [, , inp, out, pngp] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(inp), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
