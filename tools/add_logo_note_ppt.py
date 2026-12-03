#!/usr/bin/env python3
"""Ajoute le logo à la note de décision (site + Word) et à la présentation (site + PowerPoint). Idempotent."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def patch(path, pairs):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        if b in s:
            continue
        if a not in s:
            raise SystemExit('INTROUVABLE %s : %s' % (path, a[:70]))
        s = s.replace(a, b, 1)
    open(p, 'w', encoding='utf-8').write(s)

mark = open(os.path.join(ROOT, 'assets/logo-mark.svg'), encoding='utf-8').read()
mark = mark.replace(' xmlns="http://www.w3.org/2000/svg"', '').replace('viewBox="0 0 48 48"', 'viewBox="0 0 48 48" width="26" height="26" aria-hidden="true" class="note-logo" style="vertical-align:middle;margin-right:8px"')
mark = ''.join(mark.splitlines()).replace("'", "\\'")

patch('assets/report.js', [
    ("const LOGO_H = '", "const LOGO_M = '" + mark + "';\nconst LOGO_H = '"),
    ('<b style="color:#1f6b45;font-size:12.5pt">NOTE DE DÉCISION</b>', '<b style="color:#1f6b45;font-size:12.5pt">${LOGO_M}NOTE DE DÉCISION</b>'),
    # diapositive de titre du site : logo horizontal
    ('h: () => `<div style="margin:auto;text-align:center"><div class="kick">',
     'h: () => `<div style="margin:auto;text-align:center"><div style="margin-bottom:18px">${LOGO_H}</div><div class="kick">'),
])
patch('tools/export_note.js', [
    ("const b = await chromium.launch(); const p = await b.newPage({ colorScheme: 'light' });",
     "const b = await chromium.launch(); const p = await (await b.newContext({ colorScheme: 'light', deviceScaleFactor: 4 })).newPage();"),
    ("  const blocks = await p.evaluate(() => {",
     "  await (await p.$('#note svg.note-logo')).screenshot({ path: `${out}/note-logo.png`, omitBackground: true });\n  const blocks = await p.evaluate(() => {"),
    ("res.push({ k: 'header', l:", "res.push({ k: 'header', logo: true, l:"),
])
patch('tools/make_note_docx.py', [
    ("p = t.rows[0].cells[0].paragraphs[0]; r = p.add_run(b['l'])",
     "p = t.rows[0].cells[0].paragraphs[0]\n        if b.get('logo') and os.path.exists(f'{src}/note-logo.png'):\n            p.add_run().add_picture(f'{src}/note-logo.png', height=Cm(0.85)); p.add_run('  ')\n        r = p.add_run(b['l'])"),
])
patch('tools/make_pptx.py', [
    ("def base(i, kick, title):\n    s = prs.slides.add_slide(blank); sl = I['slides'][i]\n",
     "def base(i, kick, title):\n    s = prs.slides.add_slide(blank); sl = I['slides'][i]\n    s.shapes.add_picture(os.path.join(ASSETS, 'logo-192.png'), Inches(12.35), Inches(0.32), Inches(0.5), Inches(0.5))\n"),
    ("prs = Presentation();", "ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')\nprs = Presentation();"),
    ("tb(s, 1, 1.9, 11.3, 0.4, f\"{M['ecole']}",
     "s.shapes.add_picture(os.path.join(ASSETS, 'logo-horizontal.png'), Inches(4.65), Inches(0.75), Inches(4.0), Inches(0.768))\ntb(s, 1, 1.9, 11.3, 0.4, f\"{M['ecole']}"),
])
# logo sur chaque diapositive du site (mode présentation)
patch('assets/main.js', [
    ("$('#stage').innerHTML = `<div class=\"slide\">${s.h()}<div class=\"sn\">",
     "$('#stage').innerHTML = `<div class=\"slide\">${dk.i === 0 ? '' : '<span class=\"slide-logo\">' + LOGO_M.replace('width=\"26\" height=\"26\"', 'width=\"34\" height=\"34\"') + '</span>'}${s.h()}<div class=\"sn\">"),
])
css = os.path.join(ROOT, 'assets/styles.css')
s = open(css, encoding='utf-8').read()
if '.slide-logo' not in s:
    open(css, 'a', encoding='utf-8').write("\n.slide-logo{position:absolute;top:22px;right:26px;opacity:.95}.slide-logo svg{margin:0!important;display:block}\n")
print('ok')
