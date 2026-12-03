#!/usr/bin/env python3
"""Génère downloads/Livrable5_Presentation_PayMaroc_G5.pptx (12 diapositives, notes orateur) à partir du site."""
import json, sys, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

src = sys.argv[1] if len(sys.argv) > 1 else '/tmp/pptx_build'
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'downloads/Livrable5_Presentation_PayMaroc_G5.pptx')
I = json.load(open(f'{src}/info.json', encoding='utf-8')); D = I['D']; M = D['meta']; CK = D['cosoKeys']
A = {a['id']: a['nom'] for a in D['actors']}
rgb = lambda h: RGBColor.from_string(h)
GREEN, INK, MUTED, LINE, TINT = rgb('1F6B45'), rgb('17231D'), rgb('6B7B72'), rgb('D8E2DC'), rgb('E4F1E9')
ZC = {'hi': ('F9DCD8', 'C2392B'), 'mid': ('FBEBC8', 'B9770E'), 'lo': ('D7EDDF', '2D7D4F')}
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
blank = prs.slide_layouts[6]

from lxml import etree
def add_master_logo(prs, path, x, y, w, h):
    """Insère une image dans le masque des diapositives : elle apparaît sur toutes les mises en page et reste déplaçable depuis Affichage > Masque des diapositives."""
    master = prs.slide_master
    _, rid = master.part.get_or_add_image_part(path)
    tree = master.shapes._spTree
    ids = [int(e.get('id')) for e in tree.iter() if e.tag.endswith('}cNvPr') and (e.get('id') or '').isdigit()]
    nid = max(ids or [1]) + 1
    ns = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    xml = (f'<p:pic {ns}><p:nvPicPr><p:cNvPr id="{nid}" name="Logo PayMaroc" descr="Logo PayMaroc"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr userDrawn="1"/></p:nvPicPr>'
           f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
           f'<p:spPr><a:xfrm><a:off x="{int(Inches(x))}" y="{int(Inches(y))}"/><a:ext cx="{int(Inches(w))}" cy="{int(Inches(h))}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')
    tree.append(etree.fromstring(xml))
add_master_logo(prs, os.path.join(ASSETS, 'logo-192.png'), 12.35, 0.32, 0.5, 0.5)
W, H = 13.333, 7.5

def tb(s, x, y, w, h, text='', size=14, bold=False, color=INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    t = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = t.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]; p.alignment = align; r = p.add_run(); r.text = text; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = 'Calibri'
    return t
def para(tf, text, size=14, bold=False, color=INK, space=4, first=False, bullet=False):
    p = tf.paragraphs[0] if first else tf.add_paragraph(); p.space_after = Pt(space)
    r = p.add_run(); r.text = ('• ' if bullet else '') + text; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = 'Calibri'; return p
def box(s, x, y, w, h, fill=TINT, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    b = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h)); b.fill.solid(); b.fill.fore_color.rgb = fill
    if line: b.line.color.rgb = line; b.line.width = Pt(1)
    else: b.line.fill.background()
    b.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: b.adjustments[0] = 0.06
    return b
def base(i, kick, title):
    s = prs.slides.add_slide(blank); sl = I['slides'][i]
    tb(s, 0.6, 0.35, 10, 0.3, kick.upper(), 11, False, MUTED)
    tb(s, 0.6, 0.65, 12.1, 0.8, title, 28, True, GREEN)
    ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(1.4), Inches(1.2), Inches(0.05)); ln.fill.solid(); ln.fill.fore_color.rgb = GREEN; ln.line.fill.background()
    tb(s, 0.6, 7.05, 9, 0.3, f"{M['ecole']} · {M['titre']} · Groupe {M['groupe']}", 9, False, MUTED)
    tb(s, 11.2, 7.05, 1.6, 0.3, f"{i + 1} / 12 · {sl['who']}", 9, False, MUTED, PP_ALIGN.RIGHT)
    s.notes_slide.notes_text_frame.text = f"{sl['who']} (~{sl['sec']} s) — {sl['notes']}"
    return s
def pic(s, path, x, y, maxw, maxh):
    w, h = Image.open(path).size; r = min(maxw / w, maxh / h); s.shapes.add_picture(path, Inches(x), Inches(y), Inches(w * r), Inches(h * r))
