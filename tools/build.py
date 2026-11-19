#!/usr/bin/env python3
"""Génère assets/data.js et le classeur Excel (Livrable 2) à partir de data/paymaroc.json (source unique)."""
import json, os, re
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, DoughnutChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.utils import get_column_letter as CL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, 'data/paymaroc.json'), encoding='utf-8'))

# ---------- contrôles de cohérence ----------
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
if {x for rc in D['recos'] for x in rc['risques']} != ids: errs.append('Risques sans recommandation')
if len(D['risks']) < 8 or len(D['recos']) < 5: errs.append('minimum 8 risques / 5 recommandations')
if errs: raise SystemExit('ERREURS:\n' + '\n'.join(errs))
with open(os.path.join(ROOT, 'assets/data.js'), 'w', encoding='utf-8') as f:
    f.write('/* Généré par tools/build.py — ne pas modifier à la main */\nwindow.PM = ' + json.dumps(D, ensure_ascii=False) + ';\n')

# ---------- styles ----------
G = '1F6B45'; INK = '17231D'
hdr_font = Font(bold=True, color='FFFFFF', name='Calibri'); hdr_fill = PatternFill('solid', fgColor=G)
inp_fill = PatternFill('solid', fgColor='FFF4CC')   # cellules de saisie
calc_fill = PatternFill('solid', fgColor='E8F3EC')  # cellules calculées
thin = Side(style='thin', color='C9D6CE'); border = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical='top'); center = Alignment(horizontal='center', vertical='center', wrap_text=True)
RED, AMB, GRN = 'F4B6AE', 'FBDDA4', 'CDE8D4'

def header(ws, row, cols, height=32):
    for i, c in enumerate(cols, 1):
        x = ws.cell(row=row, column=i, value=c); x.font = hdr_font; x.fill = hdr_fill; x.alignment = center; x.border = border
    ws.row_dimensions[row].height = height
def widths(ws, w):
    for i, x in enumerate(w, 1): ws.column_dimensions[CL(i)].width = x
def body(ws, r1, r2, c2, align=wrap):
    for row in ws.iter_rows(min_row=r1, max_row=r2, max_col=c2):
        for c in row: c.alignment = align; c.border = border
def zones(ws, rng):
    ws.conditional_formatting.add(rng, CellIsRule(operator='greaterThanOrEqual', formula=['15'], fill=PatternFill('solid', bgColor=RED, fgColor=RED)))
    ws.conditional_formatting.add(rng, CellIsRule(operator='between', formula=['6', '14'], fill=PatternFill('solid', bgColor=AMB, fgColor=AMB)))
    ws.conditional_formatting.add(rng, CellIsRule(operator='between', formula=['1', '5'], fill=PatternFill('solid', bgColor=GRN, fgColor=GRN)))
def okko(ws, rng):
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"OK"'], fill=PatternFill('solid', bgColor=GRN, fgColor=GRN), font=Font(bold=True, color='1B5E3A')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"KO"'], fill=PatternFill('solid', bgColor=RED, fgColor=RED), font=Font(bold=True, color='8B1E14')))
def title(ws, t, sub=None):
    ws['A1'] = t; ws['A1'].font = Font(bold=True, size=14, color=G)
    if sub: ws['A2'] = sub; ws['A2'].font = Font(italic=True, color='555555')
def setup(ws, landscape=True):
    ws.page_setup.orientation = 'landscape' if landscape else 'portrait'; ws.page_setup.paperSize = 9
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.horizontalCentered = True; ws.oddFooter.center.text = 'PayMaroc · Groupe G5 · &A · page &P/&N'

actors = {a['id']: a['nom'] for a in D['actors']}
cats = D['cats']; ck = D['cosoKeys']; R = D['risks']; N = len(R); RC = D['recos']; M = len(RC)
last = N + 1                      # dernière ligne de données du Registre
wb = Workbook(); wb.properties.title = 'PayMaroc — Classeur de gestion des risques'; wb.properties.creator = 'Groupe G5 — 5GF EMSI Tanger'
SN = ['Lisez-moi', 'Synthèse', 'Registre', 'Cartographie', 'Justificatifs', 'Cible', 'Plan', 'Recommandations', 'COSO', 'Acteurs-Risques', 'RACI', 'Suivi incidents', 'Hypothèses', 'Traçabilité', 'Contrôles']
S = {}
for i, nme in enumerate(SN): S[nme] = wb.active if i == 0 else wb.create_sheet(nme)
S['Lisez-moi'].title = 'Lisez-moi'

# ---------- Registre ----------
ws = S['Registre']
cols = ['ID', 'Catégorie', 'Risque', 'Cause', 'Événement de risque', 'Conséquence financière', 'Conséquence opérationnelle', 'Conséquence réputationnelle', 'P (1-5)', 'G (1-5)', 'Score P×G', 'Priorité', 'Clé de tri', 'Rang', 'Nature de la cotation', 'Lacune COSO (composante)', 'Mesure de contrôle associée', 'Responsable']
header(ws, 1, cols, 38)
for i, r in enumerate(R):
    row = i + 2
    vals = [r['id'], cats[r['cat']], r['titre'], r['cause'], r['evenement'], r['cons']['fin'], r['cons']['op'], r['cons']['rep'], r['p'], r['g']]
    for j, v in enumerate(vals, 1): ws.cell(row=row, column=j, value=v)
    ws.cell(row=row, column=11, value=f'=I{row}*J{row}')
    ws.cell(row=row, column=12, value=f'=IF(K{row}>=15,"Élevé",IF(K{row}>=6,"Modéré","Faible"))')
    ws.cell(row=row, column=13, value=f'=K{row}*10000+J{row}*1000+I{row}*100+({N+1}-ROW())')
    ws.cell(row=row, column=14, value=f'=RANK(M{row},$M$2:$M${last})')
    ws.cell(row=row, column=15, value=r['basis']); ws.cell(row=row, column=16, value=ck[r['coso']])
    ws.cell(row=row, column=17, value=r['controle']); ws.cell(row=row, column=18, value=actors[r['owner']])
