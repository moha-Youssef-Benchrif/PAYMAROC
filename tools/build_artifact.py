#!/usr/bin/env python3
"""Prépare la version publiable (claude.ai Artifact) du site : routes #nom, sans boutons inertes (impression, téléchargements).
Scripts regroupés et minifiés ; le classeur (excel.js) est chargé à la demande."""
import re, sys, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle import CORE, EXTRA, ORDER, minify_js, minify_css
out = sys.argv[1]; root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda p: open(p, encoding='utf-8').read()
shutil.rmtree(out, ignore_errors=True); os.makedirs(f'{out}/assets')
shutil.copy(f'{root}/assets/excel.js', f'{out}/assets/excel.js')

def adapt(f, s):
    if f in ('data.js',): return s
    s = s.replace('#/', '#')
    s = re.sub(r'<a class="btn[^"]*" href="downloads/[^"]*"[^>]*download[^>]*>[^<]*</a>', '', s)
    s = re.sub(r'<button class="btn[^"]*" id="csv-[a-z]+">[^<]*</button>', '', s)
    s = re.sub(r'<button class="btn pri" data-print="[a-z]+">[^<]*</button>', '', s)
    s = re.sub(r'<button class="btn" id="pages">[^<]*</button><span id="pg"[^>]*></span>', '', s)
    s = s.replace(' onclick="event.stopPropagation()"', '')
    if f == 'main.js':
        s = s.replace("window.addEventListener('DOMContentLoaded', () => {", "const boot = () => {")
        s = s.replace("  route(); setTimeout(loadFonts, 700);\n});", "  route(); setTimeout(loadFonts, 700);\n};\nif (document.readyState === 'loading') addEventListener('DOMContentLoaded', boot); else boot();\ndocument.addEventListener('click', e => { if (e.target.closest('#menubtn')) $('#side').classList.toggle('open'); });")
    return s
js = minify_js([adapt(f, rd(f'{root}/assets/{f}')) for f in CORE]); extra = minify_js([adapt(f, rd(f'{root}/assets/{f}')) for f in EXTRA])
open(f'{out}/assets/app.min.js', 'w', encoding='utf-8').write(js); open(f'{out}/assets/extra.min.js', 'w', encoding='utf-8').write(extra)
css = rd(f'{root}/assets/styles.css') + """
.main{padding-left:max(30px,env(safe-area-inset-left,0px));padding-right:max(30px,env(safe-area-inset-right,0px))}
@media (max-width:980px){.main{padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark}}
:root[data-theme="dark"]{color-scheme:dark}
.pbtn:empty{display:none}
.menu-btn{top:max(10px,env(safe-area-inset-top,0px))!important;right:max(12px,env(safe-area-inset-right,0px))!important}
"""
css = minify_css(css)
open(f'{out}/assets/styles.min.css', 'w', encoding='utf-8').write(css)
mark = re.search(r'<svg class="logo-mark".*?</svg>', rd(f'{root}/assets/main.js'), re.S).group(0)
top = f'<header class="topbar noprint"><a href="#/dash" class="brand" aria-label="PayMaroc">{mark}<b class="wm">Pay<span>Maroc</span></b></a><button class="btn menu-btn" id="menubtn" aria-label="Menu">☰ Menu</button></header>'.replace('#/', '#')
boot = ('.boot{position:fixed;inset:0;display:grid;place-items:center;align-content:center;gap:14px;background:var(--bg);color:var(--ink2);font:600 .9rem Inter,system-ui,sans-serif}'
        '.boot i{display:block;width:44px;height:44px;border-radius:12px;background:var(--brand);animation:bt 1s ease-in-out infinite alternate}@keyframes bt{to{transform:scale(.82);opacity:.6}}')
html = f'''<title>PayMaroc Maîtrise des Risques</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>{css}{boot}</style>
{top}
<div class="app" id="app"><div class="boot" role="status"><i></i><span>Chargement…</span></div></div>
<script src="assets/app.min.js"></script>
'''
open(f'{out}/index.html', 'w', encoding='utf-8').write(html)
open(f'{out}/test.html', 'w', encoding='utf-8').write('<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0">' + html + '</body></html>')
print('OK', out, '| app.min.js', len(js) // 1024, 'Ko')