def table(s, x, y, w, head, rows, widths, size=10, rowh=0.3, colorcol=None):
    n = len(rows) + 1; gt = s.shapes.add_table(n, len(head), Inches(x), Inches(y), Inches(w), Inches(rowh * n)); t = gt.table
    tot = sum(widths)
    for i, cw in enumerate(widths): t.columns[i].width = Inches(w * cw / tot)
    def setc(c, text, bold=False, color=INK, fill=None, align=PP_ALIGN.LEFT):
        c.text = ''; tf = c.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]; p.alignment = align
        r = p.add_run(); r.text = str(text); r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = 'Calibri'
        c.margin_left = c.margin_right = Inches(0.06); c.margin_top = c.margin_bottom = Inches(0.025); c.vertical_anchor = MSO_ANCHOR.MIDDLE
        c.fill.solid(); c.fill.fore_color.rgb = fill or rgb('FFFFFF')
    for j, h in enumerate(head): setc(t.cell(0, j), h, True, rgb('FFFFFF'), GREEN)
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row):
            fill = rgb('F4F8F5') if i % 2 == 0 else None; col = INK; bold = False; al = PP_ALIGN.LEFT
            if isinstance(v, tuple): v, fill_hex, col_hex = v; fill = rgb(fill_hex); col = rgb(col_hex); bold = True; al = PP_ALIGN.CENTER
            setc(t.cell(i, j), v, bold, col, fill, al)
        t.rows[i].height = Inches(rowh)
    t.rows[0].height = Inches(rowh)
    return t

