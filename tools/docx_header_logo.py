#!/usr/bin/env python3
"""Ajoute le logo PayMaroc dans l'en-tête de chaque page du rapport Word (la page de garde garde son grand logo). Idempotent."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'tools/make_docx.py')
s = open(p, encoding='utf-8').read()
if 'docx_header_logo' not in s:
    anchor = "r = fp.add_run('PayMaroc — Maîtrise des risques · Groupe G5 · EMSI Tanger — page '); r.font.size = Pt(9); fld(fp, 'PAGE')\n"
    assert anchor in s
    new = anchor + '''
# --- en-tête avec logo (docx_header_logo) : absent de la page de garde, qui a déjà son grand logo ---
from docx.enum.text import WD_TAB_ALIGNMENT
sec.different_first_page_header_footer = True
ffp = sec.first_page_footer.paragraphs[0]; ffp.alignment = WD_ALIGN_PARAGRAPH.CENTER
rr = ffp.add_run('PayMaroc — Maîtrise des risques · Groupe G5 · EMSI Tanger — page '); rr.font.size = Pt(9); fld(ffp, 'PAGE')
hp = sec.header.paragraphs[0]; hp.paragraph_format.tab_stops.add_tab_stop(Cm(17.2), WD_TAB_ALIGNMENT.RIGHT); hp.paragraph_format.space_after = Pt(6)
_mk = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets/logo-192.png')
if os.path.exists(_mk): hp.add_run().add_picture(_mk, height=Cm(0.7))
r1 = hp.add_run('  PayMaroc'); r1.bold = True; r1.font.size = Pt(10.5); r1.font.color.rgb = GREEN
r2 = hp.add_run('\\tMaîtrise des risques d\\'une fintech en phase de croissance · Groupe G5'); r2.font.size = Pt(8.5); r2.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
_pPr = hp._p.get_or_add_pPr(); _b = OxmlElement('w:pBdr'); _e = OxmlElement('w:bottom')
for _k, _v in (('val', 'single'), ('sz', '6'), ('space', '4'), ('color', '1F6B45')): _e.set(qn('w:' + _k), _v)
_b.append(_e); _pPr.append(_b)
'''
    s = s.replace(anchor, new, 1)
    open(p, 'w', encoding='utf-8').write(s)
print('ok')
