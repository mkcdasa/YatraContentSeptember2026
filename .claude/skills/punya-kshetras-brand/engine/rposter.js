// Poster HTML -> PNG (2x) + PDF. Usage: node rposter.js poster.html out.png out.pdf [width height]
const { chromium } = require('./pw');
const path = require('path');
(async () => {
  const [,, html, png, pdf, w = '1080', h = '1350'] = process.argv; const W = +w, H = +h;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(html));
  await p.evaluate(() => document.fonts.ready); await p.evaluate(() => window.__fit); await p.waitForTimeout(300);
  await p.screenshot({ path: png });
  await p.addStyleTag({ content: `@page{size:${W}px ${H}px;margin:0} html,body{margin:0}` }); await p.emulateMedia({ media: 'screen' });
  await p.pdf({ path: pdf, width: W + 'px', height: H + 'px', printBackground: true, pageRanges: '1', preferCSSPageSize: true });
  await b.close();
})();
