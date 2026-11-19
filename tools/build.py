#!/usr/bin/env python3
"""Génère assets/data.js et le classeur Excel (Livrable 2) à partir de data/paymaroc.json (source unique)."""
import json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, 'data/paymaroc.json'), encoding='utf-8'))

# --- contrôles de cohérence ---
errs = []
n = len(D['raci']['cols'])
for r in D['raci']['rows']:
    if len(r['v']) != n: errs.append('RACI longueur: ' + r['act'])
    if sum(1 for x in r['v'] if x.startswith('A')) != 1: errs.append('RACI A≠1: ' + r['act'])
    if not any('R' in x for x in r['v']): errs.append('RACI sans R: ' + r['act'])
ids = {x['id'] for x in D['risks']}
for rc in D['recos']:
    for x in rc['risques']:
        if x not in ids: errs.append('Reco->risque inconnu ' + x)
covered = {x for rc in D['recos'] for x in rc['risques']}
if covered != ids: errs.append('Risques sans reco: %s' % (ids - covered))
if len(D['risks']) < 8 or len(D['recos']) < 5: errs.append('minimum 8 risques / 5 recos')
if errs:
    raise SystemExit('ERREURS:\n' + '\n'.join(errs))

with open(os.path.join(ROOT, 'assets/data.js'), 'w', encoding='utf-8') as f:
    f.write('/* Généré par tools/build.py — ne pas modifier à la main */\nwindow.PM = ' + json.dumps(D, ensure_ascii=False) + ';\n')

# --- Excel ---
G = '1F6B45'; LG = 'E8F3EC'
hdr_font = Font(bold=True, color='FFFFFF'); hdr_fill = PatternFill('solid', fgColor=G)
thin = Side(style='thin', color='C9D6CE'); border = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical='top')

def header(ws, row, cols):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = hdr_font; cell.fill = hdr_fill; cell.alignment = Alignment(wrap_text=True, vertical='center'); cell.border = border

def widths(ws, ws_w):
    for i, w in enumerate(ws_w, 1): ws.column_dimensions[get_column_letter(i)].width = w

def body(ws, r1, r2, c2):
    for row in ws.iter_rows(min_row=r1, max_row=r2, max_col=c2):
        for c in row: c.alignment = wrap; c.border = border

def color_scores(ws, rng):
    ws.conditional_formatting.add(rng, CellIsRule(operator='greaterThanOrEqual', formula=['15'], fill=PatternFill('solid', bgColor='F4B6AE', fgColor='F4B6AE')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='between', formula=['6', '14'], fill=PatternFill('solid', bgColor='FBDDA4', fgColor='FBDDA4')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='between', formula=['1', '5'], fill=PatternFill('solid', bgColor='CDE8D4', fgColor='CDE8D4')))

actors = {a['id']: a['nom'] for a in D['actors']}
cats = D['cats']; ck = D['cosoKeys']
wb = Workbook()

# Lisez-moi
ws = wb.active; ws.title = 'Lisez-moi'
ws['A1'] = 'PayMaroc (cas fictif) — Registre des risques — Livrable 2'; ws['A1'].font = Font(bold=True, size=14, color=G)
ws['A2'] = 'Groupe G5 — BENCHRIF Mohamed Youssef, ABERCHAN Youssef — 5GF — EMSI Tanger — ' + D['meta']['professeur']
ws['A4'] = 'Règle de cotation'; ws['A4'].font = Font(bold=True)
ws['A5'] = 'P (1–5) × G (1–5). ' + D['meta']['regleCotation']
ws['A6'] = 'Seuils : ' + D['meta']['bareme']; ws['A7'] = D['meta']['departage']
ws['A8'] = 'Périmètre : ' + D['meta']['horsPerimetre']
ws['A10'] = 'Hypothèses (toute information complémentaire est fictive)'; ws['A10'].font = Font(bold=True)
for i, h in enumerate(D['hypotheses']):
    ws.cell(row=11 + i, column=1, value=h['id'] + ' — Hypothèse : ' + h['txt'])
ws.column_dimensions['A'].width = 150
for r in ws.iter_rows(min_row=1, max_row=30):
    for c in r: c.alignment = Alignment(wrap_text=True, vertical='top')

# Registre
ws = wb.create_sheet('Registre')
cols = ['ID', 'Catégorie', 'Risque', 'Cause', 'Événement de risque', 'Conséquence financière', 'Conséquence opérationnelle', 'Conséquence réputationnelle', 'P', 'G', 'Score P×G', 'Priorité', 'Clé de tri', 'Rang', 'Nature de la cotation', 'Lacune COSO (composante)', 'Mesure de contrôle associée', 'Responsable']
header(ws, 1, cols)
N = len(D['risks'])
for i, r in enumerate(D['risks']):
    row = i + 2
    vals = [r['id'], cats[r['cat']], r['titre'], r['cause'], r['evenement'], r['cons']['fin'], r['cons']['op'], r['cons']['rep'], r['p'], r['g']]
    for j, v in enumerate(vals, 1): ws.cell(row=row, column=j, value=v)
    ws.cell(row=row, column=11, value=f'=I{row}*J{row}')
    ws.cell(row=row, column=12, value=f'=IF(K{row}>=15,"Élevé",IF(K{row}>=6,"Modéré","Faible"))')
    ws.cell(row=row, column=13, value=f'=K{row}*10000+J{row}*1000+I{row}*100+({N+1}-ROW())')
    ws.cell(row=row, column=14, value=f'=RANK(M{row},$M$2:$M${N+1})')
    ws.cell(row=row, column=15, value=r['basis'])
    ws.cell(row=row, column=16, value=ck[r['coso']])
    ws.cell(row=row, column=17, value=r['controle'])
    ws.cell(row=row, column=18, value=actors[r['owner']])
