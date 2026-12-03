#!/usr/bin/env python3
"""Ajoute le logo PayMaroc au classeur Excel : feuille Lisez-moi (logo complet en tête) et feuille Synthèse (pictogramme). Idempotent."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'tools/build.py')
s = open(p, encoding='utf-8').read()

if 'excel_logo' not in s:
    # --- Lisez-moi : 3 lignes réservées au logo, le reste décalé de T lignes ---
    a = s.index("ws = S['Lisez-moi']; title(ws,")
    b = s.index("guide = [")
    s = s[:a] + """# --- logo (excel_logo) : 3 lignes réservées en tête de la feuille Lisez-moi ---
ws = S['Lisez-moi']; T = 3
for r_ in range(1, T + 1): ws.row_dimensions[r_].height = 22
ws.cell(row=1 + T, column=1, value='PayMaroc — Classeur de gestion des risques (Livrable 2)').font = Font(bold=True, size=14, color=G)
c_ = ws.cell(row=2 + T, column=1, value='Groupe G5 — BENCHRIF Mohamed Youssef, ABERCHAN Youssef — 5GF — EMSI Tanger — ' + D['meta']['professeur']); c_.font = Font(italic=True, color='555555')
ws.cell(row=4 + T, column=1, value='Comment utiliser ce classeur').font = Font(bold=True, color=G, size=12)
""" + s[b:]
    s = s.replace("c = ws.cell(row=5 + i, column=1, value='• ' + t); ws.merge_cells(start_row=5 + i, start_column=1, end_row=5 + i, end_column=3); c.alignment = wrap; ws.row_dimensions[5 + i].height = 32",
                  "c = ws.cell(row=5 + T + i, column=1, value='• ' + t); ws.merge_cells(start_row=5 + T + i, start_column=1, end_row=5 + T + i, end_column=3); c.alignment = wrap; ws.row_dimensions[5 + T + i].height = 32")
    s = s.replace("s0 = 5 + len(guide) + 1", "s0 = 5 + T + len(guide) + 1")
    # --- images, juste avant l'enregistrement ---
    s = s.replace("out = os.path.join(ROOT, 'downloads/Livrable2_Registre_Risques_PayMaroc_G5.xlsx'); wb.save(out)", """from openpyxl.drawing.image import Image as XLImage
img = XLImage(os.path.join(ROOT, 'assets/logo-horizontal.png')); img.width, img.height = 292, 56; img.anchor = 'A1'; S['Lisez-moi'].add_image(img)
S['Synthèse'].row_dimensions[1].height = 34
mk = XLImage(os.path.join(ROOT, 'assets/logo-192.png')); mk.width, mk.height = 40, 40; mk.anchor = 'D1'; S['Synthèse'].add_image(mk)
out = os.path.join(ROOT, 'downloads/Livrable2_Registre_Risques_PayMaroc_G5.xlsx'); wb.save(out)""", 1)
    assert 'XLImage' in s and 'T = 3' in s
    open(p, 'w', encoding='utf-8').write(s)
print('ok')
