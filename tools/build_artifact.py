#!/usr/bin/env python3
"""Prépare la version publiable (claude.ai Artifact) du site : routes #nom, sans boutons inertes (impression, téléchargements)."""
import re, sys, os, shutil
out = sys.argv[1]; root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
shutil.rmtree(out, ignore_errors=True); os.makedirs(f'{out}/assets')
for f in ['data.js', 'lib.js', 'views.js', 'report.js', 'transp.js', 'train.js', 'excel.js', 'excelview.js', 'ui.js', 'main.js', 'styles.css']: shutil.copy(f'{root}/assets/{f}', f'{out}/assets/{f}')
for f in ['main.js', 'views.js', 'report.js', 'lib.js', 'transp.js', 'train.js', 'excelview.js', 'ui.js']:
    p = f'{out}/assets/{f}'; s = open(p, encoding='utf-8').read(); s = s.replace('#/', '#')
    s = re.sub(r'<a class="btn[^"]*" href="downloads/[^"]*"[^>]*download[^>]*>[^<]*</a>', '', s)
    s = re.sub(r'<button class="btn[^"]*" id="csv-[a-z]+">[^<]*</button>', '', s)
    s = re.sub(r'<button class="btn pri" data-print="[a-z]+">[^<]*</button>', '', s)
    s = re.sub(r'<button class="btn" id="pages">[^<]*</button><span id="pg"[^>]*></span>', '', s)
    s = s.replace(' onclick="event.stopPropagation()"', '')
    if f == 'main.js':
        s = s.replace("window.addEventListener('DOMContentLoaded', () => {", "const boot = () => {")
        s = s.replace("  route();\n});", "  route();\n};\nif (document.readyState === 'loading') addEventListener('DOMContentLoaded', boot); else boot();\ndocument.addEventListener('click', e => { if (e.target.closest('#menubtn')) $('#side').classList.toggle('open'); });")
    open(p, 'w', encoding='utf-8').write(s)
css = open(f'{out}/assets/styles.css', encoding='utf-8').read() + """
.main{padding-left:max(30px,env(safe-area-inset-left,0px));padding-right:max(30px,env(safe-area-inset-right,0px))}
@media (max-width:980px){.main{padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark}}
:root[data-theme="dark"]{color-scheme:dark}
.pbtn:empty{display:none}
.menu-btn{top:max(10px,env(safe-area-inset-top,0px))!important;right:max(12px,env(safe-area-inset-right,0px))!important}
"""
open(f'{out}/assets/styles.css', 'w', encoding='utf-8').write(css)
html = '''<title>PayMaroc Maîtrise des Risques</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap">
<link rel="stylesheet" href="assets/styles.css">
<button class="btn menu-btn noprint" id="menubtn" style="position:fixed;z-index:70" aria-label="Menu">☰ Menu</button>
<div class="app" id="app"></div>
<script src="assets/data.js"></script>
<script src="assets/lib.js"></script>
<script src="assets/views.js"></script>
<script src="assets/report.js"></script>
<script src="assets/transp.js"></script>
<script src="assets/train.js"></script>
<script src="assets/excel.js"></script>
<script src="assets/excelview.js"></script>
<script src="assets/ui.js"></script>
<script src="assets/main.js"></script>
'''
open(f'{out}/index.html', 'w', encoding='utf-8').write(html)
open(f'{out}/test.html', 'w', encoding='utf-8').write('<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0">' + html + '</body></html>')
print('OK', out)
