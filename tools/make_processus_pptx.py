"""Diagramme du processus de conception du site (PowerPoint, 10 diapositives). Chiffres lus dans data/paymaroc.json et dans le dépôt."""
import json, os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(f'{root}/data/paymaroc.json'))
C = lambda h: RGBColor.from_string(h.lstrip('#'))
DARK, LIGHT, ALT, INK, MUTED, BRAND, AMBER, LINE, WHITE = '10221A', 'F4F7F3', 'E3EEE7', '14231B', '475A50', '1F6B45', 'E0A32E', 'C9D7CE', 'FBFDFB'
MIDT, HIT = 'F8E8C5', 'F6D9D4'
prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5); blank = prs.slide_layouts[6]
N = [0]

def bg(s, col): f = s.background.fill; f.solid(); f.fore_color.rgb = C(col)
def tx(s, x, y, w, h, text, size=16, bold=False, col=INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    b = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = b.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.03); tf.vertical_anchor = anchor
    for i, line in enumerate(text if isinstance(text, list) else [text]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
        r = p.add_run(); r.text = line; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = C(col); r.font.name = 'Calibri'
        if i: p.space_before = Pt(5)
    return b
def box(s, x, y, w, h, fill=WHITE, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=1.5, adj=0.08):
    r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: r.adjustments[0] = adj
    r.fill.solid(); r.fill.fore_color.rgb = C(fill)
    if line: r.line.color.rgb = C(line); r.line.width = Pt(lw)
    else: r.line.fill.background()
    r.shadow.inherit = False; return r
def card(s, x, y, w, h, title, body, tcol=BRAND, fill=WHITE, line=LINE, tsize=16, bsize=13):
    box(s, x, y, w, h, fill, line); tx(s, x + 0.12, y + 0.08, w - 0.24, 0.4, title, tsize, True, tcol)
    tx(s, x + 0.12, y + 0.5, w - 0.24, h - 0.55, body, bsize, False, INK)
def arrow(s, x, y, w=0.4, h=0.32, col=MUTED, kind=MSO_SHAPE.RIGHT_ARROW):
    a = s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h)); a.fill.solid(); a.fill.fore_color.rgb = C(col); a.line.fill.background()
def down(s, x, y, w=0.32, h=0.35, col=MUTED): arrow(s, x, y, w, h, col, MSO_SHAPE.DOWN_ARROW)
def slide(eyebrow, title, notes_t, dark=False, bgc=LIGHT):
    s = prs.slides.add_slide(blank); bg(s, DARK if dark else bgc); N[0] += 1
    tx(s, 0.7, 0.4, 11.8, 0.35, eyebrow.upper(), 12, True, AMBER if dark else BRAND)
    tx(s, 0.7, 0.75, 12, 0.9, title, 30, True, 'E9F1EC' if dark else INK)
    tx(s, 0.7, 7.05, 9, 0.3, 'PayMaroc · Processus de conception du site · Groupe G5', 10, False, '9FB8AB' if dark else MUTED)
    tx(s, 11.9, 7.05, 0.7, 0.3, str(N[0]), 10, False, '9FB8AB' if dark else MUTED, PP_ALIGN.RIGHT)
    s.notes_slide.notes_text_frame.text = notes_t; return s
def why(s, t, y=6.35):
    box(s, 0.7, y, 11.9, 0.6, MIDT, 'B8851E'); tx(s, 0.85, y, 11.6, 0.6, t, 13, False, '5C3A00', anchor=MSO_ANCHOR.MIDDLE)

