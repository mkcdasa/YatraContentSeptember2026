// node batch_render.js build/batches.html out.png out.pdf
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
(async () => {
  const [,, html, png, pdf] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1132, height: 1700 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(html));
  await p.evaluate(() => document.fonts.ready); await p.evaluate(() => window.__fit); await p.waitForTimeout(300);
  const ov = await p.evaluate(() => { const r=e=>e.getBoundingClientRect(); const bl=document.querySelector('.bl'),pr=document.querySelector('.pr'),h=document.querySelector('.hls'),pl=document.querySelector('.pl');
    return {bl:r(bl).bottom, pr:r(pr).top, hl:r(h).bottom, pl:r(pl).top, plw:r(pl).width, anyw:r(document.querySelector('.any')).width}; });
  console.log(JSON.stringify(ov));
  await p.screenshot({ path: png });
  if (pdf) await p.pdf({ path: pdf, width: '1132px', height: '1700px', printBackground: true, pageRanges: '1' });
  await b.close();
})();
