// Uso: node render.js pdf entrada.html saida.pdf
//      node render.js png entrada.html saida.png largura altura [seletor]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [mode, inp, out, w, h, sel] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: +w || 1200, height: +h || 800 }, deviceScaleFactor: mode === 'png' ? 2 : 1 });
  await page.goto('file://' + path.resolve(inp), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  if (mode === 'pdf') await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  else if (sel) await page.locator(sel).first().screenshot({ path: out });
  else await page.screenshot({ path: out, fullPage: !(+h) });
  await browser.close();
})();
