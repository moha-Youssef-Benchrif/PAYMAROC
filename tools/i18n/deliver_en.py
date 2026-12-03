#!/usr/bin/env python3
"""Livrables en anglais : rapport (L1), note de décision (L4, Word + PDF), présentation (L5).
Prérequis : build_en.js, xl_en.py et tools/build_pages.py déjà exécutés (le site anglais publiable sert de source), Playwright, LibreOffice."""
import os, subprocess, sys, importlib.util, shutil
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H))
spec = importlib.util.spec_from_file_location('xl_en', f'{H}/xl_en.py'); X = importlib.util.module_from_spec(spec); spec.loader.exec_module(X)
SITE = f'file://{ROOT}/site-publiable/en/index.html'; ENV = {**os.environ, 'SITE': SITE}
OUT = {'rep': 'Livrable1_Report_PayMaroc_G5_EN.docx', 'note': 'Livrable4_Decision_Note_PayMaroc_G5_EN.docx', 'pres': 'Livrable5_Presentation_PayMaroc_G5_EN.pptx'}
def node(script, d): subprocess.run(['node', f'{ROOT}/tools/{script}', d], check=True, env=ENV, cwd=ROOT)
def make(script, d, out):
    sys.argv = [script, d, f'{ROOT}/downloads/{out}']; X.run(script)
for js, mk, d, key in (('export_docx.js', 'make_docx.py', '/tmp/en_docx', 'rep'), ('export_note.js', 'make_note_docx.py', '/tmp/en_note', 'note'), ('export_pptx.js', 'make_pptx.py', '/tmp/en_pptx', 'pres')):
    shutil.rmtree(d, ignore_errors=True); node(js, d); make(mk, d, OUT[key])
subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', f'{ROOT}/downloads', f'{ROOT}/downloads/{OUT["note"]}'], check=True, capture_output=True, timeout=180)
for k in X.MISSING: print('NON TRADUIT:', repr(k)[:140])
