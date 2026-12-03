// Génère la version anglaise du site : en/assets/*.js (scripts traduits) et en/assets/data.js (données traduites).
// Usage : ACORN=/chemin/acorn node tools/i18n/build_en.js
const acorn = require(process.env.ACORN || 'acorn'), fs = require('fs'), path = require('path'), { transformChunk } = require('./lib.js');
const root = path.resolve(__dirname, '../..'), out = `${root}/en/assets`;
const FILES = ['lib', 'views', 'transp', 'ui', 'main', 'report', 'train', 'excelview'];
fs.mkdirSync(out, { recursive: true });

// ---------- dictionnaire : fragments d'interface + chaînes des données ----------
const dict = new Map();
const addDict = (k, v, src) => { if (dict.has(k) && dict.get(k) !== v) console.warn('conflit', src, JSON.stringify(k), '|', dict.get(k), '|', v); dict.set(k, v); };
const ui = JSON.parse(fs.readFileSync(`${__dirname}/en_ui.json`, 'utf8'));
for (const k in ui) addDict(k, k.includes('\n') ? ui[k].replace(/\\n/g, '\n') : ui[k], 'ui');
const frJson = JSON.parse(fs.readFileSync(`${__dirname}/fr_json.json`, 'utf8'));
const enJson = {};
for (const f of fs.readdirSync(`${__dirname}/tsv`).sort()) for (const ln of fs.readFileSync(`${__dirname}/tsv/${f}`, 'utf8').split('\n')) {
  const m = ln.match(/^(\d+) \|\|\| (.*)$/); if (m && f.startsWith('0') && +f.slice(0, 2) >= 5) enJson[+m[1]] = m[2];
}
frJson.forEach((s, i) => { if (enJson[i] === undefined) console.warn('JSON non traduit', i, s.slice(0, 60)); else addDict(s, enJson[i], 'json'); });
const extra = JSON.parse(fs.readFileSync(`${__dirname}/en_extra.json`, 'utf8'));
for (const k in extra) addDict(k, extra[k], 'extra');

const tr = (t) => { const m = t.match(/^(\s*)([\s\S]*?)(\s*)$/); return dict.has(m[2]) ? m[1] + dict.get(m[2]) + m[3] : t; };
const trChunk = (s) => transformChunk(s, tr);

function walk(n, cb, parent) { if (!n || typeof n.type !== 'string') return; cb(n, parent); for (const k in n) { const v = n[k]; if (Array.isArray(v)) v.forEach(x => x && typeof x.type === 'string' && walk(x, cb, n)); else if (v && typeof v.type === 'string') walk(v, cb, n); } }
// Dans excelview.js, les libellés du classeur (feuilles, cellules) restent en français : on ne traduit pas les chaînes qui servent à les retrouver.
const LOOKUP = new Set(['xlFind', 'xlCell', 'startsWith', 'includes', 'indexOf', 'find', 'findIndex']);
const isXL = (m) => m && m.type === 'MemberExpression' && m.property && ['v', 'name'].includes(m.property.name);
const isLookup = (p, n) => p && ((p.type === 'BinaryExpression' && /^[!=]==?$/.test(p.operator) && (isXL(p.left) || isXL(p.right))) || (p.type === 'CallExpression' && (LOOKUP.has(p.callee.name) || (p.callee.property && LOOKUP.has(p.callee.property.name)) || (p.callee.name === 'F' && p.arguments[1] === n))));

