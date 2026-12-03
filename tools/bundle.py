#!/usr/bin/env python3
"""Concatène et minifie les scripts et styles du site (esbuild). Les noms globaux sont conservés : les scripts partagent la portée globale."""
import os, shutil, subprocess, tempfile

CORE = ['data.js', 'lib.js', 'views.js', 'transp.js', 'ui.js', 'main.js']   # chargé au démarrage
EXTRA = ['report.js', 'train.js', 'excelview.js']                         # chargé à la demande (extra.min.js)
ORDER = CORE + EXTRA                                                       # excel.js : chargé à la demande

def find_esbuild():
    for c in (os.environ.get('ESBUILD'), shutil.which('esbuild'), '/tmp/esb/node_modules/.bin/esbuild'):
        if c and os.path.exists(c): return c
    d = '/tmp/esb'; os.makedirs(d, exist_ok=True)
    subprocess.run(['npm', 'init', '-y'], cwd=d, capture_output=True); subprocess.run(['npm', 'install', 'esbuild', '--silent'], cwd=d, check=True, capture_output=True, timeout=240)
    return f'{d}/node_modules/.bin/esbuild'

def _run(args):
    r = subprocess.run([find_esbuild(), *args], capture_output=True, text=True)
    if r.returncode: raise SystemExit('esbuild : ' + r.stderr[:600])
    return r.stdout

def minify_js(sources):
    """sources : liste de textes JS, dans l'ordre d'exécution → un seul texte minifié."""
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
        f.write('\n;\n'.join(sources)); tmp = f.name
    try: return _run([tmp, '--minify', '--target=es2020', '--legal-comments=none'])
    finally: os.unlink(tmp)

def minify_css(text):
    with tempfile.NamedTemporaryFile('w', suffix='.css', delete=False, encoding='utf-8') as f:
        f.write(text); tmp = f.name
    try: return _run([tmp, '--minify', '--legal-comments=none'])
    finally: os.unlink(tmp)
