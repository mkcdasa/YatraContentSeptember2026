const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2]));
  const b = await chromium.launch(); const p = await b.newPage();
  for (const j of jobs) {
    await p.setViewportSize({ width: Math.ceil(j.w), height: Math.ceil(j.h) });
    const f = j.out.replace(/\.png$/, '.html'); fs.writeFileSync(f, j.html);
    await p.goto('file://' + f); await p.evaluate(async () => { await document.fonts.ready;
      const f = document.querySelector('[data-fit]'); if (!f) return;
      const row = f.parentElement, kids = [...row.querySelectorAll('[data-fit]')], W = row.clientWidth * 0.9;
      const isRow = getComputedStyle(row).flexDirection === 'row';
      const need = () => isRow ? kids.reduce((a, e) => a + e.getBoundingClientRect().width, 0) + 30 > W : kids.some(e => e.getBoundingClientRect().width > W);
      for (let k = 0; k < 80 && need(); k++) kids.forEach(e => e.style.fontSize = (parseFloat(getComputedStyle(e).fontSize) * 0.97) + 'px'); });
    await p.screenshot({ path: j.out, omitBackground: true });
  }
  await b.close();
})();