body(ws, 2, last, 18)
for row in range(2, last + 1):
    for c in (9, 10): ws.cell(row=row, column=c).fill = inp_fill; ws.cell(row=row, column=c).alignment = center
    for c in (11, 12, 13, 14): ws.cell(row=row, column=c).fill = calc_fill; ws.cell(row=row, column=c).alignment = center
widths(ws, [6, 13, 30, 45, 40, 32, 32, 32, 8, 8, 10, 10, 10, 7, 14, 22, 40, 18])
zones(ws, f'K2:K{last}')
dv = DataValidation(type='whole', operator='between', formula1='1', formula2='5', showErrorMessage=True, errorTitle='Valeur invalide', error='P et G sont des entiers de 1 à 5.')
ws.add_data_validation(dv); dv.add(f'I2:J{last}')
ws.freeze_panes = 'D2'; ws.auto_filter.ref = f'A1:R{last}'
ws.cell(row=last + 2, column=1, value='Cellules jaunes = saisie (P, G). Cellules vertes = calculées : Score = P×G ; Priorité = seuils 6 et 15 ; Rang = classement par score, puis G, puis P, puis ordre des lignes. ' + D['meta']['regleCotation'])
setup(ws)

# ---------- Cible ----------
ws = S['Cible']
header(ws, 1, ['ID', 'Risque', 'P actuel', 'G actuel', 'Score actuel', 'P cible (Hypothèse)', 'G cible (Hypothèse)', 'Score cible', 'Réduction', 'Recommandations liées'], 38)
for i, r in enumerate(R):
    row = i + 2; rr = ', '.join(x['id'] for x in RC if r['id'] in x['risques'])
    ws.cell(row=row, column=1, value=f'=Registre!A{row}'); ws.cell(row=row, column=2, value=f'=Registre!C{row}')
    ws.cell(row=row, column=3, value=f'=Registre!I{row}'); ws.cell(row=row, column=4, value=f'=Registre!J{row}')
    ws.cell(row=row, column=5, value=f'=C{row}*D{row}')
    ws.cell(row=row, column=6, value=r['target']['p']).fill = inp_fill; ws.cell(row=row, column=7, value=r['target']['g']).fill = inp_fill
    ws.cell(row=row, column=8, value=f'=F{row}*G{row}'); ws.cell(row=row, column=9, value=f'=E{row}-H{row}'); ws.cell(row=row, column=10, value=rr)
body(ws, 2, last, 10); widths(ws, [6, 50, 9, 9, 11, 14, 14, 11, 11, 24]); zones(ws, f'E2:E{last}'); zones(ws, f'H2:H{last}')
for row in range(2, last + 1):
    for c in (6, 7): ws.cell(row=row, column=c).fill = inp_fill
ws.cell(row=last + 1, column=2, value='Total / moyenne').font = Font(bold=True)
for c, f in ((5, f'=ROUND(AVERAGE(E2:E{last}),1)'), (8, f'=ROUND(AVERAGE(H2:H{last}),1)'), (9, f'=SUM(I2:I{last})')):
    ws.cell(row=last + 1, column=c, value=f).font = Font(bold=True)
ws.freeze_panes = 'C2'; setup(ws)

# ---------- Plan (simulateur) ----------
ws = S['Plan']; title(ws, 'Simulateur de plan d\'action (illustration qualitative, hypothèse H12)',
    'Mettez 1 (actif) ou 0 (inactif) en ligne 3. Pour chaque risque, P et G avancent de leur valeur actuelle vers la cible en proportion des recommandations actives qui le couvrent.')
ws['A3'] = 'Recommandation active (1) / inactive (0) →'; ws['A3'].font = Font(bold=True)
RF = 4; r1 = 5; r2 = r1 + N - 1                      # entêtes en ligne 4, risques lignes 5..
header(ws, RF, ['ID', 'Risque', ''] + [x['id'] for x in RC] + ['Nb recos', 'Actives', 'Taux k', 'P actuel', 'G actuel', 'P cible', 'G cible', 'P plan', 'G plan', 'Score actuel', 'Score plan', 'Réduction'], 34)
c0 = 4; cM = c0 + M - 1                              # colonnes D..J
for j, x in enumerate(RC):
    c = ws.cell(row=3, column=c0 + j, value=1); c.fill = inp_fill; c.alignment = center; c.border = border; c.font = Font(bold=True)
dv2 = DataValidation(type='list', formula1='"0,1"', allow_blank=False, showErrorMessage=True, error='Saisir 0 ou 1.'); ws.add_data_validation(dv2); dv2.add(f'{CL(c0)}3:{CL(cM)}3')
cov = lambda r, x: 1 if r['id'] in x['risques'] else 0
Kc, Lc, Mc, Nc, Oc, Pc, Qc, Rc, Sc, Tc, Uc, Vc = [CL(cM + k) for k in range(1, 13)]
for i, r in enumerate(R):
    row = r1 + i; reg = i + 2
    ws.cell(row=row, column=1, value=f'=Registre!A{reg}'); ws.cell(row=row, column=2, value=f'=Registre!C{reg}')
    for j, x in enumerate(RC): ws.cell(row=row, column=c0 + j, value=cov(r, x))
    ws[f'{Kc}{row}'] = f'=SUM({CL(c0)}{row}:{CL(cM)}{row})'
    ws[f'{Lc}{row}'] = f'=SUMPRODUCT({CL(c0)}{row}:{CL(cM)}{row},${CL(c0)}$3:${CL(cM)}$3)'
    ws[f'{Mc}{row}'] = f'=IF({Kc}{row}=0,0,{Lc}{row}/{Kc}{row})'
    ws[f'{Nc}{row}'] = f'=Registre!I{reg}'; ws[f'{Oc}{row}'] = f'=Registre!J{reg}'
    ws[f'{Pc}{row}'] = f'=Cible!F{reg}'; ws[f'{Qc}{row}'] = f'=Cible!G{reg}'
    ws[f'{Rc}{row}'] = f'=ROUND({Nc}{row}+({Pc}{row}-{Nc}{row})*{Mc}{row},0)'; ws[f'{Sc}{row}'] = f'=ROUND({Oc}{row}+({Qc}{row}-{Oc}{row})*{Mc}{row},0)'
    ws[f'{Tc}{row}'] = f'={Nc}{row}*{Oc}{row}'; ws[f'{Uc}{row}'] = f'={Rc}{row}*{Sc}{row}'; ws[f'{Vc}{row}'] = f'={Tc}{row}-{Uc}{row}'
    ws[f'{Mc}{row}'].number_format = '0%'