body(ws, 2, N + 1, 18)
widths(ws, [6, 13, 30, 45, 40, 32, 32, 32, 5, 5, 9, 10, 10, 6, 14, 20, 40, 18])
color_scores(ws, f'K2:K{N+1}')
ws.freeze_panes = 'D2'
ws.cell(row=N + 3, column=1, value='Modifier P ou G recalcule automatiquement score, priorité et rang. ' + D['meta']['regleCotation'])

# Cartographie
ws = wb.create_sheet('Cartographie')
ws['A1'] = 'Cartographie qualitative P × G (cotation actuelle)'; ws['A1'].font = Font(bold=True, size=13, color=G)
ws['A2'] = 'Grille 1 : identifiants des risques par case (état à la génération). Grille 2 : nombre de risques par case (formule, se met à jour).'
def grid(top, formula):
    ws.cell(row=top, column=1, value='G ↓ / P →').font = Font(bold=True)
    for p in range(1, 6):
        c = ws.cell(row=top, column=1 + p, value=p); c.font = hdr_font; c.fill = hdr_fill; c.alignment = Alignment(horizontal='center')
    for gi, g in enumerate(range(5, 0, -1)):
        r = top + 1 + gi
        c = ws.cell(row=r, column=1, value=g); c.font = hdr_font; c.fill = hdr_fill; c.alignment = Alignment(horizontal='center')
        for p in range(1, 6):
            cell = ws.cell(row=r, column=1 + p, value=formula(p, g))
            s = p * g
            col = 'F4B6AE' if s >= 15 else ('FBDDA4' if s >= 6 else 'CDE8D4')
            cell.fill = PatternFill('solid', fgColor=col); cell.border = border
            cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        ws.row_dimensions[r].height = 42
grid(4, lambda p, g: ', '.join(x['id'] for x in D['risks'] if x['p'] == p and x['g'] == g))
grid(12, lambda p, g: f'=COUNTIFS(Registre!$I$2:$I${N+1},{p},Registre!$J$2:$J${N+1},{g})')
for c in 'ABCDEF': ws.column_dimensions[c].width = 16
ws['A19'] = 'Légende : rouge = élevé (15–25) · orange = modéré (6–12) · vert = faible (1–5).'

# Justificatifs
ws = wb.create_sheet('Justificatifs')
header(ws, 1, ['ID', 'Justification de P', 'Justification de G', 'Indices du cas liés', 'Nature'])
for i, r in enumerate(D['risks']):
    ind = '; '.join(f"Indice {x} : {D['indices'][x-1]['txt']}" for x in r['indices'])
    for j, v in enumerate([r['id'], r['justP'], r['justG'], ind, r['basis']], 1): ws.cell(row=i + 2, column=j, value=v)
body(ws, 2, N + 1, 5); widths(ws, [6, 55, 55, 70, 14])

# Cible
ws = wb.create_sheet('Cible')
header(ws, 1, ['ID', 'Risque', 'P actuel', 'G actuel', 'Score actuel', 'P cible (Hypothèse)', 'G cible (Hypothèse)', 'Score cible', 'Réduction', 'Recommandations liées'])
for i, r in enumerate(D['risks']):
    row = i + 2
    recs = ', '.join(x['id'] for x in D['recos'] if r['id'] in x['risques'])
    for j, v in enumerate([r['id'], r['titre'], r['p'], r['g']], 1): ws.cell(row=row, column=j, value=v)
    ws.cell(row=row, column=5, value=f'=C{row}*D{row}')
    ws.cell(row=row, column=6, value=r['target']['p']); ws.cell(row=row, column=7, value=r['target']['g'])
    ws.cell(row=row, column=8, value=f'=F{row}*G{row}'); ws.cell(row=row, column=9, value=f'=E{row}-H{row}'); ws.cell(row=row, column=10, value=recs)
body(ws, 2, N + 1, 10); widths(ws, [6, 50, 9, 9, 10, 14, 14, 10, 10, 24])
color_scores(ws, f'E2:E{N+1}'); color_scores(ws, f'H2:H{N+1}')

