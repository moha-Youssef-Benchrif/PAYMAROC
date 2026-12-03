// Liste les fragments français encore non traduits (après build_en.js) pour compléter le dictionnaire.
const acorn = require(process.env.ACORN || 'acorn'), fs = require('fs'), path = require('path'), { transformChunk } = require('./lib.js');
const root = path.resolve(__dirname, '../..'), files = ['lib', 'views', 'transp', 'ui', 'main', 'report', 'train', 'excelview'];
const ui = JSON.parse(fs.readFileSync(`${__dirname}/en_ui.json`, 'utf8')), have = new Set(Object.keys(ui));
const fj = JSON.parse(fs.readFileSync(`${__dirname}/fr_json.json`, 'utf8')); fj.forEach(s => have.add(s));
Object.keys(JSON.parse(fs.readFileSync(`${__dirname}/en_extra.json`, 'utf8'))).forEach(s => have.add(s));
function walk(n, cb) { if (!n || typeof n.type !== 'string') return; cb(n); for (const k in n) { const v = n[k]; if (Array.isArray(v)) v.forEach(x => x && typeof x.type === 'string' && walk(x, cb)); else if (v && typeof v.type === 'string') walk(v, cb); } }
const miss = new Map();
for (const f of files) {
  const ast = acorn.parse(fs.readFileSync(`${root}/assets/${f}.js`, 'utf8'), { ecmaVersion: 2022 });
  const chk = t => { const k = t.trim(); if (k && !have.has(k) && /[A-Za-zÀ-ÿ]{3,}/.test(k)) { if (!miss.has(k)) miss.set(k, new Set()); miss.get(k).add(f); } return t; };
  walk(ast, n => { if (n.type === 'Literal' && typeof n.value === 'string') transformChunk(n.value, chk); if (n.type === 'TemplateElement' && n.value.cooked) transformChunk(n.value.cooked, chk); });
}
const list = [...miss.keys()].filter(k => /[À-ÿ]|\s/.test(k) || /^[A-Z]/.test(k));
fs.writeFileSync('/tmp/missing.json', JSON.stringify(list));
console.log(miss.size, list.length);
