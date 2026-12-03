const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const errs = [];
  const p = await b.newPage({ viewport: { width: 1360, height: 900 } });
  p.on('pageerror', e => errs.push('PAGEERROR ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push('CONSOLE ' + m.text()); });
  const out = process.argv[2] || '/tmp/shots';
  require('fs').mkdirSync(out, { recursive: true });
  for (const v of ['dash', 'cadrage', 'registre', 'carto', 'acteurs', 'gouv', 'coso', 'incidents', 'recos', 'soutenance', 'qualite']) {
    await p.goto('file:///home/user/PROJET1/index.html#/' + v); await p.waitForTimeout(250);
    await p.screenshot({ path: `${out}/${v}.png`, fullPage: true });
  }
  console.log(errs.length ? errs.join('\n') : 'no errors');
  await b.close();
})();