// ---------- scripts ----------
// Phrases dont la grammaire dépend d'un nombre : réécrites en anglais avant la traduction par fragments
const OVERRIDES = {
  ui: [["<b>Après le plan complet, ${still.length} risque${still.length > 1 ? 's' : ''} reste${still.length > 1 ? 'nt' : ''} élevé${still.length > 1 ? 's' : ''} :</b>", "<b>After the full plan, ${still.length} risk${still.length > 1 ? 's remain' : ' remains'} high:</b>"]]
};
// typographie anglaise : pas d'espace avant % : ;
const fixPunct = (t) => t.replace(/(\d) %/g, '$1%').replace(/^ %/, '%').replace(/^ ([:;])/, '$1').replace(/(<\/\w+>|\)) ([:;])/g, '$1$2');
let total = 0;
for (const f of FILES) {
  let src = fs.readFileSync(`${root}/assets/${f}.js`, 'utf8'); for (const [a, b] of (OVERRIDES[f] || [])) { if (!src.includes(a)) throw new Error('override introuvable : ' + a.slice(0, 50)); src = src.split(a).join(b); }
  const ast = acorn.parse(src, { ecmaVersion: 2022 }), edits = [];
  walk(ast, (n, par) => {
    if (n.type === 'Literal' && typeof n.value === 'string') {
      if ((f === 'excelview' || f === 'report') && isLookup(par, n)) return;
      const nv = fixPunct(trChunk(n.value)); if (nv !== n.value) edits.push([n.start, n.end, JSON.stringify(nv)]);
    } else if (n.type === 'TemplateElement' && n.value.cooked) {
      const nv = fixPunct(trChunk(n.value.cooked)); if (nv !== n.value.cooked) edits.push([n.start, n.end, nv.replace(/\\/g, '\\\\').replace(/`/g, '\\`').replace(/\$\{/g, '\\${')]);
    }
  });
  edits.sort((a, b) => b[0] - a[0]); let s = src; for (const [a, b, t] of edits) s = s.slice(0, a) + t + s.slice(b); total += edits.length;
  // formats numériques : virgule décimale → point
  s = s.split(".replace('.', ',')").join('');
  s = s.split('href="downloads/').join('href="../downloads/');   // les livrables téléchargeables sont à la racine du site
  // sélecteur de langue : le lien devient « FR » et pointe vers le site français
  s = s.split('href="en/" lang="en" hreflang="en" title="Read this site in English">EN<').join('href="../" lang="fr" hreflang="fr" title="Lire ce site en français">FR<');
  fs.writeFileSync(`${out}/${f}.js`, s);
}
console.log('scripts traduits :', total, 'remplacements');

// ---------- données ----------
const D = JSON.parse(fs.readFileSync(`${root}/assets/data.js`, 'utf8').replace(/^[\s\S]*?window\.PM = /, '').replace(/;\s*$/, ''));
let nd = 0;
const tj = (o) => { if (typeof o === 'string') { const v = dict.has(o.trim()) ? tr(o) : o; if (v !== o) nd++; return v; } if (Array.isArray(o)) return o.map(tj); if (o && typeof o === 'object') { const r = {}; for (const k in o) r[k] = tj(o[k]); return r; } return o; };
const DE = tj(D); DE.meta.langue = 'en';
fs.writeFileSync(`${out}/data.js`, '/* Generated by tools/i18n/build_en.js — do not edit by hand */\nwindow.PM = ' + JSON.stringify(DE) + ';\n');
console.log('données traduites :', nd, 'chaînes');
fs.copyFileSync(`${root}/assets/excel.js`, `${out}/excel.js`);

// ---------- page HTML ----------
let h = fs.readFileSync(`${root}/index.html`, 'utf8');
const rep = (a, b) => { if (!h.includes(a)) throw new Error('index.html : motif introuvable ' + a); h = h.split(a).join(b); };
rep('<html lang="fr">', '<html lang="en">');
rep('<title>PayMaroc — Maîtrise des risques (G5 · 5GF)</title>', '<title>PayMaroc — Risk management (G5 · 5GF)</title>');
rep(/<meta name="description" content="[^"]*">/.exec(h)[0], '<meta name="description" content="Interactive site and dashboard: risk management for a fintech in its growth phase (PayMaroc, fictional case) — EMSI Tanger, Financial Engineering 5GF.">');
rep('href="assets/favicon.svg"', 'href="../assets/favicon.svg"'); rep('href="assets/styles.css"', 'href="../assets/styles.css"');
rep('Ce site nécessite JavaScript.', 'This site requires JavaScript.');
rep('aria-label="Logo PayMaroc"', 'aria-label="PayMaroc logo"');
rep('href="en/" lang="en" hreflang="en" title="Read this site in English">EN<', 'href="../" lang="fr" hreflang="fr" title="Lire ce site en français">FR<');
fs.writeFileSync(`${root}/en/index.html`, h);
console.log('en/index.html écrit');