body(ws, r1, r2, cM + 12, center)
for i in range(N): ws.cell(row=r1 + i, column=2).alignment = wrap
tot = r2 + 1
ws[f'B{tot}'] = 'Risques élevés (score ≥ 15)'; ws[f'{Tc}{tot}'] = f'=COUNTIF({Tc}{r1}:{Tc}{r2},">=15")'; ws[f'{Uc}{tot}'] = f'=COUNTIF({Uc}{r1}:{Uc}{r2},">=15")'
ws[f'B{tot+1}'] = 'Score moyen'; ws[f'{Tc}{tot+1}'] = f'=ROUND(AVERAGE({Tc}{r1}:{Tc}{r2}),1)'; ws[f'{Uc}{tot+1}'] = f'=ROUND(AVERAGE({Uc}{r1}:{Uc}{r2}),1)'
ws[f'B{tot+2}'] = 'Réduction totale des scores'; ws[f'{Vc}{tot+2}'] = f'=SUM({Vc}{r1}:{Vc}{r2})'
for rr_ in range(tot, tot + 3):
    for c in ws[rr_]: c.font = Font(bold=True)
lev = tot + 4
ws[f'A{lev}'] = 'Levier de chaque recommandation seule (réduction de score cumulée sur les risques qu\'elle couvre)'; ws[f'A{lev}'].font = Font(bold=True, color=G)
for j, x in enumerate(RC):
    c = CL(c0 + j); rg = lambda col: f'${col}${r1}:${col}${r2}'
    den = f'({rg(Kc)}+({rg(Kc)}=0))'
    ws[f'{c}{lev+1}'] = (f'=SUMPRODUCT({c}{r1}:{c}{r2},{rg(Tc)}-ROUND({rg(Nc)}+({rg(Pc)}-{rg(Nc)})/{den},0)*ROUND({rg(Oc)}+({rg(Qc)}-{rg(Oc)})/{den},0))')
    ws[f'{c}{lev}'] = x['id']; ws[f'{c}{lev}'].font = Font(bold=True); ws[f'{c}{lev}'].alignment = center
    ws[f'{c}{lev+1}'].alignment = center; ws[f'{c}{lev+1}'].fill = calc_fill; ws[f'{c}{lev+1}'].border = border
widths(ws, [6, 38, 3] + [8] * M + [9, 9, 8, 8, 8, 8, 8, 8, 8, 11, 11, 10])
zones(ws, f'{Tc}{r1}:{Tc}{r2}'); zones(ws, f'{Uc}{r1}:{Uc}{r2}')
ws.freeze_panes = f'C{RF+1}'; setup(ws)
PLAN = dict(r1=r1, r2=r2, tot=tot, lev=lev, K=Kc, T=Tc, U=Uc)

# ---------- Cartographie ----------
ws = S['Cartographie']; title(ws, 'Cartographie qualitative P × G (cotation actuelle)', 'Grille 1 : identifiants des risques par case (formules, se met à jour si P ou G changent dans Registre). Grille 2 : nombre de risques par case.')
def grid(top, fn):
    ws.cell(row=top, column=1, value='G ↓ / P →').font = Font(bold=True)
    for p in range(1, 6):
        c = ws.cell(row=top, column=1 + p, value=p); c.font = hdr_font; c.fill = hdr_fill; c.alignment = center
    for gi, g in enumerate(range(5, 0, -1)):
        r = top + 1 + gi; c = ws.cell(row=r, column=1, value=g); c.font = hdr_font; c.fill = hdr_fill; c.alignment = center
        for p in range(1, 6):
            cell = ws.cell(row=r, column=1 + p, value=fn(p, g)); s = p * g
            col = RED if s >= 15 else (AMB if s >= 6 else GRN)
            cell.fill = PatternFill('solid', fgColor=col); cell.border = border; cell.alignment = center
        ws.row_dimensions[r].height = 44
def idcell(p, g):
    parts = '&'.join(f'IF(AND(Registre!$I${r}={p},Registre!$J${r}={g}),Registre!$A${r}&" ","")' for r in range(2, last + 1))
    return f'=TRIM({parts})'
grid(4, idcell); grid(12, lambda p, g: f'=COUNTIFS(Registre!$I$2:$I${last},{p},Registre!$J$2:$J${last},{g})')
for c in 'ABCDEF': ws.column_dimensions[c].width = 17
ws['A19'] = 'Légende : rouge = élevé (15–25) · orange = modéré (6–12) · vert = faible (1–5). Le score de chaque case est P × G (règle pédagogique de classement).'
setup(ws)

# ---------- Justificatifs ----------
ws = S['Justificatifs']; header(ws, 1, ['ID', 'Justification de P', 'Justification de G', 'Indices du cas liés', 'Nature'])
for i, r in enumerate(R):
    ind = '; '.join(f"Indice {x} : {D['indices'][x-1]['txt']}" for x in r['indices'])
    for j, v in enumerate([r['id'], r['justP'], r['justG'], ind, r['basis']], 1): ws.cell(row=i + 2, column=j, value=v)
