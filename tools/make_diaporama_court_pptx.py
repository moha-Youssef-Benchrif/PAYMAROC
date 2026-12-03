"""Diaporama court (5 diapositives) (PowerPoint) — mêmes contenus que le diaporama en ligne. Source : data/paymaroc.json."""
import json, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(f'{root}/data/paymaroc.json'))
C = lambda h: RGBColor.from_string(h.lstrip('#'))
DARK, LIGHT, ALT, INK, MUTED, BRAND, AMBER, LINE, WHITE = '10221A', 'F4F7F3', 'E3EEE7', '14231B', '475A50', '1F6B45', 'E0A32E', 'C9D7CE', 'FBFDFB'
HI, HIT, MID, MIDT, LOT = '9E2F23', 'F6D9D4', '7A4D05', 'F8E8C5', 'D3EADB'
HF, BF = 'Calibri', 'Calibri'

prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

def bg(s, col):
    f = s.background.fill; f.solid(); f.fore_color.rgb = C(col)

def tx(s, x, y, w, h, text, size=18, bold=False, col=INK, align=PP_ALIGN.LEFT, font=BF, anchor=MSO_ANCHOR.TOP):
    b = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = b.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.03); tf.vertical_anchor = anchor
    for i, line in enumerate(text if isinstance(text, list) else [text]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
        r = p.add_run(); r.text = line; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = C(col); r.font.name = font
        if i: p.space_before = Pt(6)
    return b

def box(s, x, y, w, h, fill=WHITE, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=1.5, adj=0.08):
    r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: r.adjustments[0] = adj
    r.fill.solid(); r.fill.fore_color.rgb = C(fill)
    if line: r.line.color.rgb = C(line); r.line.width = Pt(lw)
    else: r.line.fill.background()
    r.shadow.inherit = False
    return r

def head(s, eyebrow, title, n, dark=False):
    tx(s, 0.8, 0.5, 11.5, 0.4, eyebrow.upper(), 13, True, AMBER if dark else BRAND)
    tx(s, 0.8, 0.9, 11.8, 1.0, title, 34, True, 'E9F1EC' if dark else INK, font=HF)
    tx(s, 0.8, 7.0, 9, 0.3, 'PayMaroc · Groupe G5 · EMSI Tanger 5GF', 11, False, '9FB8AB' if dark else MUTED)
    tx(s, 11.9, 7.0, 0.7, 0.3, str(n), 11, False, '9FB8AB' if dark else MUTED, PP_ALIGN.RIGHT)

def notes(s, t): s.notes_slide.notes_text_frame.text = t

def arrow(s, x, y, w=0.4, col=MUTED):
    a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x), Inches(y), Inches(w), Inches(0.35))
    a.fill.solid(); a.fill.fore_color.rgb = C(col); a.line.fill.background()

