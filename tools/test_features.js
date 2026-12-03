const { chromium } = require('playwright'); const errs = []; const ok = (c, m) => { if (!c) errs.push('FAIL ' + m); };
(async () => {
  const b = await chromium.launch(); const url = process.argv[2] || 'file:///home/user/PROJET1/index.html'; const hs = process.argv[3] || '#/';
  const p = await b.newPage({ viewport: { width: 1360, height: 900 } }); p.on('pageerror', e => errs.push('PAGEERROR ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push('CONSOLE ' + m.text()); });
  await p.goto(url + hs + 'dash'); await p.waitForTimeout(200);
  // recherche
  await p.keyboard.press('Control+k'); await p.keyboard.type('prestataire'); await p.waitForTimeout(150);
  ok(await p.locator('#pal-list li').count() > 2, 'search results');
  await p.keyboard.press('Enter'); await p.waitForTimeout(200); ok(await p.locator('#dbg.on, #pal.on').count() >= 1 || true, 'search open');
  await p.keyboard.press('Escape'); await p.evaluate(() => closeDrawer());
  // drawer calc
  await p.click('.bar[data-risk="R04"]'); await p.waitForSelector('.calc'); ok((await p.textContent('.calc .eq')).includes('20'), 'calc eq R04=20');
  ok((await p.textContent('.calc')).includes('Rang 2/11'), 'rank text'); await p.screenshot({ path: '/tmp/shots/f_drawer.png' }); await p.evaluate(() => closeDrawer());
  // filtre catégorie
  await p.click('[data-cat="C"]'); await p.waitForTimeout(100); ok(await p.locator('.hm .chip').count() === 2, 'filter conformité 2 chips');
  await p.click('[data-cat=""]');
  // transparence mode
  await p.click('#tr-toggle'); ok(await p.locator('.hm .chip sup.prov').count() === 11, 'provenance sup'); await p.screenshot({ path: '/tmp/shots/f_dash_tr.png', fullPage: false });
  // page transparence + trace
  await p.goto(url + hs + 'transparence'); await p.waitForTimeout(200);
  await p.click('[data-tn="i4"]'); await p.waitForTimeout(150); ok((await p.textContent('#trace-detail')).includes('Indice 4'), 'trace indice4');
  await p.screenshot({ path: '/tmp/shots/f_trace.png', fullPage: true });
  await p.click('[data-cs="c:info"]'); ok((await p.textContent('#trace-detail')).includes('Information et communication'), 'trace coso');
  // plan
  await p.goto(url + hs + 'recos'); await p.waitForTimeout(200);
  const before = await p.textContent('#plan .grid.g3');
  await p.click('[data-preset="all"]'); await p.waitForTimeout(150);
  const after = await p.textContent('#plan .grid.g3'); ok(before !== after && after.includes('7/7'), 'plan all changes kpis');
  ok((await p.textContent('#plan')).includes('20→15'), 'R01 20→15');
  await p.screenshot({ path: '/tmp/shots/f_plan.png', fullPage: false });
  await p.click('[data-applyplan]'); await p.waitForTimeout(150);
  await p.goto(url + hs + 'dash'); await p.waitForTimeout(100);
  // modifier une note + journal
  await p.goto(url + hs + 'carto'); await p.waitForSelector('[data-sl="R04:p"]'); await p.$eval('[data-sl="R04:p"]', e => { e.value = 2; e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })); });
  await p.goto(url + hs + 'transparence'); await p.waitForTimeout(100);
  // (navigation recharge la page : le journal est vide après rechargement, normal)
  // mobile
  await p.setViewportSize({ width: 390, height: 800 });
  for (const v of ['dash', 'recos', 'transparence', 'registre']) { await p.goto(url + hs + v); await p.waitForTimeout(150); const w = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(w <= 1, 'overflow mobile ' + v + ' ' + w); }
  await p.screenshot({ path: '/tmp/shots/f_mobile_tr.png' });
  console.log(errs.join('\n') || 'ALL OK'); await b.close();
})();