body(ws, 2, last, 5); widths(ws, [6, 55, 55, 70, 14]); ws.freeze_panes = 'B2'; setup(ws)

# ---------- Recommandations ----------
ws = S['Recommandations']; header(ws, 1, ['Priorité', 'ID', 'Risques couverts', 'Lacune COSO', 'Action proposée', 'Responsable', 'Validation', 'KPI', 'Bénéfice attendu', 'Faisabilité', 'Limites', 'Calendrier (Hypothèse)', 'Levier (Plan)'], 38)
srt = sorted(RC, key=lambda x: x['prio']); colof = {x['id']: CL(c0 + j) for j, x in enumerate(RC)}
for i, rc in enumerate(srt):
    vals = [rc['prio'], rc['id'], ', '.join(rc['risques']), ck[rc['coso']], rc['action'], actors[rc['resp']], actors[rc['valide']], rc['kpi'], rc['benefice'], rc['faisabilite'], rc['limites'], rc['vague']]
    for j, v in enumerate(vals, 1): ws.cell(row=i + 2, column=j, value=v)
    ws.cell(row=i + 2, column=13, value=f"=Plan!{colof[rc['id']]}{lev+1}")
body(ws, 2, M + 1, 13); widths(ws, [8, 7, 14, 22, 55, 18, 18, 45, 40, 28, 40, 20, 10]); ws.freeze_panes = 'C2'; setup(ws)
for row in range(2, M + 2): ws.cell(row=row, column=13).fill = calc_fill; ws.cell(row=row, column=13).alignment = center

# ---------- COSO ----------
ws = S['COSO']; header(ws, 1, ['Composante', 'Question à documenter', 'Observations concrètes (liées à PayMaroc)', 'Lacune', 'Maturité (1-4)', 'Cible (Hypothèse)', 'Écart'], 34)
for i, c in enumerate(D['coso']):
    for j, v in enumerate([ck[c['k']], c['q'], '\n'.join('• ' + o for o in c['obs']), c['lacune'], c['mat'], c['cible']], 1): ws.cell(row=i + 2, column=j, value=v)
    ws.cell(row=i + 2, column=7, value=f'=F{i+2}-E{i+2}')
body(ws, 2, 6, 7); widths(ws, [24, 40, 75, 45, 12, 12, 9])
ws['A8'] = 'Moyenne'; ws['E8'] = '=ROUND(AVERAGE(E2:E6),1)'; ws['F8'] = '=ROUND(AVERAGE(F2:F6),1)'; ws['G8'] = '=ROUND(AVERAGE(G2:G6),1)'
for c in ws[8]: c.font = Font(bold=True)
ws['A10'] = 'Échelle de maturité : 1 informel · 2 partiel · 3 défini et appliqué · 4 piloté (appréciation qualitative du groupe, hypothèse H12).'
for i in range(2, 7):
    for c in (5, 6, 7): ws.cell(row=i, column=c).alignment = center
setup(ws)

# ---------- Acteurs–Risques ----------
ws = S['Acteurs-Risques']; title(ws, 'Carte acteurs–risques', 'P = pilote du risque · S = source (contribue à la cause) · I = impacté. Les totaux par acteur sont calculés.')
header(ws, 3, ['Acteur', 'Type'] + [r['id'] for r in R] + ['Pilote (P)', 'Source (S)', 'Impacté (I)'], 30)
for i, a in enumerate(D['actors']):
    row = 4 + i; ws.cell(row=row, column=1, value=a['nom']); ws.cell(row=row, column=2, value='Interne' if a['type'] == 'int' else 'Externe')
    for j, r in enumerate(R):
        v = 'P' if r['owner'] == a['id'] else 'S' if a['id'] in r['sources'] else 'I' if a['id'] in r['impacted'] else ''
        ws.cell(row=row, column=3 + j, value=v)
    c1, c2 = CL(3), CL(2 + N)
    for k, lt in enumerate('PSI'): ws.cell(row=row, column=3 + N + k, value=f'=COUNTIF({c1}{row}:{c2}{row},"{lt}")')
body(ws, 4, 3 + len(D['actors']), 2 + N + 3, center)
for i in range(len(D['actors'])): ws.cell(row=4 + i, column=1).alignment = wrap
rng = f'C4:{CL(2+N)}{3+len(D["actors"])}'
ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"P"'], fill=PatternFill('solid', bgColor='9FD3B3', fgColor='9FD3B3'), font=Font(bold=True)))
ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"S"'], fill=PatternFill('solid', bgColor=RED, fgColor=RED)))
ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"I"'], fill=PatternFill('solid', bgColor='D9E2F3', fgColor='D9E2F3')))
widths(ws, [28, 9] + [6] * N + [11, 11, 11]); ws.freeze_panes = 'C4'
rowc = 5 + len(D['actors']); ws.cell(row=rowc, column=1, value='Risques pilotés par un acteur interne').font = Font(bold=True)
ws.cell(row=rowc, column=3 + N, value=f'=SUMPRODUCT((B4:B{3+len(D["actors"])}="Interne")*{CL(3+N)}4:{CL(3+N)}{3+len(D["actors"])})')
ws.cell(row=rowc + 2, column=1, value='Conflits d\'objectifs').font = Font(bold=True, color=G)
header(ws, rowc + 3, ['#', 'Entre', 'Nature du conflit'], 24)
for i, k in enumerate(D['conflits']):
    r_ = rowc + 4 + i; ws.cell(row=r_, column=1, value=k['id']); ws.cell(row=r_, column=2, value=' ↔ '.join(actors[x] for x in k['entre'])); ws.cell(row=r_, column=3, value=k['txt'] + ' (' + ', '.join(k['risques']) + ')')
    ws.merge_cells(start_row=r_, start_column=3, end_row=r_, end_column=2 + N + 3); ws.cell(row=r_, column=3).alignment = wrap; ws.cell(row=r_, column=2).alignment = wrap; ws.row_dimensions[r_].height = 32
setup(ws)

