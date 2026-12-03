// Extrait les données de la présentation (SLIDES, W3, classement) et les images des figures pour make_pptx.py
const { chromium } = require('playwright'); const fs = require('fs');
const out = process.argv[2] || '/tmp/pptx_build'; fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1400, height: 900 }, deviceScaleFactor: 2, colorScheme: 'light' });
  const p = await ctx.newPage(); await p.goto((process.env.SITE || 'file:///home/user/PROJET1/index.html') + '#/soutenance'); await p.waitForSelector('#open-deck');
  const info = await p.evaluate(() => ({ slides: SLIDES.map(s => ({ t: s.t, who: s.who, sec: s.sec, notes: s.notes })), w3: W3().map(w => ({ ...w, rc: D.recos.find(r => r.id === w.rc) })),
    lev: Object.fromEntries(recoLeverage().map(x => [x.rc.id, x.d])), plan: planSummary(), planCore: planSummary(['REC1', 'REC3', 'REC4', 'REC6']), xl: { sheets: PM_XL.sheets.length, ctlOk: PM_XL.sheets.find(s => s.name === 'Contrôles' || s.name === 'Controls').rows.filter(r => r[2] && r[2].v === 'OK').length - 1 },
    ranked: ranked().map(r => ({ id: r.id, titre: r.titre, cat: D.cats[r.cat], p: sc(r).p, g: sc(r).g, s: sc(r).s, z: zone(sc(r).s) })), D }));
  fs.writeFileSync(`${out}/info.json`, JSON.stringify(info));
  await p.click('#open-deck');
  const shots = { 5: ['.slide .hm', 'heatmap'], 6: ['.slide svg.dia', 'actors'], 7: ['.slide svg.dia', 'gov'], 9: ['.slide svg[aria-label^="Radar"], .slide svg[aria-label^="Maturity radar"]', 'radar'] };
  for (let i = 1; i <= 12; i++) { const s = shots[i]; if (s) { await p.evaluate(n => deckShow(n), i - 1); await p.waitForTimeout(100); await (await p.$(s[0])).screenshot({ path: `${out}/${s[1]}.png` }); } }
  console.log('ok'); await b.close();
})();
