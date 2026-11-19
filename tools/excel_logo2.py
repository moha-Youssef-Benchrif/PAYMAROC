#!/usr/bin/env python3
"""Ajoute le pictogramme PayMaroc en haut à droite des feuilles qui ont une ligne de titre libre : Cartographie, Plan, Acteurs-Risques, Contrôles. Idempotent."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'tools/build.py')
s = open(p, encoding='utf-8').read()
if 'excel_logo2' not in s:
    anchor = "out = os.path.join(ROOT, 'downloads/Livrable2_Registre_Risques_PayMaroc_G5.xlsx'); wb.save(out)"
    assert anchor in s
    new = """# --- pictogramme sur les feuilles à titre libre (excel_logo2) ---
for _name, _cell in (('Cartographie', 'G1'), ('Plan', 'M1'), ('Acteurs-Risques', 'N1'), ('Contrôles', 'C1')):
    S[_name].row_dimensions[1].height = 34
    _im = XLImage(os.path.join(ROOT, 'assets/logo-192.png')); _im.width, _im.height = 40, 40; _im.anchor = _cell; S[_name].add_image(_im)
""" + anchor
    s = s.replace(anchor, new, 1)
    open(p, 'w', encoding='utf-8').write(s)
print('ok')
