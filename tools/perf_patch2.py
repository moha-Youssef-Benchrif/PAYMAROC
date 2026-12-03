#!/usr/bin/env python3
"""Deuxième passe d'optimisation : pages lourdes chargées à la demande (extra.min.js, excel.js), polices réduites et chargées après l'affichage."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, s): open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(s)

# ---- main.js : chargement à la demande générique + polices différées ----
s = rd('assets/main.js')
a = s.index('/* Chargement paresseux du classeur')
b = s.index('function render() {')
c = s.index("    return;\n  }\n", b) + len("    return;\n  }\n")
new = """/* Pages chargées à la demande : le code des pages lourdes (rapport, classeur, entraînement, grille) n'est téléchargé qu'à la première visite */
const LAZY = { excel: ['extra', 'xl'], rapport: ['extra', 'xl'], note: ['extra', 'xl'], soutenance: ['extra', 'xl'], entrainement: ['extra'], grille: ['extra'] };
const LAZY_SRC = { extra: 'assets/extra.min.js', xl: 'assets/excel.js' }, _lp = {};
const lazyReady = k => k === 'xl' ? !!window.PM_XL : typeof V.grille === 'function';
function lazyLoad(k) {
  if (lazyReady(k)) return Promise.resolve();
  return _lp[k] = _lp[k] || new Promise((ok, ko) => { const el = document.createElement('script'); el.src = LAZY_SRC[k]; el.onload = ok; el.onerror = () => { delete _lp[k]; ko(); }; document.head.appendChild(el); });
}
function loadFonts() { if (document.getElementById('gf')) return; const l = document.createElement('link'); l.id = 'gf'; l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@700&display=swap'; document.head.appendChild(l); }
function render() {
  if (LAZY[cur] && !LAZY[cur].every(lazyReady)) {
    $('#view').innerHTML = '<div class="card"><p class="muted" style="margin:0">Chargement…</p></div>';
    const page = cur; Promise.all(LAZY[cur].map(lazyLoad)).then(() => { if (cur === page) render(); }, () => { $('#view').innerHTML = '<div class="card"><p>Cette page n\\'a pas pu être chargée. Rechargez la page.</p></div>'; });
    return;
  }
"""
s = s[:a] + new + s[c:]
s = s.replace("cur = V[h] || ['rapport', 'note'].includes(h) ? h : 'dash';", "cur = (V[h] || LAZY[h] || ['rapport', 'note'].includes(h)) ? h : 'dash';", 1)
assert 'LAZY[h]' in s
s = s.replace("  route();\n});", "  route(); setTimeout(loadFonts, 700);\n});", 1) if "  route();\n});" in s else s
wr('assets/main.js', s)

# ---- polices : pile système + Space Grotesk 700 chargée après l'affichage ----
css = rd('assets/styles.css')
css = css.replace('Inter,system-ui', 'system-ui').replace(',Inter,sans-serif', ',system-ui,sans-serif').replace(',Inter,system-ui', ',system-ui').replace('Inter,sans-serif', 'system-ui,sans-serif')
wr('assets/styles.css', css)
idx = rd('index.html')
idx = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts[^"]+">\n?', '', idx)
wr('index.html', idx)

# ---- bundle.py : cœur et extra ----
b = rd('tools/bundle.py')
b = re.sub(r"ORDER = \[.*?\]   # excel.js : chargé à la demande", "CORE = ['data.js', 'lib.js', 'views.js', 'transp.js', 'ui.js', 'main.js']   # chargé au démarrage\nEXTRA = ['report.js', 'train.js', 'excelview.js']                         # chargé à la demande (extra.min.js)\nORDER = CORE + EXTRA                                                       # excel.js : chargé à la demande", b, flags=re.S)
wr('tools/bundle.py', b)

# ---- build_pages.py ----
p = rd('tools/build_pages.py')
p = p.replace("from bundle import ORDER, minify_js, minify_css", "from bundle import CORE, EXTRA, minify_js, minify_css")
p = p.replace("js = minify_js([rd(f'{root}/assets/{f}') for f in ORDER]); css", "js = minify_js([rd(f'{root}/assets/{f}') for f in CORE]); extra = minify_js([rd(f'{root}/assets/{f}') for f in EXTRA]); css")
p = p.replace("open(f'{out}/assets/app.min.js', 'w', encoding='utf-8').write(js)\n", "open(f'{out}/assets/app.min.js', 'w', encoding='utf-8').write(js); open(f'{out}/assets/extra.min.js', 'w', encoding='utf-8').write(extra)\n")
p = re.sub(r"def fonts\(m\):.*?html = re\.sub\(r'<link rel=\"preconnect\"[^\n]*\n", "", p, flags=re.S)
p = p.replace("'| app.min.js', len(js) // 1024, 'Ko |", "'| app.min.js', len(js) // 1024, 'Ko | extra.min.js', len(extra) // 1024, 'Ko |") if "'| app.min.js'" in p else p
p = p.replace("print('OK', out, '| app.min.js', len(js) // 1024, 'Ko |", "print('OK', out, '| app.min.js', len(js) // 1024, 'Ko | extra.min.js', len(extra) // 1024, 'Ko |")
wr('tools/build_pages.py', p)

# ---- build_artifact.py ----
a2 = rd('tools/build_artifact.py')
a2 = a2.replace("from bundle import ORDER, minify_js, minify_css", "from bundle import CORE, EXTRA, ORDER, minify_js, minify_css")
a2 = a2.replace("js = minify_js([adapt(f, rd(f'{root}/assets/{f}')) for f in ORDER])\nopen(f'{out}/assets/app.min.js', 'w', encoding='utf-8').write(js)",
                "js = minify_js([adapt(f, rd(f'{root}/assets/{f}')) for f in CORE]); extra = minify_js([adapt(f, rd(f'{root}/assets/{f}')) for f in EXTRA])\nopen(f'{out}/assets/app.min.js', 'w', encoding='utf-8').write(js); open(f'{out}/assets/extra.min.js', 'w', encoding='utf-8').write(extra)")
a2 = a2.replace('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Space+Grotesk:wght@500;700&display=swap">\n', '')
a2 = a2.replace('s.replace("  route();\\n});", "  route();\\n};', 's.replace("  route(); setTimeout(loadFonts, 700);\\n});", "  route(); setTimeout(loadFonts, 700);\\n};')
wr('tools/build_artifact.py', a2)
print('ok')
