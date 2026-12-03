#!/usr/bin/env python3
"""Ajoute le logo PayMaroc sur la page de garde du rapport (site et export Word). Idempotent."""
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

logo = open(os.path.join(ROOT, 'assets/logo.svg'), encoding='utf-8').read()
logo = logo.replace(' xmlns="http://www.w3.org/2000/svg"', '').replace('viewBox="0 0 250 48"', 'viewBox="0 0 250 48" width="280" height="54" aria-hidden="true"')
logo = ''.join(logo.splitlines()).replace("'", "\\'")

patch('assets/report.js', [
    ("let _t = 0, _f = 0;", "let _t = 0, _f = 0;\nconst LOGO_H = '" + logo + "';"),
    ('<section class="cover"><div style="color:#1f6b45;font-weight:700',
     '<section class="cover"><div class="cover-logo" style="text-align:center;margin-bottom:34px">${LOGO_H}</div><div style="color:#1f6b45;font-weight:700'),
])
patch('tools/export_docx.js', [
    ("  const figs = await p.$$('#report .fig');",
     "  await (await p.$('#report .cover-logo svg')).screenshot({ path: `${out}/cover-logo.png`, omitBackground: true });\n"
     "  await p.evaluate(() => { document.querySelector('#report .cover-logo').style.display = 'none'; });\n"
     "  const figs = await p.$$('#report .fig');"),
    ("res.push({ k: 'cover', lines:", "res.push({ k: 'cover', logo: true, lines:"),
])
patch('tools/make_docx.py', [
    ("        d.add_paragraph().paragraph_format.space_after = Pt(90)\n",
     "        if b.get('logo') and os.path.exists(f'{src}/cover-logo.png'):\n"
     "            d.add_paragraph().paragraph_format.space_after = Pt(30)\n"
     "            lp = d.add_paragraph(); lp.alignment = WD_ALIGN_PARAGRAPH.CENTER\n"
     "            lp.add_run().add_picture(f'{src}/cover-logo.png', width=Cm(6.2)); lp.paragraph_format.space_after = Pt(30)\n"
     "        else:\n"
     "            d.add_paragraph().paragraph_format.space_after = Pt(90)\n"),
])
print('ok')
