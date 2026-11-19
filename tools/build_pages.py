#!/usr/bin/env python3
"""Prépare site-publiable/ (et un zip) : le site statique optimisé, à publier avec GitHub Pages.

Optimisations : scripts regroupés et minifiés (assets/app.min.js), styles minifiés et intégrés au HTML,
classeur (excel.js) chargé seulement par les pages qui l'utilisent, polices non bloquantes, écran de démarrage immédiat."""
import os, re, shutil, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle import ORDER, minify_js, minify_css

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = f'{root}/site-publiable'
rd = lambda p: open(p, encoding='utf-8').read()
shutil.rmtree(out, ignore_errors=True); os.makedirs(f'{out}/assets'); os.makedirs(f'{out}/downloads')

js = minify_js([rd(f'{root}/assets/{f}') for f in ORDER]); css = minify_css(rd(f'{root}/assets/styles.css'))
open(f'{out}/assets/app.min.js', 'w', encoding='utf-8').write(js)
shutil.copy(f'{root}/assets/excel.js', f'{out}/assets/excel.js')
for f in ('favicon.svg', 'logo.svg', 'logo-mark.svg', 'logo-192.png', 'logo-512.png', 'logo-horizontal.png'): shutil.copy(f'{root}/assets/{f}', f'{out}/assets/{f}')
for f in os.listdir(f'{root}/downloads'): shutil.copy(f'{root}/downloads/{f}', f'{out}/downloads/{f}')

html = rd(f'{root}/index.html')
html = re.sub(r'<script src="assets/[^"]+"></script>\n?', '', html)
def fonts(m):
    u = m.group(1)
    return ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            f'<link rel="stylesheet" href="{u}" media="print" onload="this.media=\'all\'"><noscript><link rel="stylesheet" href="{u}"></noscript>')
html = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="(https://fonts[^"]+)">', fonts, html)
boot = ('.boot{position:fixed;inset:0;display:grid;place-items:center;align-content:center;gap:14px;background:var(--bg);color:var(--ink2);font:600 .9rem Inter,system-ui,sans-serif}'
        '.boot i{display:block;width:44px;height:44px;border-radius:12px;background:var(--brand);animation:bt 1s ease-in-out infinite alternate}@keyframes bt{to{transform:scale(.82);opacity:.6}}')
html = html.replace('<link rel="stylesheet" href="assets/styles.css">', f'<style>{css}{boot}</style>\n<script defer src="assets/app.min.js"></script>')
html = html.replace('<div class="app" id="app"></div>', '<div class="app" id="app"><div class="boot" role="status"><i></i><span>Chargement…</span></div></div>')
assert 'assets/styles.css' not in html and 'app.min.js' in html and 'class="boot"' in html
open(f'{out}/index.html', 'w', encoding='utf-8').write(html); open(f'{out}/.nojekyll', 'w').close()
open(f'{out}/README.md', 'w', encoding='utf-8').write("# PayMaroc : maîtrise des risques (cas fictif)\n\nSite statique interactif (EMSI Tanger, Génie Financier 5GF, Groupe G5). Ouvrir `index.html` ou activer GitHub Pages (branche `main`, dossier `/ (root)`).\n\nLe code source lisible est dans le dépôt privé du projet ; ce dossier contient la version optimisée (scripts minifiés).\n")
zp = f'{root}/site-publiable.zip'
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for d, _, fs in os.walk(out):
        for f in fs: z.write(os.path.join(d, f), os.path.relpath(os.path.join(d, f), out))
print('OK', out, '| app.min.js', len(js) // 1024, 'Ko | CSS', len(css) // 1024, 'Ko | zip', os.path.getsize(zp) // 1024, 'Ko')