# ---------- RACI ----------
ws = S['RACI']; header(ws, 1, ['Activité / décision'] + [actors[c] for c in D['raci']['cols']] + ['Constat actuel', 'Contrôle : un seul A', 'Contrôle : au moins un R'], 40)
for i, r in enumerate(D['raci']['rows']):
    row = i + 2
    for j, v in enumerate([r['act']] + r['v'] + [r['constat']], 1): ws.cell(row=row, column=j, value=v)
    cc = D['raci']['cols']; a, z = CL(2), CL(1 + len(cc))
    ws.cell(row=row, column=3 + len(cc), value=f'=IF(COUNTIF({a}{row}:{z}{row},"A*")=1,"OK","KO")')
    ws.cell(row=row, column=4 + len(cc), value=f'=IF(COUNTIF({a}{row}:{z}{row},"*R*")>=1,"OK","KO")')
nr = len(D['raci']['rows']); body(ws, 2, nr + 1, 4 + len(D['raci']['cols']))
for i in range(nr):
    for j in range(2, 2 + len(D['raci']['cols'])): ws.cell(row=2 + i, column=j).alignment = center
    for j in (3 + len(D['raci']['cols']) - 0, 4 + len(D['raci']['cols'])): ws.cell(row=2 + i, column=j).alignment = center
okko(ws, f'{CL(3+len(D["raci"]["cols"]))}2:{CL(4+len(D["raci"]["cols"]))}{nr+1}')
widths(ws, [52] + [11] * len(D['raci']['cols']) + [45, 14, 14]); ws.freeze_panes = 'B2'
ws.cell(row=nr + 3, column=1, value='R = réalise · A = approuve (un seul par ligne) · C = consulté · I = informé. Le prestataire n\'est jamais décideur.'); setup(ws)

# ---------- Suivi incidents ----------
ws = S['Suivi incidents']; header(ws, 1, ['ID', 'Date', 'Source', 'Description', 'Service', 'Criticité', 'Risque lié', 'Responsable', 'Statut', 'Prise en charge (min)', 'Cause racine', 'Action corrective', 'Échéance'], 38)
for i, x in enumerate(D['incidents']):
    for j, v in enumerate([x['id'], x['date'], x['source'], x['desc'], x['service'], x['crit'], x['risque'], actors[x['resp']], x['statut'], x['pec'], x['cause'], x['action'], x['ech']], 1): ws.cell(row=i + 2, column=j, value=v)
ni = len(D['incidents']); body(ws, 2, ni + 1, 13)
dv3 = DataValidation(type='list', formula1='"Ouvert,En cours,Escaladé,Clôturé"', showErrorMessage=True); ws.add_data_validation(dv3); dv3.add(f'I2:I{ni+30}')
dv4 = DataValidation(type='list', formula1='"C1,C2,C3,C4"', showErrorMessage=True); ws.add_data_validation(dv4); dv4.add(f'F2:F{ni+30}')
widths(ws, [9, 16, 16, 45, 20, 9, 9, 16, 11, 12, 35, 35, 12, 3, 30, 10]); ws.freeze_panes = 'B2'
ws['O1'] = 'Indicateurs (calculés)'; ws['O1'].font = hdr_font; ws['O1'].fill = hdr_fill; ws['P1'].fill = hdr_fill
rngF, rngI, rngJ = f'F2:F{ni+30}', f'I2:I{ni+30}', f'J2:J{ni+30}'
for k, (lab, f) in enumerate([('Incidents suivis', f'=COUNTA({rngF})'), ('Non clos', f'=COUNTIF({rngI},"<>Clôturé")-COUNTBLANK({rngI})'), ('C1/C2 non clos', f'=COUNTIFS({rngF},"C1",{rngI},"<>Clôturé")+COUNTIFS({rngF},"C2",{rngI},"<>Clôturé")'),
    ('Critiques (C1)', f'=COUNTIF({rngF},"C1")'), ('Prise en charge moyenne (min)', f'=IFERROR(ROUND(AVERAGEIF({rngJ},">0"),0),0)'), ('Clôturés', f'=COUNTIF({rngI},"Clôturé")')]):
    ws.cell(row=2 + k, column=15, value=lab).border = border; c = ws.cell(row=2 + k, column=16, value=f); c.fill = calc_fill; c.border = border; c.alignment = center
ws.cell(row=ni + 3, column=1, value='Exemples fictifs de démonstration (H13). Ajoutez vos incidents sous le tableau : les indicateurs se mettent à jour.'); setup(ws)

# ---------- Hypothèses / Traçabilité ----------
def _refs(o): return sorted(set(re.findall(r'H\d\d', json.dumps(o, ensure_ascii=False))))
usage = {h['id']: [] for h in D['hypotheses']}
for r in R:
    for h in _refs(r): usage.setdefault(h, []).append(r['id'])
for rc in RC:
    for h in _refs(rc): usage.setdefault(h, []).append(rc['id'])
for c in D['coso']:
    for h in _refs(c): usage.setdefault(h, []).append(ck[c['k']])
for a in D['actors']:
    for h in _refs(a): usage.setdefault(h, []).append(a['nom'])
ws = S['Hypothèses']; header(ws, 1, ['N°', 'Hypothèse (information fictive ajoutée par le groupe)', 'Utilisée dans', 'Nb usages'])
for i, h in enumerate(D['hypotheses']):
    for j, v in enumerate([h['id'], h['txt'], ', '.join(usage[h['id']]) or 'Contexte du cadrage uniquement'], 1): ws.cell(row=i + 2, column=j, value=v)
    ws.cell(row=i + 2, column=4, value=len(usage[h['id']]))
