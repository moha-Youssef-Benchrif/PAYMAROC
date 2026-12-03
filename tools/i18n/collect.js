const acorn = require(process.env.ACORN || 'acorn'), fs = require('fs'), path = require('path'), { transformChunk } = require('./lib.js');
const root = path.resolve(__dirname, '../..'), files = ['lib', 'views', 'transp', 'ui', 'main', 'report', 'train', 'excelview'];
function walk(n, cb) { if (!n || typeof n.type !== 'string') return; cb(n); for (const k in n) { const v = n[k]; if (Array.isArray(v)) v.forEach(x => x && typeof x.type === 'string' && walk(x, cb)); else if (v && typeof v.type === 'string') walk(v, cb); } }
const frags = new Map();
const add = (t, f) => { const k = t.trim(); if (/[A-Za-zÀ-ÿ]{2,}/.test(k)) { if (!frags.has(k)) frags.set(k, new Set()); frags.get(k).add(f); } return t; };
for (const f of files) {
  const src = fs.readFileSync(`${root}/assets/${f}.js`, 'utf8'); const ast = acorn.parse(src, { ecmaVersion: 2022 });
  walk(ast, n => {
    if (n.type === 'Literal' && typeof n.value === 'string') transformChunk(n.value, t => add(t, f));
    if (n.type === 'TemplateElement' && n.value.cooked) transformChunk(n.value.cooked, t => add(t, f));
  });
}
const FR = /[À-ÿ]|\b(le|la|les|des|de|du|un|une|et|est|pour|par|sur|aux?|ce|cette|qui|que|non|oui|ou|avec|sans|dans|vue|risque|risques|acteur|score|niveau|incident)\b/i;
const list = [...frags.keys()].filter(k => FR.test(k) || /^[A-Z][a-zé]+( [a-zé]+)*$/.test(k));
fs.writeFileSync('/tmp/frags.json', JSON.stringify(list, null, 1));
console.log('uniques', frags.size, 'candidats', list.length, 'chars', list.join('').length);
