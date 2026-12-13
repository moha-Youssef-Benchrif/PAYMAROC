// Capture les écrans FR de l'interface du site (docs/) pour les livrables Word/PowerPoint.
// Usage : BASE=http://localhost:8765/PAYMAROC/ OUT=tools/interface_shots node tools/capture_interface.js
const { chromium } = require('playwright');
const fs = require('fs');
const BASE = process.env.BASE || 'http://localhost:8765/PAYMAROC/';
const OUT = process.env.OUT || 'tools/interface_shots';
const VIEWS = [['dash', '1_tableau_de_bord'], ['registre', '2_registre'], ['carto', '3_cartographie'], ['recos', '4_recommandations']];
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1440, height: 860 }, deviceScaleFactor: 1.5, colorScheme: 'light', reducedMotion: 'reduce', locale: 'fr-FR' });
  const p = await c.newPage();
  for (const [v, name] of VIEWS) {
    await p.goto(BASE + '#/' + v); await p.waitForTimeout(1500);
    await p.evaluate(() => window.scrollTo(0, 0));
    await p.screenshot({ path: `${OUT}/${name}.png` });
    console.log('ok', name);
  }
  await b.close();
})();