body(ws, 2, len(D['hypotheses']) + 1, 4); widths(ws, [7, 105, 45, 10]); setup(ws)
ws = S['Traçabilité']; header(ws, 1, ['Risque', 'Titre', 'Indices du cas', 'Nature', 'Lacune COSO (composante)', 'Lacune', 'Recommandations', 'Responsable(s)', 'Hypothèses citées'], 34)
for i, r in enumerate(R):
    rcs = [x for x in RC if r['id'] in x['risques']]
    vals = [r['id'], r['titre'], '; '.join(f"{x} — {D['indices'][x-1]['txt']}" for x in r['indices']), r['basis'], ck[r['coso']], r['lacune'], ', '.join(x['id'] for x in rcs), ', '.join(sorted({actors[x['resp']] for x in rcs})), ', '.join(_refs(r))]
    for j, v in enumerate(vals, 1): ws.cell(row=i + 2, column=j, value=v)
body(ws, 2, last, 9); widths(ws, [7, 38, 55, 14, 24, 50, 16, 22, 16]); ws.freeze_panes = 'C2'; setup(ws)

# ---------- Contrôles ----------
ws = S['Contrôles']; title(ws, 'Contrôles de cohérence du classeur', 'Chaque ligne est une formule : OK si le critère est respecté. Elle se met à jour si vous modifiez le classeur.')
header(ws, 3, ['#', 'Contrôle', 'Résultat', 'Formule de contrôle'], 28)
Rg = lambda col: f'Registre!{col}2:{col}{last}'
checks = [
    ('Au moins 8 risques au registre', f'=IF(COUNTA({Rg("A")})>=8,"OK","KO")'),
    ('Cause, événement et 3 conséquences renseignés pour chaque risque', f'=IF(COUNTBLANK(Registre!D2:H{last})=0,"OK","KO")'),
    ('P et G sont des entiers entre 1 et 5', f'=IF(AND(MIN(Registre!I2:J{last})>=1,MAX(Registre!I2:J{last})<=5),"OK","KO")'),
    ('Les rangs sont uniques (départage complet)', f'=IF(SUMPRODUCT(1/COUNTIF({Rg("N")},{Rg("N")}))=ROWS({Rg("N")}),"OK","KO")'),
    ('Score = P × G pour chaque risque', f'=IF(SUMPRODUCT(--({Rg("K")}<>{Rg("I")}*{Rg("J")}))=0,"OK","KO")'),
    ('Au moins 5 recommandations', f'=IF(COUNTA(Recommandations!B2:B{M+1})>=5,"OK","KO")'),
    ('Chaque risque est couvert par au moins une recommandation', f'=IF(COUNTIF(Plan!{Kc}{r1}:{Kc}{r2},0)=0,"OK","KO")'),
    ('Cinq composantes COSO documentées', '=IF(COUNTA(COSO!A2:A6)=5,"OK","KO")'),
    ('RACI : un seul A et au moins un R par activité', f'=IF(COUNTIF(RACI!{CL(3+len(D["raci"]["cols"]))}2:{CL(4+len(D["raci"]["cols"]))}{nr+1},"KO")=0,"OK","KO")'),
    ('Au moins une hypothèse déclarée', f'=IF(COUNTA(Hypothèses!A2:A{len(D["hypotheses"])+1})>=1,"OK","KO")'),
    ('Les trois catégories (O, F, C) sont représentées', f'=IF(AND(COUNTIF({Rg("B")},"Opérationnel")>0,COUNTIF({Rg("B")},"Financier")>0,COUNTIF({Rg("B")},"Conformité")>0),"OK","KO")'),
]
for i, (t, f) in enumerate(checks):
    row = 4 + i; ws.cell(row=row, column=1, value=i + 1); ws.cell(row=row, column=2, value=t); ws.cell(row=row, column=3, value=f); ws.cell(row=row, column=4, value=f[1:])
body(ws, 4, 3 + len(checks), 4)
for i in range(len(checks)): ws.cell(row=4 + i, column=3).alignment = center; ws.cell(row=4 + i, column=4).font = Font(name='Consolas', size=9, color='555555')
okko(ws, f'C4:C{3+len(checks)}')
rt = 5 + len(checks); ws.cell(row=rt, column=2, value='Résultat global').font = Font(bold=True)
ws.cell(row=rt, column=3, value=f'=IF(COUNTIF(C4:C{3+len(checks)},"KO")=0,"OK","KO")').alignment = center; okko(ws, f'C{rt}:C{rt}'); ws.cell(row=rt, column=3).font = Font(bold=True)
widths(ws, [5, 66, 12, 100]); setup(ws)

# ---------- Synthèse ----------
ws = S['Synthèse']; title(ws, 'PayMaroc — Synthèse des risques', 'Tout est calculé à partir des feuilles Registre, COSO, Suivi incidents. Modifiez P ou G dans Registre : cette page se met à jour.')
header(ws, 3, ['Indicateur', 'Valeur', 'Lecture'], 26)
Kr = Rg('K'); Or = Rg('O')
kp = [('Risques au registre', f'=COUNTA({Rg("A")})', 'Minimum demandé : 8'),
      ('Risques élevés (15–25)', f'=COUNTIF({Kr},">=15")', 'Action immédiate, suivi Direction'),
      ('Risques modérés (6–12)', f'=COUNTIFS({Kr},">=6",{Kr},"<15")', 'Plan d\'action, suivi par le pilote'),
      ('Risques faibles (1–5)', f'=COUNTIF({Kr},"<6")', 'Surveillance périodique'),
      ('Score P×G moyen', f'=ROUND(AVERAGE({Kr}),1)', 'Indicateur de lecture, pas une perte attendue'),
      ('Faits du cas / Inférences', f'=COUNTIF({Or},"Fait du cas")&" / "&COUNTIF({Or},"Inférence")', 'Provenance de la cotation'),
      ('Maturité COSO moyenne (actuelle)', '=COSO!E8', 'Sur 4 ; échelle qualitative'),
      ('Maturité COSO cible (hypothèse)', '=COSO!F8', 'Objectif à six mois'),
      ('Score moyen après plan complet', f'=Cible!H{last+1}', 'Cotation cible (hypothèse H12)'),
      ('Incidents non clos (exemples)', "='Suivi incidents'!P3", 'Exemples fictifs H13'),
      ('Contrôles de cohérence', f'=Contrôles!C{rt}', 'Voir la feuille Contrôles')]
