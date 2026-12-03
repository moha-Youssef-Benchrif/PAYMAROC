// Extrait les chaînes (littéraux et morceaux de gabarits) des scripts du site pour la traduction.
const acorn = require(process.env.ACORN || 'acorn'), fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '../..'), files = ['lib', 'views', 'transp', 'ui', 'main', 'report', 'train', 'excelview'];
const out = {};
function walk(n, cb) { if (!n || typeof n.type !== 'string') return; cb(n); for (const k in n) { const v = n[k]; if (Array.isArray(v)) v.forEach(x => x && typeof x.type === 'string' && walk(x, cb)); else if (v && typeof v.type === 'string') walk(v, cb); } }
for (const f of files) {
  const src = fs.readFileSync(`${root}/assets/${f}.js`, 'utf8'); const ast = acorn.parse(src, { ecmaVersion: 2022, locations: false });
  const set = new Set();
  walk(ast, n => {
    if (n.type === 'Literal' && typeof n.value === 'string') set.add(n.value);
    if (n.type === 'TemplateElement' && n.value.cooked) set.add(n.value.cooked);
  });
  out[f] = [...set].filter(s => /[A-Za-zÀ-ÿ]{2,}/.test(s));
}
fs.writeFileSync(process.argv[2] || '/tmp/strings.json', JSON.stringify(out, null, 1));
for (const f in out) console.log(f, out[f].length);