R = I['ranked']
# 1 Titre
s = prs.slides.add_slide(blank); sl = I['slides'][0]
s._element.set('showMasterSp', '0')
bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.5)); bg.fill.solid(); bg.fill.fore_color.rgb = GREEN; bg.line.fill.background()
s.shapes.add_picture(os.path.join(ASSETS, 'logo-horizontal.png'), Inches(4.65), Inches(0.75), Inches(4.0), Inches(0.768))
tb(s, 1, 1.9, 11.3, 0.4, f"{M['ecole']} · {M['filiere']} · Contrôle continu intégré".upper(), 12, False, MUTED, PP_ALIGN.CENTER)
tb(s, 1, 2.5, 11.3, 1.6, M['titre'], 40, True, GREEN, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
tb(s, 1, 4.2, 11.3, 0.5, f"Cas {M['organisation']} · {M['sujet']} · Groupe {M['groupe']}", 20, False, INK, PP_ALIGN.CENTER)
tb(s, 1, 4.9, 11.3, 0.5, ' · '.join(M['membres']), 18, True, INK, PP_ALIGN.CENTER)
tb(s, 1, 5.6, 11.3, 0.4, f"{M['professeur']} · {M['annee']}", 13, False, MUTED, PP_ALIGN.CENTER)
s.notes_slide.notes_text_frame.text = f"{sl['who']} (~{sl['sec']} s) — {sl['notes']}"

# 2 Contexte
s = base(1, '1 · Contexte', 'Une fintech qui grandit plus vite que ses contrôles')
b = box(s, 0.65, 1.7, 12.0, 0.75); tb(s, 0.8, 1.75, 11.7, 0.65, M['problematique'], 16, True, INK, anchor=MSO_ANCHOR.MIDDLE)
for k, ind in enumerate(D['indices']):
    x = 0.65 + (k % 2) * 6.1; y = 2.7 + (k // 2) * 1.35
    box(s, x, y, 5.9, 1.15, rgb('FFFFFF'), LINE); tb(s, x + 0.1, y + 0.1, 0.6, 0.9, str(ind['id']), 28, True, GREEN, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, x + 0.75, y + 0.1, 5.0, 0.95, ind['txt'], 15, False, INK, anchor=MSO_ANCHOR.MIDDLE)

# 3 Méthode
s = base(2, '2 · Méthode', 'Qualitative, bornée, honnête')
nf = sum(1 for r in D['risks'] if r['basis'] == 'Fait du cas'); ni = len(D['risks']) - nf
t = tb(s, 0.65, 1.7, 6.0, 4.5, '', 16); tf = t.text_frame
para(tf, 'Démarche', 16, True, GREEN, first=True)
para(tf, 'Cadrage → 11 risques → typologie → cotation → acteurs → COSO → recommandations', 15, space=12)
para(tf, 'Barème', 16, True, GREEN); para(tf, f"P × G, de 1 à 5 · {M['bareme']}", 15, space=12)
para(tf, 'Périmètre', 16, True, GREEN); para(tf, 'Contrôle interne (séances 1–7) et gestion des risques financiers (séances 1–4)', 15)
box(s, 6.9, 1.7, 5.75, 1.5); tb(s, 7.05, 1.75, 5.45, 1.4, M['regleCotation'], 14, False, INK, anchor=MSO_ANCHOR.MIDDLE)
t = tb(s, 6.9, 3.5, 5.75, 3, '', 16); tf = t.text_frame
para(tf, f"{len(D['hypotheses'])} hypothèses fictives déclarées (effectifs, volumes, SLA, délais), repérées « Hypothèse ».", 15, first=True, space=10)
para(tf, f"{nf} risques « Fait du cas » · {ni} « Inférence » (aucun indice direct, probabilité cotée prudemment).", 15, space=10)
para(tf, f"Calculs reproduits par formules dans le classeur Excel : {I['xl']['sheets']} feuilles, {I['xl']['ctlOk']} contrôles de cohérence OK.", 14, True, GREEN)

# 4 Registre
s = base(3, '3 · Risques', 'Cause → événement → conséquences, sur 11 risques')
rows = [[r['id'], r['titre'], r['cat'], (f"{r['p']}×{r['g']} = {r['s']}", *ZC[r['z']])] for r in R]
table(s, 0.65, 1.7, 12.0, ['ID', 'Risque', 'Catégorie', 'P × G'], rows, [0.7, 7, 1.8, 1.5], 13, 0.4)

# 5 Cartographie
s = base(4, '3 · Risques', 'Quatre priorités émergent'); pic(s, f'{src}/heatmap.png', 0.65, 1.7, 7.4, 5.0)
t = tb(s, 8.4, 1.8, 4.3, 4.6, '', 15); tf = t.text_frame
for k, r in enumerate(R[:4]): para(tf, f"{r['id']} — {r['titre']} ({r['s']})", 15, True, INK, first=(k == 0), space=12)
para(tf, 'Départage : score, puis G, puis P. Score, rang et cartographie : formules de la feuille Registre du classeur.', 12, False, MUTED)

# 6 Acteurs
s = base(5, '4 · Gouvernance', 'Carte acteurs–risques'); pic(s, f'{src}/actors.png', 0.5, 1.65, 8.3, 5.3)
t = tb(s, 8.95, 1.7, 3.9, 5.2, '', 12); tf = t.text_frame; para(tf, 'Conflits clés', 15, True, GREEN, first=True)
for k in D['conflits'][:4]:
    para(tf, ' ↔ '.join(A[x] for x in k['entre']), 12, True, INK, space=0); para(tf, k['txt'], 11, False, INK, space=8)

# 7 Gouvernance cible
s = base(6, '4 · Gouvernance', 'Gouvernance cible : trois dispositifs ajoutés'); pic(s, f'{src}/gov.png', 0.45, 1.75, 9.0, 4.8)
t = tb(s, 9.6, 1.8, 3.2, 4.6, '', 14); tf = t.text_frame; para(tf, 'Ce qui change', 16, True, GREEN, first=True)
for x in ['Comité mensuel Risques & Incidents', 'Gate go/no-go à deux voies', 'Registre unique tenu par le Contrôle interne', 'Prestataire piloté par SLA']: para(tf, x, 14, bullet=True, space=6)
para(tf, "Aujourd'hui : pression commerciale directe sur Tech, Support sans critère, Contrôle interne à l'écart.", 11, False, MUTED)

# 8 RACI
s = base(7, '4 · Gouvernance', 'Qui décide quoi : RACI cible')
cols = D['raci']['cols']; short = {'PRE': 'Prestataire', 'PRO': 'Produit', 'CIN': 'C. interne', 'OPS': 'Opérations', 'TEC': 'Tech', 'DIR': 'Direction', 'SUP': 'Support'}
rows = [[r['act']] + [v if v else '·' for v in r['v']] for r in D['raci']['rows']]
table(s, 0.65, 1.65, 12.0, ['Activité / décision'] + [short[c] for c in cols], rows, [5.2] + [1.1] * len(cols), 10.5, 0.37)
tb(s, 0.65, 6.65, 12, 0.3, 'R réalise · A approuve (un seul par ligne) · C consulté · I informé. Le prestataire n\'est jamais décideur.', 11, False, MUTED)

# 9 COSO
s = base(8, '5 · COSO', 'Alerte et suivi : les composantes les plus faibles'); pic(s, f'{src}/radar.png', 0.55, 1.7, 5.4, 4.9)
rows = [[CK[c['k']], f"{c['mat']}/4", c['lacune']] for c in D['coso']]
table(s, 6.1, 1.8, 6.6, ['Composante', 'Maturité', 'Lacune principale'], rows, [2.2, 1, 4.4], 11, 0.8)
tb(s, 0.65, 6.55, 5.4, 0.35, 'Maturité : appréciation qualitative du groupe (Hypothèse H12) ; trait plein = actuelle, pointillé = cible.', 10, False, MUTED)

# 10 Circuit
s = base(9, '6 · Dispositif', 'Déclarer, classer, escalader, suivre')
for k, e in enumerate(D['grille']['etapes']):
    x = 0.65 + (k % 4) * 3.05; y = 1.7 + (k // 4) * 1.45
    box(s, x, y, 2.9, 1.3, rgb('FFFFFF'), LINE); tb(s, x + 0.1, y + 0.05, 2.7, 0.3, f"{e['n']}. {e['t']}", 14, True, GREEN); tb(s, x + 0.1, y + 0.4, 2.7, 0.9, e['d'], 10.5, False, INK)
rows = [[f"{n['c']} {n['nom']}", n['delai'], n['escalade']] for n in D['grille']['niveaux']]
table(s, 0.65, 4.75, 12.0, ['Niveau', 'Délai cible (H11)', 'Escalade'], rows, [1.6, 2.6, 7.8], 11, 0.42)

# 11 Recommandations
s = base(10, '7 · Plan', 'Sept recommandations priorisées')
recs = sorted(D['recos'], key=lambda r: r['prio'])
rows = [[r['prio'], r['titre'], ', '.join(r['risques']), CK[r['coso']], A[r['resp']], r['kpi'], I['lev'][r['id']]] for r in recs]
table(s, 0.5, 1.65, 12.35, ['Prio.', 'Action', 'Risques', 'COSO', 'Resp.', 'KPI', 'Levier'], rows, [0.5, 3.0, 1.0, 1.5, 1.2, 4.6, 0.7], 9.5, 0.62)
tb(s, 0.5, 6.62, 12.3, 0.3, 'Levier : réduction de score cumulée si l\'action est seule active (feuille Plan du classeur Excel, hypothèse H12).', 10, False, MUTED)

# 12 Conclusion
s = base(11, '8 · Conclusion', 'Trois décisions pour piloter la croissance')
for k, w in enumerate(I['w3']):
    x = 0.65 + k * 4.05; box(s, x, 1.7, 3.9, 2.6, rgb('FFFFFF'), LINE); bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(1.7), Inches(3.9), Inches(0.07)); bar.fill.solid(); bar.fill.fore_color.rgb = GREEN; bar.line.fill.background()
    tb(s, x + 0.15, 1.85, 3.6, 1.0, f"{k + 1}. {w['t']}", 15, True, INK); tb(s, x + 0.15, 2.9, 3.6, 1.3, f"Action : {w['rc']['titre']}", 12, False, INK)
    tb(s, x + 0.15, 3.8, 3.6, 0.4, f"Responsable : {A[w['rc']['resp']]}", 12, True, GREEN)
b = box(s, 0.65, 4.6, 12.0, 0.8); tb(s, 0.8, 4.62, 11.7, 0.76, 'Décision demandée à la Direction : valider REC1, REC3 et REC4, en désigner les responsables et lancer REC6 en parallèle, sous 30 jours.', 14, True, INK, anchor=MSO_ANCHOR.MIDDLE)
pl = I['plan']; pc = I['planCore']
b = box(s, 0.65, 5.5, 12.0, 0.6); tb(s, 0.8, 5.52, 11.7, 0.56, f"Effet attendu (classeur Excel, feuille Plan, H12) : REC1, REC3, REC4 et REC6 ramènent les risques élevés de {pc['hb']} à {pc['ha']} ; le plan complet de {pl['hb']} à {pl['ha']} (score moyen {pl['ab']} → {pl['aa']}).", 13, False, INK, anchor=MSO_ANCHOR.MIDDLE)
b = box(s, 0.65, 6.2, 12.0, 0.6, rgb('FBEBC8')); tb(s, 0.8, 6.22, 11.7, 0.56, 'Limites : cotations qualitatives ; hypothèses fictives ; R01 reste à 15 après actions.', 13, False, INK, anchor=MSO_ANCHOR.MIDDLE)
os.makedirs(os.path.dirname(out), exist_ok=True); prs.save(out); print('OK', out, len(prs.slides), 'diapositives')
