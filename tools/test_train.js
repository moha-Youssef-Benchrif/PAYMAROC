const { chromium } = require('playwright'); const errs = []; const ok = (c, m) => { if (!c) errs.push('FAIL ' + m); };
(async () => {
  const b = await chromium.launch(); const url = process.argv[2] || 'file:///home/user/PROJET1/index.html', hs = process.argv[3] || '#/';
  const p = await b.newPage({ viewport: { width: 1360, height: 900 } }); p.on('pageerror', e => errs.push('PAGEERROR ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push('CONSOLE ' + m.text()); });
  await p.goto(url + hs + 'entrainement'); await p.waitForTimeout(250);
  const deck = await p.evaluate(() => buildDeck().length); ok(deck > 50, 'deck size ' + deck);
  ok(await p.locator('.fc .q').count() === 1, 'card shown');
  await p.keyboard.press('Space'); await p.waitForTimeout(100); ok(await p.locator('.fc .a').count() === 1, 'reveal with space');
  await p.keyboard.press('3'); await p.waitForTimeout(100); ok(await p.locator('.fc .a').count() === 0, 'next card after rate');
  const s1 = await p.evaluate(() => trStats(MEMBERS[0]).seen); ok(s1 === 1, 'stats seen=1 got ' + s1);
  await p.click('[data-reveal]'); await p.click('[data-rate="non"]');
  const s2 = await p.evaluate(() => trStats(MEMBERS[0]).seen); ok(s2 >= 2, 'seen>=2');
  await p.click('[data-tm="1"]'); const s3 = await p.evaluate(() => trStats(MEMBERS[1]).seen); ok(s3 === 0, 'member 2 separate');
  await p.click('[data-tcat="COSO"]'); ok((await p.textContent('.fc .small')).includes('COSO'), 'filter COSO');
  await p.click('[data-tmode="jury"]'); await p.click('[data-jstart]'); await p.waitForSelector('#jt'); ok((await p.textContent('#jt')).startsWith('07:') || (await p.textContent('#jt')).startsWith('08:'), 'jury timer');
  await p.click('[data-reveal]'); await p.click('[data-rate="oui"]'); await p.click('[data-jend]'); ok((await p.textContent('.card h3')).includes('Bilan'), 'jury summary');
  await p.screenshot({ path: '/tmp/shots/t_jury.png' });
  await p.click('[data-tmode="cards"]'); await p.screenshot({ path: '/tmp/shots/t_cards.png' });
  await p.goto(url + hs + 'grille'); await p.waitForTimeout(250);
  ok(await p.locator('.card h3').count() >= 8, 'grille cards'); ok(!(await p.textContent('#view')).includes('À corriger'), 'no failing auto check');
  await p.selectOption('[data-sa="notions"]', '2'); await p.check('[data-chk="dfd"]');
  await p.goto(url + hs + 'grille'); await p.waitForTimeout(150); ok(await p.locator('[data-chk="dfd"]:checked').count() === 1, 'manual checkbox persisted');
  await p.screenshot({ path: '/tmp/shots/t_grille.png', fullPage: true });
  await p.keyboard.press('Control+k'); await p.keyboard.type('grille'); await p.waitForTimeout(100); ok(await p.locator('#pal-list li').count() >= 1, 'search finds grille');
  await p.keyboard.press('Escape');
  await p.setViewportSize({ width: 390, height: 800 });
  for (const v of ['entrainement', 'grille']) { await p.goto(url + hs + v); await p.waitForTimeout(150); const w = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(w <= 1, 'mobile overflow ' + v + ' ' + w); }
  console.log(errs.join('\n') || 'ALL OK'); await b.close();
})();
