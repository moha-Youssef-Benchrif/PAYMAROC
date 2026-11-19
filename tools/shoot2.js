const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const errs = [];
  const p = await b.newPage({ viewport: { width: 1360, height: 900 } });
  p.on('pageerror', e => errs.push(e.message));
  await p.goto('file:///home/user/PROJET1/index.html#/gouv'); await p.click('[data-gv="target"]'); await p.waitForTimeout(200);
  await p.locator('.dia').screenshot({ path: '/tmp/shots/gov_target.png' });
  await p.click('[data-gv="now"]'); await p.locator('.dia').screenshot({ path: '/tmp/shots/gov_now.png' });
  // report PDF
  await p.goto('file:///home/user/PROJET1/index.html#/rapport'); await p.waitForTimeout(300);
  await p.pdf({ path: '/tmp/shots/report.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  await p.goto('file:///home/user/PROJET1/index.html#/note'); await p.waitForTimeout(300);
  await p.evaluate(() => document.body.classList.add('print-note'));
  await p.pdf({ path: '/tmp/shots/note.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  // deck
  await p.goto('file:///home/user/PROJET1/index.html#/soutenance'); await p.click('#open-deck');
  for (let i = 0; i < 12; i++) { await p.waitForTimeout(120); await p.screenshot({ path: `/tmp/shots/slide${i + 1}.png` }); await p.keyboard.press('ArrowRight'); }
  console.log(errs.join('\n') || 'no errors'); await b.close();
})();
