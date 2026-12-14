// Tira prints de página inteira do site no celular e no desktop.
// Uso: node prints.mjs caminho/index.html [pasta-de-saida]
// Saída padrão: <pasta do index>/prints/celular.png, desktop.png e dobra-celular.png
import { createRequire } from 'node:module';
import path from 'node:path';
import fs from 'node:fs';
import { pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); }
catch { ({ chromium } = await import('playwright')); }

const arquivo = process.argv[2];
if (!arquivo) { console.error('Uso: node prints.mjs caminho/index.html [saida]'); process.exit(2); }
const abs = path.resolve(arquivo);
const saida = path.resolve(process.argv[3] || path.join(path.dirname(abs), 'prints'));
fs.mkdirSync(saida, { recursive: true });

const browser = await chromium.launch();
const alvos = [
  { nome: 'celular', viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true },
  { nome: 'desktop', viewport: { width: 1440, height: 900 } },
];
const erros = [];
for (const a of alvos) {
  const ctx = await browser.newContext({ viewport: a.viewport, isMobile: a.isMobile, hasTouch: a.hasTouch, deviceScaleFactor: 1, reducedMotion: 'reduce' });
  const page = await ctx.newPage();
  page.on('pageerror', e => erros.push(`[${a.nome}] ${e.message}`));
  page.on('console', m => m.type() === 'error' && erros.push(`[${a.nome}] console: ${m.text()}`));
  await page.goto(pathToFileURL(abs).href, { waitUntil: 'networkidle' }).catch(() => {});
  await page.waitForTimeout(400);
  if (a.nome === 'celular') {
    await page.screenshot({ path: path.join(saida, 'dobra-celular.png') });
    const larg = await page.evaluate(() => document.documentElement.scrollWidth);
    if (larg > a.viewport.width + 1) erros.push(`[celular] rolagem horizontal: conteúdo com ${larg}px em tela de ${a.viewport.width}px`);
    const cta = await page.evaluate(() => {
      const el = document.querySelector('.btn, a[href*="wa.me"], a[href*="kiwify"], button');
      if (!el) return null; const r = el.getBoundingClientRect(); return r.top + r.height <= innerHeight;
    });
    if (cta === false) erros.push('[celular] o primeiro botão de ação não aparece sem rolar (primeira dobra).');
  }
  await page.screenshot({ path: path.join(saida, `${a.nome}.png`), fullPage: true });
  await ctx.close();
}
await browser.close();
console.log(`Prints em ${saida}: celular.png, dobra-celular.png, desktop.png`);
if (erros.length) { console.log('\nProblemas encontrados:'); erros.forEach(e => console.log(' - ' + e)); }
