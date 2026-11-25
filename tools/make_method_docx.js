// Prépare le HTML du rapport méthodologique pour Word : figures SVG -> PNG, sommaire sans numéros de page.
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  fs.mkdirSync('/tmp/mdoc', { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2, viewport: { width: 760, height: 1000 } });
  await p.goto('file:///tmp/method_report/pass2.html'); await p.waitForTimeout(300);
  const svgs = await p.$$('svg.fig-svg');
  for (let i = 0; i < svgs.length; i++) { await svgs[i].screenshot({ path: `/tmp/mdoc/fig${i}.png` }); }
  const b64 = svgs.map((_, i) => fs.readFileSync(`/tmp/mdoc/fig${i}.png`).toString('base64'));
  await p.evaluate((b64) => {
    document.querySelectorAll('svg.fig-svg').forEach((s, i) => { const im = document.createElement('img'); im.src = 'data:image/png;base64,' + b64[i]; im.setAttribute('width', s.classList.contains('sq') ? 330 : 620); s.replaceWith(im); });
    document.querySelectorAll('.toc .pg').forEach(e => e.remove());
    document.querySelectorAll('.cover .bar').forEach(e => e.remove());
  }, b64);
  fs.writeFileSync('/tmp/mdoc/src.html', await p.content());
  console.log('figures', svgs.length); await b.close();
})();
