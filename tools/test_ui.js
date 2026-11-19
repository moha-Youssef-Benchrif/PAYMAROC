const { chromium } = require('playwright'); const errs = []; const ok = (c, m) => { if (!c) errs.push('FAIL ' + m); };
(async () => {
  const b = await chromium.launch(); const url = process.argv[2] || 'file:///home/user/PROJET1/index.html', hs = process.argv[3] || '#/';
  const p = await b.newPage({ viewport: { width: 1360, height: 900 } }); p.on('pageerror', e => errs.push('PAGEERROR ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push('CONSOLE ' + m.text()); });
  await p.goto(url + hs + 'dash'); await p.waitForTimeout(900);
  ok(await p.locator('.hero').count() === 1, 'hero'); ok(await p.locator('.hero-brand .logo-mark').count() === 1, 'logo accueil'); ok((await p.textContent('.hero-brand .wm')).replace(/\s/g, '') === 'PayMaroc', 'nom accueil'); ok(await p.locator('.thread a').count() === 5, 'thread');
  ok(await p.locator('.ins li').count() === 4, 'insights'); const levs = await p.$$eval('.bar.lev .score', e => e.map(x => x.textContent).join(','));
  ok(levs.split(',').map(Number).sort((a, c) => a - c).join() === [8, 10, 12, 5, 8, 7, 7].sort((a, c) => a - c).join(), 'levier = Excel ' + levs);
  // triangle drag
  const box = await p.locator('#tri').boundingBox(); await p.mouse.move(box.x + box.width * .5, box.y + box.height * .5); await p.mouse.down(); await p.mouse.move(box.x + box.width * .12, box.y + box.height * .82, { steps: 6 }); await p.mouse.up();
  ok((await p.textContent('#tri-txt')).includes('Appétence'), 'triangle output'); const near = await p.textContent('#tri-txt'); ok(near.includes('Vitesse'), 'triangle weights');
  await p.mouse.move(box.x + box.width * .86, box.y + box.height * .85); await p.mouse.down(); await p.mouse.up(); ok((await p.textContent('#tri-txt')).includes('contrôles'), 'triangle near B');
  // cross highlight
  await p.hover('.bar[data-risk="R04"]'); ok(await p.locator('body.hlon').count() === 1, 'hl on'); ok(await p.locator('.hl').count() >= 2, 'hl multiple');
  await p.mouse.move(5, 5);
  await p.screenshot({ path: '/tmp/shots/u_dash.png' });
  // excel page
  await p.goto(url + hs + 'excel'); await p.waitForSelector('.sheet-tab', { timeout: 20000 }); await p.waitForTimeout(200);
  ok(await p.locator('.sheet-tab').count() === 15, '15 sheet tabs'); ok(await p.locator('.xl-wrap table.xl').count() === 1, 'sheet table');
  const cons = await p.$$eval('table.xl2 tr b', e => e.map(x => x.textContent)); ok(cons.length === 6 && cons.every(x => x.includes('identique')), 'consistency: ' + cons.join('|'));
  await p.click('[data-xs="Registre"]'); await p.waitForSelector('.xl-in'); await p.fill('[data-xl="R04:p"]', '2'); await p.dispatchEvent('[data-xl="R04:p"]', 'change'); await p.waitForTimeout(150);
  ok((await p.textContent('#ovflag')).includes('modifiées'), 'override flag'); ok((await p.textContent('.card .tw tbody tr:nth-child(1)')).length > 0, 'registre live');
  await p.click('#reset-ov'); await p.click('[data-xf="1"]'); await p.waitForTimeout(100); ok(await p.locator('table.xl code').count() > 5, 'formulas visible');
  await p.screenshot({ path: '/tmp/shots/u_excel.png', fullPage: false });
  await p.click('[data-xs="Plan"]'); await p.click('[data-xf="0"]'); await p.screenshot({ path: '/tmp/shots/u_plan.png' });
  await p.click('[data-xs="Synthèse"]'); ok((await p.textContent('.xl-wrap')).includes('Risques élevés'), 'synthese content');
  await p.keyboard.press('?'); ok(await p.locator('#help.on').count() === 1, 'help overlay'); await p.keyboard.press('Escape');
  await p.setViewportSize({ width: 390, height: 800 });
  for (const v of ['dash', 'excel', 'registre']) { await p.goto(url + hs + v); await p.waitForTimeout(300); const w = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(w <= 1, 'mobile overflow ' + v + ' ' + w); }
  await p.goto(url + hs + 'dash'); await p.waitForTimeout(900); await p.screenshot({ path: '/tmp/shots/u_mobile.png', fullPage: false });
  console.log(errs.join('\n') || 'ALL OK'); await b.close();
})();