for i, (a, f, l) in enumerate(kp):
    row = 4 + i; ws.cell(row=row, column=1, value=a); c = ws.cell(row=row, column=2, value=f); c.fill = calc_fill; c.alignment = center; c.font = Font(bold=True); ws.cell(row=row, column=3, value=l)
body(ws, 4, 3 + len(kp), 3)
for i in range(len(kp)): ws.cell(row=4 + i, column=2).alignment = center
okko(ws, f'B{3+len(kp)}:B{3+len(kp)}')
z0 = 5 + len(kp)
ws.cell(row=z0, column=1, value='Répartition par niveau').font = Font(bold=True, color=G)
for k, (lab, r_) in enumerate([('Élevé', 5), ('Modéré', 6), ('Faible', 7)]):
    ws.cell(row=z0 + 1 + k, column=1, value=lab); ws.cell(row=z0 + 1 + k, column=2, value=f'=B{r_}').alignment = center
body(ws, z0 + 1, z0 + 3, 2)
c0_ = z0 + 5
ws.cell(row=c0_, column=1, value='Par catégorie').font = Font(bold=True, color=G)
header(ws, c0_ + 1, ['Catégorie', 'Nombre', 'Score moyen', 'Dont élevés'], 22)
for k, (key, nm) in enumerate(cats.items()):
    r_ = c0_ + 2 + k; ws.cell(row=r_, column=1, value=nm)
    ws.cell(row=r_, column=2, value=f'=COUNTIF({Rg("B")},A{r_})'); ws.cell(row=r_, column=3, value=f'=IFERROR(ROUND(AVERAGEIF({Rg("B")},A{r_},{Kr}),1),0)'); ws.cell(row=r_, column=4, value=f'=COUNTIFS({Rg("B")},A{r_},{Kr},">=15")')
body(ws, c0_ + 2, c0_ + 4, 4, center); 
t0 = c0_ + 7
ws.cell(row=t0, column=1, value='Classement : les 5 risques prioritaires').font = Font(bold=True, color=G)
header(ws, t0 + 1, ['Rang', 'ID', 'Risque', 'Score'], 22)
for k in range(5):
    r_ = t0 + 2 + k; ws.cell(row=r_, column=1, value=k + 1)
    ws.cell(row=r_, column=2, value=f'=INDEX({Rg("A")},MATCH(A{r_},{Rg("N")},0))'); ws.cell(row=r_, column=3, value=f'=INDEX({Rg("C")},MATCH(A{r_},{Rg("N")},0))'); ws.cell(row=r_, column=4, value=f'=INDEX({Kr},MATCH(A{r_},{Rg("N")},0))')
body(ws, t0 + 2, t0 + 6, 4); zones(ws, f'D{t0+2}:D{t0+6}')
for k in range(5):
    for c in (1, 2, 4): ws.cell(row=t0 + 2 + k, column=c).alignment = center
widths(ws, [38, 16, 52, 14])
ch = DoughnutChart(); ch.title = 'Risques par niveau'; ch.holeSize = 55
ch.add_data(Reference(ws, min_col=2, min_row=z0 + 1, max_row=z0 + 3), titles_from_data=False); ch.set_categories(Reference(ws, min_col=1, min_row=z0 + 1, max_row=z0 + 3))
ch.dataLabels = DataLabelList(); ch.dataLabels.showVal = True; ch.dataLabels.showSerName = False; ch.dataLabels.showCatName = False; ch.dataLabels.showLegendKey = False; ch.dataLabels.showPercent = False; ch.height = 7.5; ch.width = 10
from openpyxl.chart.series import DataPoint
for idx, col in enumerate([ 'C2392B', 'E0A030', '3A9A62']):
    pt = DataPoint(idx=idx); pt.graphicalProperties.solidFill = col; ch.series[0].dPt.append(pt)
ws.add_chart(ch, 'F3')
bc = BarChart(); bc.type = 'bar'; bc.title = 'Score P×G par risque'; bc.style = 10; bc.height = 9.5; bc.width = 17
bc.add_data(Reference(S['Registre'], min_col=11, min_row=1, max_row=last), titles_from_data=True); bc.set_categories(Reference(S['Registre'], min_col=1, min_row=2, max_row=last))
bc.legend = None; bc.y_axis.scaling.min = 0; bc.y_axis.scaling.max = 25; bc.series[0].graphicalProperties.solidFill = G; bc.dataLabels = DataLabelList(); bc.dataLabels.showVal = True; bc.dataLabels.showSerName = False; bc.dataLabels.showCatName = False; bc.dataLabels.showLegendKey = False; bc.dataLabels.showPercent = False
ws.add_chart(bc, 'F20')
bc2 = BarChart(); bc2.type = 'col'; bc2.title = 'Score actuel et score cible (hypothèse H12)'; bc2.height = 8.5; bc2.width = 17; bc2.grouping = 'clustered'
cb = S['Cible']
bc2.add_data(Reference(cb, min_col=5, min_row=1, max_row=last), titles_from_data=True); bc2.add_data(Reference(cb, min_col=8, min_row=1, max_row=last), titles_from_data=True); bc2.set_categories(Reference(cb, min_col=1, min_row=2, max_row=last))
bc2.series[0].graphicalProperties.solidFill = 'C2392B'; bc2.series[1].graphicalProperties.solidFill = '3A9A62'; bc2.y_axis.scaling.min = 0
ws.add_chart(bc2, 'F40')
setup(ws)