# Chaîne de recommandation
ws = wb.create_sheet('Recommandations')
header(ws, 1, ['Priorité', 'ID', 'Risques', 'Lacune COSO', 'Action proposée', 'Responsable', 'Validation', 'KPI', 'Bénéfice attendu', 'Faisabilité', 'Limites', 'Calendrier (Hypothèse)'])
for i, rc in enumerate(sorted(D['recos'], key=lambda x: x['prio'])):
    vals = [rc['prio'], rc['id'], ', '.join(rc['risques']), ck[rc['coso']], rc['action'], actors[rc['resp']], actors[rc['valide']], rc['kpi'], rc['benefice'], rc['faisabilite'], rc['limites'], rc['vague']]
    for j, v in enumerate(vals, 1): ws.cell(row=i + 2, column=j, value=v)
body(ws, 2, len(D['recos']) + 1, 12); widths(ws, [8, 7, 14, 22, 55, 18, 18, 45, 40, 28, 40, 20])

# COSO
ws = wb.create_sheet('COSO')
header(ws, 1, ['Composante', 'Question', 'Observations concrètes', 'Lacune', 'Maturité (1–4)', 'Cible (Hypothèse)'])
for i, c in enumerate(D['coso']):
    for j, v in enumerate([ck[c['k']], c['q'], '\n'.join('• ' + o for o in c['obs']), c['lacune'], c['mat'], c['cible']], 1): ws.cell(row=i + 2, column=j, value=v)
body(ws, 2, 6, 6); widths(ws, [24, 40, 75, 45, 12, 12])

# Hypothèses (usage) et traçabilité
import re as _re
def _refs(o): return sorted(set(_re.findall(r'H\d\d', json.dumps(o, ensure_ascii=False))))
usage = {h['id']: [] for h in D['hypotheses']}
for r in D['risks']:
    for h in _refs(r): usage.setdefault(h, []).append(r['id'])
for rc in D['recos']:
    for h in _refs(rc): usage.setdefault(h, []).append(rc['id'])
for c in D['coso']:
    for h in _refs(c): usage.setdefault(h, []).append(ck[c['k']])
for a in D['actors']:
    for h in _refs(a): usage.setdefault(h, []).append(a['nom'])
ws = wb.create_sheet('Hypothèses')
header(ws, 1, ['N°', 'Hypothèse', 'Utilisée dans'])
for i, h in enumerate(D['hypotheses']):
    for j, v in enumerate([h['id'], h['txt'], ', '.join(usage[h['id']]) or 'Contexte du cadrage uniquement'], 1): ws.cell(row=i + 2, column=j, value=v)
body(ws, 2, len(D['hypotheses']) + 1, 3); widths(ws, [7, 110, 40])
ws = wb.create_sheet('Traçabilité')
header(ws, 1, ['Risque', 'Titre', 'Indices du cas', 'Nature', 'Lacune COSO (composante)', 'Lacune', 'Recommandations', 'Responsable(s)', 'Hypothèses citées'])
for i, r in enumerate(D['risks']):
    rcs = [x for x in D['recos'] if r['id'] in x['risques']]
    vals = [r['id'], r['titre'], '; '.join(f"{x} — {D['indices'][x-1]['txt']}" for x in r['indices']), r['basis'], ck[r['coso']], r['lacune'], ', '.join(x['id'] for x in rcs), ', '.join(sorted({actors[x['resp']] for x in rcs})), ', '.join(_refs(r))]
    for j, v in enumerate(vals, 1): ws.cell(row=i + 2, column=j, value=v)
body(ws, 2, N + 1, 9); widths(ws, [7, 38, 55, 14, 24, 50, 16, 22, 16])

# Incidents
ws = wb.create_sheet('Suivi incidents')
header(ws, 1, ['ID', 'Date', 'Source', 'Description', 'Service', 'Criticité', 'Risque lié', 'Responsable', 'Statut', 'Prise en charge (min)', 'Cause racine', 'Action corrective', 'Échéance'])
for i, x in enumerate(D['incidents']):
    for j, v in enumerate([x['id'], x['date'], x['source'], x['desc'], x['service'], x['crit'], x['risque'], actors[x['resp']], x['statut'], x['pec'], x['cause'], x['action'], x['ech']], 1): ws.cell(row=i + 2, column=j, value=v)
body(ws, 2, len(D['incidents']) + 1, 13); widths(ws, [9, 16, 16, 45, 20, 9, 9, 16, 11, 12, 35, 35, 12])
ws.cell(row=len(D['incidents']) + 3, column=1, value='Exemples fictifs de démonstration (H13).')

# RACI
ws = wb.create_sheet('RACI')
header(ws, 1, ['Activité'] + [actors[c] for c in D['raci']['cols']] + ['Constat actuel'])
for i, r in enumerate(D['raci']['rows']):
    for j, v in enumerate([r['act']] + r['v'] + [r['constat']], 1): ws.cell(row=i + 2, column=j, value=v)
body(ws, 2, len(D['raci']['rows']) + 1, 9); widths(ws, [52, 11, 11, 11, 11, 11, 11, 11, 45])
ws.cell(row=len(D['raci']['rows']) + 3, column=1, value='R = réalise · A = approuve (un seul par ligne) · C = consulté · I = informé.')

out = os.path.join(ROOT, 'downloads/Livrable2_Registre_Risques_PayMaroc_G5.xlsx')
wb.save(out)
print('OK data.js + xlsx;', N, 'risques,', len(D['recos']), 'recommandations')