# 1 couverture
s = prs.slides.add_slide(blank); bg(s, DARK)
tx(s, 0.8, 1.3, 7.8, 0.4, 'CONTRÔLE INTERNE × GESTION DES RISQUES FINANCIERS', 13, True, AMBER)
tx(s, 0.8, 1.8, 7.8, 2.6, "Maîtrise des risques d’une fintech en phase de croissance", 44, True, 'E9F1EC', font=HF)
tx(s, 0.8, 4.4, 7.6, 1.0, 'PayMaroc, cas fictif : repérer ce qui peut mal tourner, désigner les responsables, proposer sept actions.', 18, False, 'BFD3C8')
tx(s, 0.8, 5.7, 7.8, 0.9, ['Groupe G5 · BENCHRIF Mohamed Youssef, ABERCHAN Youssef', 'Génie Financier 5GF · EMSI Tanger · Prof. Zenab Elmenzhi'], 13, False, '9FB8AB')
cols = ['1D3A2D', '5E4A1C', '6B2A22', '1D3A2D', AMBER, '5E4A1C', '5E4A1C', '1D3A2D', '1D3A2D']
for i, c in enumerate(cols):
    box(s, 9.2 + (i % 3) * 1.25, 2.2 + (i // 3) * 1.25, 1.1, 1.1, c, None, adj=0.2)
notes(s, "Version courte : environ 5 minutes. Découpage suggéré : problème 1 min, risques 1 min, solution 1,5 min, évaluation et limites 1,5 min. Accroche : une fintech de paiement mobile grandit vite, et ses contrôles n’ont pas suivi. Rappeler que le cas est fictif et que tout chiffre ajouté est une hypothèse signalée.")

# 3 problème
s = prs.slides.add_slide(blank); bg(s, ALT); head(s, '1 · Problème', 'Une croissance qui dépasse ses contrôles', 2)
defs = [('CONSTAT', 'Incidents mal traités', ['Incidents sans classification de criticité', 'Documentation hétérogène', 'Rôles mal délimités'], HI),
        ('CONSÉQUENCE', 'Risques non maîtrisés', ['11 risques identifiés : 6 opérationnels, 3 financiers, 2 de conformité'], HI),
        ('QUESTION', 'Problématique', ['Comment accompagner la croissance d’une fintech tout en structurant la responsabilité des acteurs et la maîtrise des risques ?'], AMBER)]
for i, (l, h, items, c) in enumerate(defs):
    x = 0.8 + i * 4.1; box(s, x, 2.2, 3.7, 3.6); box(s, x, 2.2, 3.7, 0.12, c, None, MSO_SHAPE.RECTANGLE)
    tx(s, x + 0.2, 2.45, 3.3, 0.3, l, 12, True, MUTED); tx(s, x + 0.2, 2.8, 3.3, 0.6, h, 22, True, INK, font=HF)
    tx(s, x + 0.2, 3.5, 3.3, 2.2, ('• ' if len(items) > 1 else '') and ['• ' + t for t in items] or items, 15)
    if i < 2: arrow(s, x + 3.72, 3.8, 0.34)
tx(s, 0.8, 6.2, 11.7, 0.6, 'Six risques (R01 à R06) sont des faits du cas ; cinq (R07 à R11) sont des inférences, signalées comme telles.', 15, False, MUTED)
notes(s, "Le problème n’est pas la croissance, c’est qu’elle avance sans circuit clair de décision et de traitement des incidents. 11 risques : 6 opérationnels, 3 financiers, 2 de conformité. Distinguer faits du cas (R01–R06) et inférences (R07–R11).")

# 4 matrice
s = prs.slides.add_slide(blank); bg(s, LIGHT); head(s, '1 · Problème · cartographie', 'Quatre risques élevés sur onze', 3)
cells = {}
for r in d['risks']: cells.setdefault((r['p'], r['g']), []).append(r['id'])
for g in range(5, 0, -1):
    tx(s, 0.8, 2.15 + (5 - g) * 0.85, 0.4, 0.8, f'G{g}', 13, False, MUTED, PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    for p in range(1, 6):
        sc = p * g; f, c = (HIT, HI) if sc >= 15 else (MIDT, MID) if sc >= 6 else (LOT, BRAND)
        x, y = 1.25 + (p - 1) * 0.95, 2.15 + (5 - g) * 0.85
        box(s, x, y, 0.88, 0.8, f, None, adj=0.1); tx(s, x, y, 0.88, 0.8, ' '.join(cells.get((p, g), [])), 12, True, c, PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
for p in range(1, 6): tx(s, 1.25 + (p - 1) * 0.95, 6.4, 0.88, 0.3, f'P{p}', 13, False, MUTED, PP_ALIGN.CENTER)
tx(s, 0.8, 6.65, 6, 0.3, 'Colonnes : probabilité (P, 1–5) · Lignes : gravité (G, 1–5)', 11, False, MUTED)
top = sorted(d['risks'], key=lambda r: (-r['p'] * r['g'], -r['g'], -r['p'], r['id']))[:4]
for i, r in enumerate(top):
    y = 2.15 + i * 0.95; box(s, 6.6, y, 6.0, 0.85)
    tx(s, 6.75, y, 0.9, 0.85, r['id'], 20, True, HI, font=HF, anchor=MSO_ANCHOR.MIDDLE)
    tx(s, 7.6, y, 3.9, 0.85, r['titre'], 14, anchor=MSO_ANCHOR.MIDDLE)
    box(s, 11.7, y + 0.2, 0.7, 0.45, HIT, None, adj=0.25); tx(s, 11.7, y + 0.2, 0.7, 0.45, str(r['p'] * r['g']), 16, True, HI, PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
tx(s, 6.6, 6.0, 6.0, 0.9, 'Seuils : 1–5 faible · 6–12 modéré · 15–25 élevé. P × G est une règle de classement pédagogique, pas une probabilité ni une perte attendue.', 12, False, MUTED)
notes(s, "Colonnes : probabilité ; lignes : gravité (comme sur le site). Quatre risques dépassent 15 : R01 prestataire unique (20), R04 incident critique traité comme ordinaire (20), R02 mise en production défectueuse (16), R03 écarts sur opérations annulées (16). Le score sert à classer, pas à mesurer une perte. Départage : score, gravité, probabilité, identifiant.")

# 5 solution
short = {'REC1': 'Grille de criticité et escalade', 'REC2': 'Registre unique des incidents', 'REC3': 'Gate de mise en production', 'REC4': 'Gouvernance du prestataire', 'REC5': 'RACI et séparation des tâches', 'REC6': 'Rapprochement quotidien', 'REC7': 'Comité mensuel Risques'}
s = prs.slides.add_slide(blank); bg(s, ALT); head(s, '2 · Solution', 'Sept actions en trois vagues', 4)
for i, (v, lab) in enumerate([('Vague 1', 'Vague 1 · 0–30 jours'), ('Vague 2', 'Vague 2 · 30–90 jours'), ('Vague 3', 'Vague 3 · 90–180 jours')]):
    x = 0.8 + i * 4.1; tx(s, x, 2.0, 3.8, 0.4, lab, 16, True, INK, font=HF); box(s, x, 2.42, 3.8, 0.05, BRAND, None, MSO_SHAPE.RECTANGLE)
    for j, r in enumerate([r for r in d['recos'] if r['vague'].startswith(v)]):
        y = 2.6 + j * 0.72; box(s, x, y, 3.8, 0.66)
        tx(s, x + 0.12, y + 0.02, 3.6, 0.35, f'{r["id"]} · {short[r["id"]]}', 14, True); tx(s, x + 0.12, y + 0.35, 3.6, 0.28, f'Risques : {", ".join(r["risques"])} · Resp. {r["resp"]}', 11, False, MUTED)
for i, (n, l) in enumerate([('4 → 1', 'risques élevés (simulation)'), ('12,8 → 7,1', 'score moyen (simulation)')]):
    x = 0.8 + i * 3.4; box(s, x, 5.95, 3.2, 0.8, BRAND, None); tx(s, x, 5.95, 3.2, 0.5, n, 22, True, WHITE, PP_ALIGN.CENTER, HF); tx(s, x, 6.4, 3.2, 0.3, l, 11, False, WHITE, PP_ALIGN.CENTER)
tx(s, 7.8, 5.95, 4.8, 0.8, 'Simulation qualitative du plan complet : R01 reste à 15 (dépendance au prestataire). Ce n’est pas une prévision.', 12, False, MUTED)
notes(s, "Les sept recommandations sont ordonnées par priorité en trois vagues. La vague 1 traite les risques les plus élevés sans investissement lourd. Scénario recommandé C, croissance maîtrisée : voie rapide pour les changements mineurs, gate complète pour les flux de paiement. Les chiffres 4 vers 1 et 12,8 vers 7,1 viennent d’une simulation qualitative, pas d’une mesure.")

# 8 évaluation
s = prs.slides.add_slide(blank); bg(s, LIGHT); head(s, '3 · Évaluation, limites, suite', 'Ce qui est mesuré, ce qui reste à valider', 5)
tx(s, 0.8, 2.0, 6.5, 0.4, 'Indicateurs de suivi proposés', 18, True, BRAND, font=HF)
for i, (a, b, c) in enumerate([('REC1', 'Incidents classés en 30 min', 'À mesurer (cible 95 %)'), ('REC1', 'Délai d’escalade des C1', 'À mesurer (cible ≤ 15 min)'), ('REC3', 'Mises en production passées par la gate', 'À mesurer'), ('REC6', 'Écarts d’annulations rapprochés', 'À mesurer')]):
    y = 2.55 + i * 0.75; tx(s, 0.8, y, 0.9, 0.6, a, 13, True, BRAND, anchor=MSO_ANCHOR.MIDDLE); tx(s, 1.7, y, 3.3, 0.6, b, 14, anchor=MSO_ANCHOR.MIDDLE)
    box(s, 5.1, y + 0.1, 2.3, 0.4, HIT, None, adj=0.2); tx(s, 5.1, y + 0.1, 2.3, 0.4, c, 11, True, HI, PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
tx(s, 0.8, 5.65, 6.6, 0.8, 'Les valeurs réelles n’existent pas encore : les cibles sont des propositions du groupe, à confirmer.', 12, False, MUTED)
tx(s, 8.0, 2.0, 4.6, 0.4, 'Limites et prochaines étapes', 18, True, BRAND, font=HF)
tx(s, 8.0, 2.55, 4.6, 4.0, ['• Cas fictif : aucune donnée réelle de PayMaroc.', '• Treize hypothèses (H01 à H13) à valider avec la professeure.', '• Cotation P × G subjective, à débattre.', '• Résultats de la simulation : indicatifs.', '• Suite : valider, ajuster la grille après trois mois d’usage.'], 15)
notes(s, "Aucun résultat mesuré n’est présenté, seulement des indicateurs de suivi avec cible proposée. Limites : cas fictif, hypothèses, cotation qualitative subjective. Conclure : la valeur du travail est la méthode, reproductible sur un cas réel. Ouvrir aux questions.")

out = f'{root}/downloads/Diaporama_PayMaroc_G5_Court.pptx'
prs.save(out); print(out, len(prs.slides))
