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
            const nv = fixPunct(trChunk(n.value)); if (nv !== n.value) edits.push([n.start, n.end, JSON.stringify(nv)]);
    } else if (n.type === 'TemplateElement' && n.value.cooked) {
      const nv = fixPunct(trChunk(n.value.cooked)); if (nv !== n.value.cooked) edits.push([n.start, n.end, nv.replace(/\\/g, '\\\\').replace(/`/g, '\\`').replace(/\$\{/g, '\\${')]);
    }
  });
  edits.sort((a, b) => b[0] - a[0]); let s = src; for (const [a, b, t] of edits) s = s.slice(0, a) + t + s.slice(b); total += edits.length;
  // formats numériques : virgule décimale → point
  s = s.split(".replace('.', ',')").join('');
  s = s.split('href="downloads/').join('href="../downloads/');
  for (const [a, b] of [['Livrable1_Rapport_PayMaroc_G5.docx', 'Livrable1_Report_PayMaroc_G5_EN.docx'], ['Livrable4_Note_de_decision_PayMaroc_G5', 'Livrable4_Decision_Note_PayMaroc_G5_EN'], ['Livrable5_Presentation_PayMaroc_G5.pptx', 'Livrable5_Presentation_PayMaroc_G5_EN.pptx'], ['Livrable2_Registre_Risques_PayMaroc_G5.xlsx', 'Livrable2_Risk_Register_PayMaroc_G5_EN.xlsx'], ['Guide_Visuel_Site_PayMaroc_G5_Court.pdf', 'Guide_Visual_Site_PayMaroc_G5_Short_EN.pdf'], ['Guide_Visuel_Site_PayMaroc_G5.pdf', 'Guide_Visual_Site_PayMaroc_G5_EN.pdf'], ['Diaporama_PayMaroc_G5_Court.pptx', 'Slideshow_PayMaroc_G5_Short_EN.pptx'], ['Diaporama_PayMaroc_G5.pptx', 'Slideshow_PayMaroc_G5_EN.pptx']]) s = s.split(a).join(b);   // livrables anglais   // les livrables téléchargeables sont à la racine du site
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
// en/assets/excel.js est produit par xl_en.py (classeur anglais) — lancer ce script après build_en.js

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
