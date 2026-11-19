#!/usr/bin/env python3
"""Prépare site-publiable/ (et un zip) : uniquement le site statique, à publier dans un dépôt public avec GitHub Pages."""
import os, shutil, zipfile
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = f'{root}/site-publiable'
shutil.rmtree(out, ignore_errors=True); os.makedirs(f'{out}/assets'); os.makedirs(f'{out}/downloads')
for f in os.listdir(f'{root}/assets'): shutil.copy(f'{root}/assets/{f}', f'{out}/assets/{f}')
for f in os.listdir(f'{root}/downloads'): shutil.copy(f'{root}/downloads/{f}', f'{out}/downloads/{f}')
shutil.copy(f'{root}/index.html', f'{out}/index.html'); open(f'{out}/.nojekyll', 'w').close()
open(f'{out}/README.md', 'w', encoding='utf-8').write("# PayMaroc : maîtrise des risques (cas fictif)\n\nSite statique interactif (EMSI Tanger, Génie Financier 5GF, Groupe G5). Ouvrir `index.html` ou activer GitHub Pages (branche `main`, dossier `/ (root)`).\n")
zp = f'{root}/site-publiable.zip'
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for d, _, fs in os.walk(out):
        for f in fs: z.write(os.path.join(d, f), os.path.relpath(os.path.join(d, f), out))
print('OK', out, os.path.getsize(zp) // 1024, 'Ko')