# 1 titre
s = slide('Processus de conception', 'Comment le site PayMaroc a été conçu', "Cette présentation explique, étape par étape, comment le site interactif a été conçu et fabriqué : du sujet de cours à la publication. Chaque diapositive montre un schéma, puis explique le choix fait. Les chiffres viennent des données du projet et du dépôt de code ; ce qui n'est pas connu est signalé « à compléter ».", dark=True)
tx(s, 0.7, 2.0, 8.2, 1.6, 'Du sujet de cours au site interactif : six étapes, une source de données unique.', 20, False, 'BFD3C8')
tx(s, 0.7, 4.6, 8, 0.9, ['Groupe G5 · BENCHRIF Mohamed Youssef, ABERCHAN Youssef', 'Génie Financier 5GF · EMSI Tanger · Prof. Zenab Elmenzhi'], 13, False, '9FB8AB')
for i, c in enumerate(['1D3A2D', '5E4A1C', '6B2A22', '1D3A2D', AMBER, '5E4A1C', '5E4A1C', '1D3A2D', '1D3A2D']): box(s, 9.6 + (i % 3) * 1.1, 2.4 + (i // 3) * 1.1, 0.95, 0.95, c, None, adj=0.2)

# 2 vue d'ensemble
steps = [('1', 'Cadrer', 'Sujet 04, périmètre du cours, six indices, hypothèses'), ('2', 'Modéliser', 'Un fichier de données unique et des contrôles de cohérence'),
         ('3', 'Concevoir', '17 pages en 4 familles, un fil rouge'), ('4', 'Rendre interactif', 'Simulateurs, transparence, entraînement'),
         ('5', 'Décliner', 'Excel, Word, PowerPoint, PDF depuis la même source'), ('6', 'Contrôler et publier', 'Vérifications, performance, GitHub Pages')]
s = slide('Vue d’ensemble', 'Six étapes, du cadrage à la publication', "Le processus suit six étapes. Les deux premières posent le contenu et les règles : sans elles, tout serait écrit en double. Les étapes 3 et 4 construisent le site. L'étape 5 produit les documents à rendre sans les réécrire. L'étape 6 vérifie et publie. Le point clé : une seule source de données alimente tout.")
for i, (n, t, b) in enumerate(steps):
    x = 0.7 + i * 2.0
    c = s.shapes.add_shape(MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON, Inches(x), Inches(2.0), Inches(2.05), Inches(0.95)); c.fill.solid(); c.fill.fore_color.rgb = C(BRAND if i < 5 else AMBER); c.line.fill.background()
    tx(s, x + 0.35, 2.0, 1.5, 0.95, f'{n}. {t}', 14, True, WHITE if i < 5 else INK, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    box(s, x + 0.02, 3.2, 1.86, 1.75, WHITE, LINE); tx(s, x + 0.08, 3.25, 1.74, 1.65, b, 12.5, False, INK)
box(s, 0.7, 5.2, 11.9, 0.8, MIDT, 'B8851E'); tx(s, 0.7, 5.2, 11.9, 0.8, 'Fil conducteur : données → pages → simulateurs → livrables → contrôles. Rien n’est saisi deux fois.', 17, True, INK, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
why(s, 'Pourquoi cet ordre : on fixe d’abord le contenu et les règles, ce qui permet ensuite de fabriquer et de vérifier automatiquement.')

# 3 cadrer + modéliser
s = slide('Étapes 1 et 2 · Cadrer et modéliser', 'Une source de données unique, protégée par des contrôles', "On part de la consigne du cours : cas fictif PayMaroc, six indices, périmètre limité à COSO, identification, typologie, cartographie qualitative et gouvernance. Tout le contenu est rangé dans un seul fichier, data/paymaroc.json. Un script, build.py, contrôle sa cohérence (par exemple : un seul « A » par ligne du RACI, chaque risque couvert par au moins une recommandation) puis génère le fichier lu par le site et le classeur Excel. Si une règle est violée, la fabrication s'arrête.")
card(s, 0.7, 1.9, 2.6, 2.2, 'Cadrage', ['Sujet 04, cas fictif', '6 indices de départ', 'Périmètre du cours', 'Hypothèses signalées'], BRAND, fill=WHITE)
arrow(s, 3.38, 2.85)
jc = f'{len(d["risks"])} risques · {len(d["actors"])} acteurs · {len(d["conflits"])} conflits · {len(d["raci"]["rows"])} lignes RACI · {len(d["coso"])} composantes COSO · {len(d["recos"])} recommandations · {len(d["incidents"])} incidents d’exemple · {len(d["hypotheses"])} hypothèses'
box(s, 3.85, 1.9, 3.5, 2.2, MIDT, 'B8851E'); tx(s, 3.95, 1.95, 3.3, 0.45, 'data/paymaroc.json', 16, True, INK, PP_ALIGN.CENTER); tx(s, 3.95, 2.45, 3.3, 1.6, jc, 12, False, '5C3A00', PP_ALIGN.CENTER)
arrow(s, 7.43, 2.85)
card(s, 7.9, 1.9, 4.7, 2.2, 'Contrôles de cohérence (build.py)', ['• Un seul « A » et au moins un « R » par ligne du RACI', '• Chaque recommandation vise des risques existants', '• Chaque risque est couvert par une recommandation', '• Au moins 8 risques et 5 recommandations'], BRAND, bsize=12)
down(s, 9.9, 4.2)
card(s, 7.9, 4.6, 2.3, 1.5, 'assets/data.js', 'lu par le site', BRAND, bsize=12); card(s, 10.3, 4.6, 2.3, 1.5, 'Classeur Excel', 'généré avec ses formules', BRAND, bsize=12)
tx(s, 0.7, 4.4, 6.8, 1.6, ['Si un contrôle échoue, la fabrication s’arrête : une incohérence ne peut pas atteindre le site ni les documents.', 'Les chiffres ajoutés au cas sont des hypothèses numérotées (H01 à H13).'], 14, False, INK)
why(s, 'Pourquoi une source unique : modifier une cotation ou un responsable met à jour le site, Excel et les documents en une seule fois.')

# 4 architecture
s = slide('Étape 2 · Architecture technique', 'Un site statique : aucun serveur, aucune dépendance', "Techniquement, le site est un ensemble de fichiers statiques : une page index.html et des scripts. Il s'ouvre directement dans un navigateur, sans serveur ni installation, ce qui le rend simple à partager et à publier. La navigation utilise des ancres (#/carto, #/recos…). Les scripts du cœur se chargent au démarrage ; les pages lourdes (rapport, entraînement, aperçu Excel) se chargent seulement quand on les ouvre.")
box(s, 0.7, 1.9, 2.6, 4.2, WHITE, LINE); tx(s, 0.8, 1.95, 2.4, 0.4, 'index.html', 16, True, BRAND); tx(s, 0.8, 2.4, 2.4, 3.6, ['Page unique', 'Navigation par ancres : #/dash, #/carto, #/recos…', 'Barre latérale et bandeau du fil rouge', 'Mode clair / sombre, recherche (Ctrl K)'], 12.5)
arrow(s, 3.38, 3.8)
box(s, 3.85, 1.9, 4.2, 2.3, WHITE, BRAND, lw=2.5); tx(s, 3.95, 1.95, 4.0, 0.4, 'Chargé au démarrage (cœur)', 15, True, BRAND)
for i, f in enumerate(['data.js', 'lib.js', 'views.js', 'transp.js', 'ui.js', 'main.js']): box(s, 4.0 + (i % 3) * 1.3, 2.5 + (i // 3) * 0.8, 1.2, 0.65, ALT, None); tx(s, 4.0 + (i % 3) * 1.3, 2.5 + (i // 3) * 0.8, 1.2, 0.65, f, 12, True, INK, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
tx(s, 3.95, 3.92, 4.0, 0.25, 'Données, calculs, pages, interface', 11, False, MUTED)
box(s, 3.85, 4.4, 4.2, 1.7, WHITE, 'B8851E', lw=2); tx(s, 3.95, 4.45, 4.0, 0.4, 'Chargé à la demande', 15, True, '7A4D05')
for i, f in enumerate(['report.js', 'train.js', 'excelview.js']): box(s, 4.0 + i * 1.3, 5.0, 1.2, 0.6, MIDT, None); tx(s, 4.0 + i * 1.3, 5.0, 1.2, 0.6, f, 12, True, INK, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
tx(s, 3.95, 5.65, 4.0, 0.4, 'Rapport, entraînement, aperçu Excel', 11, False, MUTED)
arrow(s, 8.13, 3.0)
card(s, 8.6, 1.9, 4.0, 2.3, 'Calculs dans le navigateur', ['Scores P × G, classement', 'Simulation du plan d’action', 'Classification des incidents', 'Aucune donnée envoyée'], BRAND, bsize=12.5)
card(s, 8.6, 4.4, 4.0, 1.7, 'Styles (styles.css)', ['Thème clair et sombre', 'Adapté au téléphone'], BRAND, bsize=12.5)
why(s, 'Pourquoi statique : le jury ou la professeure peut l’ouvrir sans rien installer, et GitHub Pages peut l’héberger tel quel.')

# 5 conception des pages
fam = [('Pilotage', ['Tableau de bord'], BRAND), ('Analyse', ['Cadrage et hypothèses', 'Registre des risques', 'Cartographie P × G', 'Acteurs et conflits', 'Gouvernance et RACI', 'Diagnostic COSO', 'Incidents', 'Recommandations'], BRAND),
       ('Méthode', ['Transparence', 'Entraînement'], 'B8851E'), ('Livrables', ['Classeur Excel (L2)', 'Rapport (L1)', 'Note de décision (L4)', 'Soutenance (L5)', 'Grille de notation', 'Contrôle qualité'], 'B8851E')]
s = slide('Étape 3 · Concevoir les pages', '17 pages en 4 familles, reliées par un fil rouge', "La structure suit le raisonnement du cours. Le tableau de bord donne la réponse en une page. Les huit pages d'analyse déroulent la chaîne risque, lacune COSO, action, responsable, indicateur. La famille Méthode explique d'où viennent les chiffres et permet de s'entraîner. La famille Livrables regroupe les documents à rendre et les contrôles. Le bandeau du haut rappelle en permanence le fil rouge : 6 indices, 11 risques, 5 lacunes COSO, 7 recommandations, 7 indicateurs.")
for i, (t, pg, c) in enumerate(fam):
    x = 0.7 + i * 3.0; box(s, x, 1.85, 2.85, 0.5, c, None); tx(s, x, 1.85, 2.85, 0.5, f'{t} ({len(pg)})', 15, True, WHITE, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    for j, p in enumerate(pg): box(s, x, 2.45 + j * 0.38, 2.85, 0.33, WHITE, LINE, adj=0.2); tx(s, x + 0.08, 2.45 + j * 0.38, 2.7, 0.33, p, 12, False, INK, anchor=MSO_ANCHOR.MIDDLE)
chain = ['6 indices', '11 risques', '5 lacunes COSO', '7 recommandations', '7 indicateurs']
for i, t in enumerate(chain):
    x = 0.7 + i * 2.4; box(s, x, 5.8, 2.1, 0.5, BRAND, None, adj=0.25); tx(s, x, 5.8, 2.1, 0.5, t, 13, True, WHITE, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    if i < 4: arrow(s, x + 2.14, 5.9, 0.22, 0.3, AMBER)
tx(s, 0.7, 5.55, 8, 0.3, 'Le fil rouge du bandeau (chaque nombre est cliquable)', 12, True, MUTED)
why(s, 'Pourquoi cette structure : chaque page répond à une étape du raisonnement, et le fil rouge évite de se perdre.', y=6.4)

# 6 interactivité
s = slide('Étape 4 · Rendre interactif', 'Six mécanismes pour manipuler l’analyse', "L'interactivité sert à comprendre et à défendre l'analyse. Le simulateur de cotation recalcule tout le site quand on change P ou G. Le simulateur de plan montre l'effet des recommandations choisies : c'est une illustration qualitative, pas une prévision. Le simulateur de classification applique la règle du maximum des quatre dimensions. La transparence montre la source de chaque chiffre. L'entraînement propose 73 fiches et un jury simulé. La recherche accélère la navigation.")
cards = [('Simulateur de cotation', 'Curseurs P et G par risque ; score, niveau et classement recalculés partout.'), ('Simulateur de plan', 'On coche les recommandations ; chaque risque avance vers sa cible (hypothèse H12).'),
         ('Simulateur de classification', 'Quatre dimensions ; la criticité C1 à C4 est le maximum, pas la somme.'), ('Transparence', 'Diagramme indice → risque → recommandation ; étiquettes fait, inférence, hypothèse.'),
         ('Entraînement', '73 fiches de révision et un jury simulé, suivi séparé pour chaque membre.'), ('Recherche et thème', 'Recherche rapide (Ctrl K), mode clair ou sombre.')]
for i, (t, b) in enumerate(cards): card(s, 0.7 + (i % 3) * 4.0, 1.9 + (i // 3) * 2.2, 3.8, 2.0, t, b, BRAND, bsize=14.5)
why(s, 'Pourquoi des simulateurs : le jury peut demander « et si P passait de 4 à 3 ? » ; le site répond en direct. Ce sont des illustrations qualitatives.', y=6.35)

# 7 livrables
s = slide('Étape 5 · Décliner en livrables', 'Une source, cinq formats', "Les documents à rendre ne sont pas réécrits à la main : ils sont fabriqués à partir de la même source de données. Le classeur Excel est généré avec ses formules. Le rapport et la note sont des pages du site, capturées puis converties en Word avec Playwright et python-docx. Le PowerPoint est construit avec python-pptx. Les PDF sont imprimés depuis le navigateur. Résultat : le site, Excel et les documents ne peuvent pas se contredire.")
box(s, 0.7, 2.7, 2.6, 1.6, MIDT, 'B8851E'); tx(s, 0.7, 2.7, 2.6, 1.6, ['Source unique', 'data/paymaroc.json'], 15, True, INK, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
outs = [('Site web', 'index.html, scripts et styles'), ('Excel', 'openpyxl : feuilles, formules, graphiques'), ('Word', 'pages du site capturées, puis python-docx'), ('PowerPoint', 'python-pptx'), ('PDF', 'impression depuis le navigateur (Playwright)')]
for i, (t, b) in enumerate(outs):
    y = 1.75 + i * 0.9; arrow(s, 3.4, y + 0.28, 0.5, 0.3, AMBER); card(s, 4.0, y, 8.6, 0.8, '', '', fill=WHITE)
    tx(s, 4.15, y + 0.05, 2.2, 0.7, t, 16, True, BRAND, anchor=MSO_ANCHOR.MIDDLE); tx(s, 6.4, y + 0.05, 6.1, 0.7, b, 13, False, INK, anchor=MSO_ANCHOR.MIDDLE)
why(s, 'Pourquoi cette chaîne : une correction dans les données se propage aux cinq formats en relançant les scripts.', y=6.35)

# 8 contrôle et performance
s = slide('Étape 6 · Contrôler', 'Des vérifications automatiques et un site rapide', "Avant de publier, on contrôle. Le contrôle qualité vérifie dix conditions sur les données, par exemple au moins huit risques, cinq composantes COSO documentées, un seul « A » par ligne du RACI. Des scripts Playwright ouvrent chaque page, repèrent les erreurs et prennent des captures. Pour la performance, les scripts peuvent être regroupés et minifiés (version optionnelle), les pages lourdes se chargent à la demande, les polices ne bloquent pas l'affichage et un écran de démarrage apparaît tout de suite. La portée des tests n'est pas exhaustive : elle est à compléter.")
card(s, 0.7, 1.9, 5.9, 4.2, 'Contrôles', ['• Page « Contrôle qualité » : 10 vérifications calculées sur les données', '• build.py : cohérence du RACI, des recommandations et des risques', '• Scripts Playwright : ouvrent les pages, détectent les erreurs de console, prennent des captures', '• Comparaison site / classeur Excel, résultat par résultat', '• Mise en page vérifiée sur téléphone'], BRAND, bsize=13.5)
card(s, 6.8, 1.9, 5.8, 4.2, 'Performance', ['• Version minifiée possible (esbuild, build_pages.py), non publiée', '• Styles intégrés au HTML (version minifiée)', '• Rapport, entraînement et aperçu Excel chargés à la demande', '• Polices non bloquantes, police système au départ', '• Écran de démarrage immédiat (version minifiée)'], 'B8851E', bsize=13.5)
why(s, 'Limite : la couverture des tests automatiques n’est pas exhaustive ; temps de chargement mesuré à compléter.', y=6.35)

# 9 publication
s = slide('Étape 6 · Publier', 'Un seul dépôt public : sources et site ensemble', "Le projet vit dans un seul dépôt GitHub public, PAYMAROC. Il contient le code lisible, les données, les scripts de fabrication, les livrables et le site. GitHub Pages sert directement la racine du dépôt : index.html pour le français, en/index.html pour l'anglais. Le script build_pages prépare en plus une version minifiée dans site-publiable, régénérable à la demande mais non versionnée. Tous les livrables et les documents de travail, dont le rapport méthodologique, sont téléchargeables.")
card(s, 0.7, 1.9, 3.7, 3.6, 'Dépôt unique (public)', ['PAYMAROC', 'Code lisible, données', 'Scripts de fabrication (tools/)', 'Livrables, guides, documents de travail'], BRAND, bsize=13)
arrow(s, 4.5, 3.4, 0.7, 0.4, AMBER)
card(s, 5.3, 1.9, 3.3, 3.6, 'Scripts de fabrication', ['build.py : Excel et données', 'i18n : version anglaise', 'build_pages.py : version minifiée (option)', 'Résultat commité dans le dépôt'], 'B8851E', fill=MIDT, line='B8851E', bsize=13)
arrow(s, 8.7, 3.4, 0.7, 0.4, AMBER)
card(s, 9.5, 1.9, 3.1, 3.6, 'GitHub Pages', ['Sert la racine du dépôt', 'index.html (FR) et en/ (EN)', 'Tous les livrables téléchargeables'], BRAND, bsize=13)
tx(s, 0.7, 5.65, 11.9, 0.5, 'Statique : aucune base de données, aucun serveur, aucune donnée personnelle collectée.', 14, False, INK)
why(s, 'Pourquoi un seul dépôt : les sources et le site restent identiques, sans copie à synchroniser entre deux dépôts.', y=6.35)

# 10 limites
s = slide('Bilan', 'Une démarche itérative, avec ses limites', "Le site s'est construit par cycles courts : une demande, une modification, une vérification, un enregistrement. Il a été réalisé avec l'aide d'un assistant d'IA, sous la direction du groupe, ce qui doit être déclaré dans la soutenance. Les limites : cas fictif, hypothèses non encore validées par la professeure, tests non exhaustifs. Restent à compléter : le temps passé, la répartition précise du travail entre les deux membres et la validation académique.")
loop = ['Demande', 'Modification', 'Vérification', 'Enregistrement']
for i, t in enumerate(loop):
    x = 0.7 + i * 3.1; box(s, x, 1.95, 2.7, 0.8, BRAND, None, adj=0.25); tx(s, x, 1.95, 2.7, 0.8, f'{i + 1}. {t}', 16, True, WHITE, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    if i < 3: arrow(s, x + 2.74, 2.2, 0.3, 0.32, AMBER)
card(s, 0.7, 3.1, 5.9, 3.1, 'Limites', ['• Cas fictif : aucune donnée réelle de PayMaroc', '• Treize hypothèses à valider avec la professeure', '• Tests automatiques non exhaustifs', '• Simulations qualitatives, pas des prévisions'], BRAND, bsize=13.5)
card(s, 6.8, 3.1, 5.8, 3.1, 'À compléter avant la soutenance', ['• Déclarer l’usage d’un assistant d’IA, selon les règles de l’école', '• Répartition du travail entre les deux membres', '• Temps passé et mesures de performance', '• Validation des hypothèses et du vocabulaire par la professeure'], 'B8851E', bsize=13.5)

out = f'{root}/downloads/Processus_Conception_Site_PayMaroc_G5.pptx'
prs.save(out); print(out, len(prs.slides))