# ---------- Lisez-moi ----------
# --- logo (excel_logo) : 3 lignes réservées en tête de la feuille Lisez-moi ---
ws = S['Lisez-moi']; T = 3
for r_ in range(1, T + 1): ws.row_dimensions[r_].height = 22
ws.cell(row=1 + T, column=1, value='PayMaroc — Classeur de gestion des risques (Livrable 2)').font = Font(bold=True, size=14, color=G)
c_ = ws.cell(row=2 + T, column=1, value='Groupe G5 — BENCHRIF Mohamed Youssef, ABERCHAN Youssef — 5GF — EMSI Tanger — ' + D['meta']['professeur']); c_.font = Font(italic=True, color='555555')
ws.cell(row=4 + T, column=1, value='Comment utiliser ce classeur').font = Font(bold=True, color=G, size=12)
guide = ['Saisissez uniquement dans les cellules JAUNES (P et G du Registre, cibles de la feuille Cible, activation des recommandations dans Plan).',
         'Les cellules VERTES sont des formules : ne les écrasez pas. Tout le reste du classeur (Synthèse, Cartographie, Cible, Plan, Contrôles) se met à jour.',
         'Règle : ' + D['meta']['regleCotation'], 'Seuils : ' + D['meta']['bareme'] + '. ' + D['meta']['departage'],
         'Périmètre : ' + D['meta']['horsPerimetre'], 'Toute information complémentaire (volumes, délais, effectifs) est une hypothèse fictive, listée dans la feuille Hypothèses.']
for i, t in enumerate(guide):
    c = ws.cell(row=5 + T + i, column=1, value='• ' + t); ws.merge_cells(start_row=5 + T + i, start_column=1, end_row=5 + T + i, end_column=3); c.alignment = wrap; ws.row_dimensions[5 + T + i].height = 32
s0 = 5 + T + len(guide) + 1
ws.cell(row=s0, column=1, value='Sommaire des feuilles').font = Font(bold=True, color=G, size=12)
header(ws, s0 + 1, ['Feuille', 'Contenu', 'Type'], 22)
desc = {'Synthèse': ('Indicateurs clés, répartition par niveau et par catégorie, top 5, graphiques.', 'Calculée'), 'Registre': ('Les 11 risques : cause → événement → conséquences, P, G, score, priorité, rang, contrôle, responsable.', 'Saisie + calcul'),
        'Cartographie': ('Matrice P × G dynamique (identifiants par case) et nombre de risques par case.', 'Calculée'), 'Justificatifs': ('Justification de chaque P et G, indices du cas, nature (fait ou inférence).', 'Texte'),
        'Cible': ('Cotation actuelle et cible après actions (hypothèse H12), réduction.', 'Saisie + calcul'), 'Plan': ('Simulateur : activer des recommandations (0/1) et voir les scores évoluer ; levier de chaque recommandation.', 'Saisie + calcul'),
        'Recommandations': ('Chaîne risque → COSO → action → responsable → KPI, bénéfice, faisabilité, limites, calendrier.', 'Texte + levier'), 'COSO': ('Diagnostic des 5 composantes : observations, lacunes, maturité actuelle et cible.', 'Texte + calcul'),
        'Acteurs-Risques': ('Carte acteurs–risques (P/S/I) avec totaux, et conflits d\'objectifs.', 'Calculée'), 'RACI': ('Matrice des responsabilités avec contrôle automatique (un seul A, au moins un R).', 'Texte + contrôle'),
        'Suivi incidents': ('Tableau de suivi des incidents (exemples) et indicateurs calculés.', 'Saisie + calcul'), 'Hypothèses': ('Toutes les hypothèses fictives et leur usage dans le dossier.', 'Texte'),
        'Traçabilité': ('Chaîne indice → risque → lacune COSO → recommandation → responsable.', 'Texte'), 'Contrôles': ('11 contrôles de cohérence en formules (OK / KO).', 'Calculée')}
for i, nme in enumerate(SN[1:]):
    r_ = s0 + 2 + i; c = ws.cell(row=r_, column=1, value=nme); c.hyperlink = f"#'{nme}'!A1"; c.font = Font(color='0563C1', underline='single')
    ws.cell(row=r_, column=2, value=desc[nme][0]); ws.cell(row=r_, column=3, value=desc[nme][1])
body(ws, s0 + 2, s0 + 1 + len(SN) - 1, 3)
lg = s0 + len(SN) + 2
ws.cell(row=lg, column=1, value='Légende des couleurs').font = Font(bold=True, color=G, size=12)
for k, (lab, col) in enumerate([('Saisie', 'FFF4CC'), ('Calculé', 'E8F3EC'), ('Élevé (15–25)', RED), ('Modéré (6–12)', AMB), ('Faible (1–5)', GRN)]):
    c = ws.cell(row=lg + 1 + k, column=1, value=lab); c.fill = PatternFill('solid', fgColor=col); c.border = border
widths(ws, [24, 110, 18]); setup(ws, False)

from openpyxl.drawing.image import Image as XLImage
img = XLImage(os.path.join(ROOT, 'assets/logo-horizontal.png')); img.width, img.height = 292, 56; img.anchor = 'A1'; S['Lisez-moi'].add_image(img)
S['Synthèse'].row_dimensions[1].height = 34
mk = XLImage(os.path.join(ROOT, 'assets/logo-192.png')); mk.width, mk.height = 40, 40; mk.anchor = 'D1'; S['Synthèse'].add_image(mk)
# --- pictogramme sur les feuilles à titre libre (excel_logo2) ---
for _name, _cell in (('Cartographie', 'G1'), ('Plan', 'M1'), ('Acteurs-Risques', 'N1'), ('Contrôles', 'C1')):
    S[_name].row_dimensions[1].height = 34
    _im = XLImage(os.path.join(ROOT, 'assets/logo-192.png')); _im.width, _im.height = 40, 40; _im.anchor = _cell; S[_name].add_image(_im)
out = os.path.join(ROOT, 'downloads/Livrable2_Registre_Risques_PayMaroc_G5.xlsx'); wb.save(out)
print('OK data.js + xlsx;', N, 'risques,', M, 'recommandations,', len(SN), 'feuilles')
