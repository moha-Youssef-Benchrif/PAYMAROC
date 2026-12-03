#!/usr/bin/env python3
"""Lit le classeur Excel (formules) et sa version recalculée par LibreOffice (valeurs) → assets/excel.js pour le site."""
import json, os, subprocess, shutil, sys, tempfile
import openpyxl
from openpyxl.utils import get_column_letter as CL
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = f'{ROOT}/downloads/Livrable2_Registre_Risques_PayMaroc_G5.xlsx'
tmp = tempfile.mkdtemp()
try:
    subprocess.run(['soffice', '--headless', '--convert-to', 'xlsx', '--outdir', tmp, src], check=True, capture_output=True, timeout=180)
except Exception as e:
    print('AVERTISSEMENT : LibreOffice indisponible, assets/excel.js non régénéré', e); sys.exit(0)
wf = openpyxl.load_workbook(src); wv = openpyxl.load_workbook(f'{tmp}/{os.path.basename(src)}', data_only=True)
DESC = {
 'Lisez-moi': ('Mode d\'emploi, sommaire et légende des couleurs.', 'Guide'), 'Synthèse': ('Indicateurs clés, répartition par niveau et par catégorie, top 5, graphiques.', 'Calculée'),
 'Registre': ('Les 11 risques : cause → événement → conséquences, P, G, score, priorité, rang, contrôle, responsable.', 'Saisie + calcul'),
 'Cartographie': ('Matrice P × G dynamique (identifiants par case) et comptage par case.', 'Calculée'), 'Justificatifs': ('Justification de chaque P et G, indices du cas, nature.', 'Texte'),
 'Cible': ('Cotation actuelle et cible après actions (hypothèse H12), réduction.', 'Saisie + calcul'), 'Plan': ('Simulateur de plan d\'action : activation 0/1, taux de couverture, scores avant/après, levier.', 'Saisie + calcul'),
 'Recommandations': ('Chaîne risque → COSO → action → responsable → KPI, bénéfice, faisabilité, limites, levier.', 'Texte + levier'), 'COSO': ('Diagnostic des 5 composantes : observations, lacunes, maturité actuelle et cible.', 'Texte + calcul'),
 'Acteurs-Risques': ('Carte acteurs–risques (P/S/I), totaux par acteur, conflits d\'objectifs.', 'Calculée'), 'RACI': ('Matrice des responsabilités avec contrôles automatiques.', 'Texte + contrôle'),
 'Suivi incidents': ('Tableau de suivi des incidents (exemples) et indicateurs calculés.', 'Saisie + calcul'), 'Hypothèses': ('Hypothèses fictives et leur usage.', 'Texte'),
 'Traçabilité': ('Chaîne indice → risque → lacune → recommandation → responsable.', 'Texte'), 'Contrôles': ('11 contrôles de cohérence en formules (OK / KO).', 'Calculée')}
ZONES = {'Registre': ['K'], 'Cible': ['E', 'H'], 'Plan': ['T', 'U'], 'Synthèse': ['D']}
OKKO = {'Contrôles': ['C'], 'RACI': ['J', 'K'], 'Synthèse': ['B']}
out = []
for ws in wf.worksheets:
    wsv = wv[ws.title]; rows = []
    mr, mc = ws.max_row, ws.max_column
    if ws.title == 'Suivi incidents': mr = min(mr, 12)
    for r in range(1, mr + 1):
        row = []
        for c in range(1, mc + 1):
            cf, cv = ws.cell(r, c), wsv.cell(r, c)
            f = cf.value if isinstance(cf.value, str) and cf.value.startswith('=') else None
            v = cv.value
            if v is None and f is None and cf.value is None: row.append(None); continue
            fill = cf.fill.fgColor.rgb if cf.fill and cf.fill.fill_type == 'solid' and isinstance(cf.fill.fgColor.rgb, str) else None
            e = {'v': v if v is not None else (cf.value if f is None else None)}
            if f: e['f'] = f
            if fill and fill not in ('00000000', 'FFFFFFFF'): e['bg'] = fill[-6:]
            if cf.font and cf.font.bold: e['b'] = 1
            row.append(e)
        rows.append(row)
    merges = [str(m) for m in ws.merged_cells.ranges]
    widths = [round(ws.column_dimensions[CL(i)].width or 9) for i in range(1, mc + 1)]
    out.append({'name': ws.title, 'desc': DESC[ws.title][0], 'type': DESC[ws.title][1], 'rows': rows, 'merges': merges, 'widths': widths, 'freeze': ws.freeze_panes, 'zones': ZONES.get(ws.title, []), 'okko': OKKO.get(ws.title, []), 'charts': len(ws._charts)})
open(f'{ROOT}/assets/excel.js', 'w', encoding='utf-8').write('/* Généré par tools/build_excel_view.py à partir du classeur Excel recalculé */\nwindow.PM_XL = ' + json.dumps({'file': 'Livrable2_Registre_Risques_PayMaroc_G5.xlsx', 'sheets': out}, ensure_ascii=False, separators=(',', ':')) + ';\n')
shutil.rmtree(tmp, ignore_errors=True)
print('OK assets/excel.js', len(out), 'feuilles', os.path.getsize(f'{ROOT}/assets/excel.js') // 1024, 'Ko')
