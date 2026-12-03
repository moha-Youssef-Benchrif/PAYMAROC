// Captures du site pour le guide visuel. Usage : SITE=file:///…/index.html OUT=/tmp/pdf_en/s node capture.js
const { chromium } = require('playwright'); const fs = require('fs');
const SITE = process.env.SITE || 'file:///home/user/PROJET1/index.html', OUT = process.env.OUT || '/tmp/pdf/s';
fs.mkdirSync(OUT, { recursive: true });
const R = (fr, en) => new RegExp('^(' + fr + '|' + en + ')$');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1360, height: 900 }, deviceScaleFactor: 2 });
  const go = async v => { await p.goto(SITE + '#/' + v); await p.waitForTimeout(400); };
  const views = ['dash', 'cadrage', 'registre', 'carto', 'acteurs', 'gouv', 'coso', 'incidents', 'recos', 'transparence', 'entrainement', 'excel', 'rapport', 'note', 'soutenance', 'grille', 'qualite'];
  for (const v of views) {
    await go(v);
    if (v === 'recos') { await p.getByText(R('Toutes', 'All')).first().click().catch(() => {}); await p.waitForTimeout(300); }
    if (v === 'transparence') { await p.getByText(/Activer le mode transparence|Turn on transparency mode/).first().click().catch(() => {}); await p.waitForTimeout(300); }
    await p.screenshot({ path: `${OUT}/${v}_full.png`, fullPage: true });
    const els = await p.$$('main .card, main .hero, main table, main h1'); let i = 0;
    for (const e of els) { const bb = await e.boundingBox(); if (!bb || bb.height < 120 || bb.width < 500) continue; await e.screenshot({ path: `${OUT}/${v}_${i}.png` }); i++; }
  }
  await go('gouv'); await p.getByText(R('Cible', 'Target')).first().click(); await p.waitForTimeout(400);
  await (await p.$$('main .card'))[0].screenshot({ path: `${OUT}/gouv_cible.png` });
  await go('incidents'); const sel = await p.$$('main select'); const vals = [3, 2, 2, 3];
  for (let i = 0; i < Math.min(4, sel.length); i++) { const n = await sel[i].evaluate(s => s.options.length); await sel[i].selectOption({ index: Math.min(vals[i], n - 1) }); }
  await p.waitForTimeout(300);
  for (const c of await p.$$('main .card')) { const t = await c.evaluate(x => x.textContent); if (/^(Simulateur de classification|Classification simulator)/.test(t)) await c.screenshot({ path: `${OUT}/inc_sim_c1.png` }); }
  await go('entrainement'); await p.getByText(R('Jury simulé', 'Mock jury')).first().click().catch(() => {}); await p.waitForTimeout(400);
  await p.screenshot({ path: `${OUT}/entr_jury.png` });
  await go('dash'); await p.screenshot({ path: `${OUT}/app_view.png`, clip: { x: 0, y: 0, width: 1360, height: 900 } });
  await b.close();
})();
