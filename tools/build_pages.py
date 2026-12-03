#!/usr/bin/env python3
"""Prépare site-publiable/ (et un zip) : le site statique optimisé, à publier avec GitHub Pages.

Optimisations : scripts regroupés et minifiés (assets/app.min.js), styles minifiés et intégrés au HTML,
classeur (excel.js) chargé seulement par les pages qui l'utilisent, polices non bloquantes, écran de démarrage immédiat."""
import os, re, shutil, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle import CORE, EXTRA, minify_js, minify_css

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = f'{root}/site-publiable'
rd = lambda p: open(p, encoding='utf-8').read()
shutil.rmtree(out, ignore_errors=True); os.makedirs(f'{out}/assets'); os.makedirs(f'{out}/downloads')

js = minify_js([rd(f'{root}/assets/{f}') for f in CORE]); extra = minify_js([rd(f'{root}/assets/{f}') for f in EXTRA]); css = minify_css(rd(f'{root}/assets/styles.css'))
open(f'{out}/assets/app.min.js', 'w', encoding='utf-8').write(js); open(f'{out}/assets/extra.min.js', 'w', encoding='utf-8').write(extra)
shutil.copy(f'{root}/assets/excel.js', f'{out}/assets/excel.js')
for f in ('favicon.svg', 'logo.svg', 'logo-mark.svg', 'logo-192.png', 'logo-512.png', 'logo-horizontal.png', 'banner.png', 'banner-en.png'): shutil.copy(f'{root}/assets/{f}', f'{out}/assets/{f}')
for f in sorted(x for x in os.listdir(f'{root}/downloads') if (x.startswith('Livrable') and (not x.endswith('.pdf') or x.startswith(('Livrable4_Note', 'Livrable4_Decision_Note')))) or x.startswith(('Diaporama_', 'Slideshow_', 'Guide_'))):  # publics : les 4 livrables + la note de décision en PDF (le rapport méthodologique reste privé)
    shutil.copy(f'{root}/downloads/{f}', f'{out}/downloads/{f}')

def page(src, dst, boot_label):
    html = rd(src)
    html = re.sub(r'<script src="assets/[^"]+"></script>\n?', '', html)
    boot = ('.boot{position:fixed;inset:0;display:grid;place-items:center;align-content:center;gap:14px;background:var(--bg);color:var(--ink2);font:600 .9rem Inter,system-ui,sans-serif}'
            '.boot i{display:block;width:44px;height:44px;border-radius:12px;background:var(--brand);animation:bt 1s ease-in-out infinite alternate}@keyframes bt{to{transform:scale(.82);opacity:.6}}')
    html = re.sub(r'<link rel="stylesheet" href="[^"]*assets/styles.css">', lambda m: f'<style>{css}{boot}</style>\n<script defer src="assets/app.min.js"></script>', html)
    html = html.replace('<div class="app" id="app"></div>', f'<div class="app" id="app"><div class="boot" role="status"><i></i><span>{boot_label}</span></div></div>')
    assert 'styles.css' not in html and 'app.min.js' in html and 'class="boot"' in html
    open(dst, 'w', encoding='utf-8').write(html)
page(f'{root}/index.html', f'{out}/index.html', 'Chargement…'); open(f'{out}/.nojekyll', 'w').close()
# version anglaise : scripts traduits (tools/i18n/build_en.js → en/assets), mêmes styles et images
if os.path.isdir(f'{root}/en/assets'):
    os.makedirs(f'{out}/en/assets')
    open(f'{out}/en/assets/app.min.js', 'w', encoding='utf-8').write(minify_js([rd(f'{root}/en/assets/{f}') for f in CORE]))
    open(f'{out}/en/assets/extra.min.js', 'w', encoding='utf-8').write(minify_js([rd(f'{root}/en/assets/{f}') for f in EXTRA]))
    shutil.copy(f'{root}/en/assets/excel.js', f'{out}/en/assets/excel.js')
    page(f'{root}/en/index.html', f'{out}/en/index.html', 'Loading…')
shutil.copy(f'{root}/LICENSE', f'{out}/LICENSE'); shutil.copy(f'{root}/tools/README_public.md', f'{out}/README.md'); shutil.copy(f'{root}/tools/README_public.en.md', f'{out}/README.en.md'); shutil.copy(f'{root}/tools/RESUME_public.md', f'{out}/RESUME.md')  # README du dépôt public
zp = f'{root}/site-publiable.zip'
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for d, _, fs in os.walk(out):
        for f in fs: z.write(os.path.join(d, f), os.path.relpath(os.path.join(d, f), out))
print('OK', out, '| app.min.js', len(js) // 1024, 'Ko | extra.min.js', len(extra) // 1024, 'Ko | extra.min.js', len(extra) // 1024, 'Ko | CSS', len(css) // 1024, 'Ko | zip', os.path.getsize(zp) // 1024, 'Ko')
