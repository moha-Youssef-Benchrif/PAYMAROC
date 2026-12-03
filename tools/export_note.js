// Extrait la note de décision rendue (#/note) en blocs JSON pour make_note_docx.py
const { chromium } = require('playwright'); const fs = require('fs');
const out = process.argv[2] || '/tmp/note_build'; fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await (await b.newContext({ colorScheme: 'light', deviceScaleFactor: 4 })).newPage();
  await p.goto((process.env.SITE || 'file:///home/user/PROJET1/index.html') + '#/note'); await p.waitForSelector('#note');
  await (await p.$('#note svg.note-logo')).screenshot({ path: `${out}/note-logo.png`, omitBackground: true });
  const blocks = await p.evaluate(() => {
    const runs = (node, st = {}) => { let r = []; node.childNodes.forEach(c => {
      if (c.nodeType === 3) r.push({ t: c.textContent.replace(/\s+/g, ' '), b: !!st.b, i: !!st.i });
      else if (c.nodeName === 'BR') r.push({ t: '\n' });
      else if (c.nodeType === 1) { const n = c.nodeName; r = r.concat(runs(c, { b: st.b || n === 'B' || n === 'STRONG', i: st.i || n === 'I' || n === 'EM', small: st.small || (c.style && c.style.fontSize && parseFloat(c.style.fontSize) < 9.5) })); } }); return r; };
    const res = [];
    document.querySelector('#note').childNodes.forEach(n => {
      if (n.nodeType !== 1) return; const tag = n.nodeName;
      if (tag === 'DIV' && !n.classList.length) res.push({ k: 'header', logo: true, l: n.children[0].textContent.trim(), r: n.children[1].textContent.trim() });
      else if (tag === 'H2') res.push({ k: 'h2', t: n.textContent.trim() });
      else if (tag === 'P') res.push({ k: 'p', r: runs(n), small: parseFloat(n.style.fontSize) > 0 && parseFloat(n.style.fontSize) < 9 });
      else if (tag === 'TABLE') res.push({ k: 'table', head: [...n.querySelectorAll('thead th')].map(t => t.textContent.trim()), rows: [...n.querySelectorAll('tbody tr')].map(tr => [...tr.children].map(c => runs(c))) });
    }); return res;
  });
  fs.writeFileSync(`${out}/blocks.json`, JSON.stringify(blocks)); console.log(blocks.length, 'blocs'); await b.close();
})();
