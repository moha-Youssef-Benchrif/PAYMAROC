// Extrait le rapport rendu (#/rapport) en blocs JSON + images des figures, pour make_docx.py
const { chromium } = require('playwright'); const fs = require('fs');
const out = process.argv[2] || '/tmp/docx_build'; fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1000, height: 900 }, deviceScaleFactor: 2, colorScheme: 'light' });
  const p = await ctx.newPage(); await p.goto((process.env.SITE || 'file:///home/user/PROJET1/index.html') + '#/rapport'); await p.waitForSelector('#report');
  await (await p.$('#report .cover-logo svg')).screenshot({ path: `${out}/cover-logo.png`, omitBackground: true });
  await p.evaluate(() => { document.querySelector('#report .cover-logo').style.display = 'none'; });
  const figs = await p.$$('#report .fig'); let k = 0; const figFile = new Map();
  for (const f of figs) {
    const isTable = await f.$('table'); if (isTable) continue;
    const inner = await f.evaluateHandle(el => el.querySelector(':scope > :not(.cap):not(.src)'));
    const name = `fig${++k}.png`; await inner.asElement().screenshot({ path: `${out}/${name}` });
    await f.evaluate((el, n) => el.dataset.img = n, name);
  }
  const blocks = await p.evaluate(() => {
    const runs = (node, st = {}) => { let r = []; node.childNodes.forEach(c => {
      if (c.nodeType === 3) r.push({ t: c.textContent.replace(/\s+/g, ' '), b: !!st.b, i: !!st.i });
      else if (c.nodeName === 'BR') r.push({ t: '\n' });
      else if (c.nodeName === 'LI') { r.push({ t: '• ' }); r = r.concat(runs(c, st)); r.push({ t: '\n' }); }
      else if (c.nodeType === 1) { const n = c.nodeName; r = r.concat(runs(c, { b: st.b || n === 'B' || n === 'STRONG' || n === 'TH', i: st.i || n === 'I' || n === 'EM' })); } }); return r; };
    const cell = c => runs(c).filter((x, i, a) => !(x.t === '\n' && i === a.length - 1));
    const res = [];
    document.querySelector('#report').childNodes.forEach(n => {
      if (n.nodeType !== 1) return; const tag = n.nodeName;
      if (n.classList.contains('cover')) { res.push({ k: 'cover', logo: true, lines: n.innerText.split('\n').map(s => s.trim()).filter(Boolean) }); return; }
      if (tag === 'H1') res.push({ k: 'h1', t: n.textContent.trim(), pb: n.classList.contains('pb') });
      else if (tag === 'H2') res.push({ k: 'h2', t: n.textContent.trim() });
      else if (tag === 'H3') res.push({ k: 'h3', t: n.textContent.trim() });
      else if (tag === 'P') res.push({ k: 'p', r: runs(n) });
      else if (tag === 'UL') res.push({ k: n.style.listStyle === 'none' ? 'ref' : 'ul', items: [...n.children].map(li => runs(li)) });
      else if (n.classList.contains('fig')) {
        const cap = n.querySelector('.cap')?.textContent.trim(), src = n.querySelector('.src')?.textContent.trim();
        const t = n.querySelector('table');
        if (t) res.push({ k: 'table', cap, src, head: [...t.querySelectorAll('thead th')].map(th => th.textContent.trim()), rows: [...t.querySelectorAll('tbody tr')].map(tr => [...tr.children].map(cell)) });
        else res.push({ k: 'fig', cap, src, img: n.dataset.img });
      }
    }); return res;
  });
  fs.writeFileSync(`${out}/blocks.json`, JSON.stringify(blocks)); console.log(blocks.length, 'blocs', k, 'figures'); await b.close();
})();
