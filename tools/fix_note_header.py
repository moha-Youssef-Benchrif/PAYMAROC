#!/usr/bin/env python3
"""Aligne verticalement le logo et le titre dans l'en-tête de la note Word (tableau à 3 colonnes)."""
import os
p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools/make_note_docx.py')
s = open(p, encoding='utf-8').read()
a = s.index("    if k == 'header':")
b = s.index("        sp = d.add_paragraph(); sp.paragraph_format.space_after = Pt(2); border_bottom(sp)")
new = """    if k == 'header':
        has_logo = b.get('logo') and os.path.exists(f'{src}/note-logo.png')
        t = d.add_table(rows=1, cols=3 if has_logo else 2); t.autofit = False
        widths = (Cm(1.3), Cm(7.2), Cm(8.9)) if has_logo else (Cm(8), Cm(9.4))
        for c, w in zip(t.rows[0].cells, widths): c.width = w; c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        cells = t.rows[0].cells
        if has_logo: cells[0].paragraphs[0].add_run().add_picture(f'{src}/note-logo.png', height=Cm(0.95))
        p = cells[1 if has_logo else 0].paragraphs[0]
        r = p.add_run(b['l']); r.bold = True; r.font.size = Pt(13); r.font.color.rgb = GREEN
        p2 = cells[-1].paragraphs[0]; p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT; r2 = p2.add_run(b['r']); r2.font.size = Pt(9)
"""
s = s[:a] + new + s[b:]
s = s.replace("from docx.enum.table import WD_TABLE_ALIGNMENT", "from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
