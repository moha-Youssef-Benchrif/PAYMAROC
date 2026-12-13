#!/usr/bin/env python3
"""Rapport méthodologique (PDF) : processus et démarches de travail, fondements théoriques et pratiques.
Génère le HTML, le convertit en PDF avec Chromium (Playwright) en deux passes pour renseigner les numéros de page du sommaire."""
import base64, json, os, re, subprocess, sys, html as H
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(f'{ROOT}/data/paymaroc.json', encoding='utf-8'))
OUT = f'{ROOT}/downloads/Rapport_Methodologique_Demarche_PayMaroc_G5.pdf'
TMP = '/tmp/method_report'; os.makedirs(TMP, exist_ok=True)
esc = H.escape
CK = D['cosoKeys']; ACT = {a['id']: a['nom'] for a in D['actors']}
logo_b64 = base64.b64encode(open(f'{ROOT}/assets/logo-192.png', 'rb').read()).decode()
logo_h_b64 = base64.b64encode(open(f'{ROOT}/assets/logo-horizontal.png', 'rb').read()).decode()
zone = lambda s: 'hi' if s >= 15 else 'mid' if s >= 6 else 'lo'
ZL = {'hi': 'Élevé', 'mid': 'Modéré', 'lo': 'Faible'}
rank = sorted(D['risks'], key=lambda r: (-(r['p'] * r['g']), -r['g'], -r['p'], r['id']))

# ---------- fragments générés à partir des données ----------
def risk_table():
    rows = ''.join(f"<tr><td><b>{r['id']}</b></td><td>{esc(r['titre'])}</td><td>{D['cats'][r['cat']]}</td><td class='c'>{r['p']}</td><td class='c'>{r['g']}</td><td class='c'><span class='z z-{zone(r['p']*r['g'])}'>{r['p']*r['g']}</span></td><td>{r['basis']}</td><td>{', '.join(map(str, r['indices']))}</td><td>{CK[r['coso']]}</td></tr>" for r in rank)
    return f"<table><thead><tr><th>ID</th><th>Risque</th><th>Catégorie</th><th>P</th><th>G</th><th>P×G</th><th>Nature</th><th>Indices</th><th>Lacune COSO</th></tr></thead><tbody>{rows}</tbody></table>"
def reco_table():
    rows = ''.join(f"<tr><td class='c'><b>{r['prio']}</b></td><td><b>{r['id']}</b> {esc(r['titre'])}</td><td>{', '.join(r['risques'])}</td><td>{CK[r['coso']]}</td><td>{esc(ACT[r['resp']])}</td><td>{esc(r['kpi'])}</td></tr>" for r in sorted(D['recos'], key=lambda x: x['prio']))
    return f"<table><thead><tr><th>Prio.</th><th>Recommandation</th><th>Risques</th><th>Lacune COSO</th><th>Responsable</th><th>Indicateur</th></tr></thead><tbody>{rows}</tbody></table>"
def hyp_table():
    return "<table><thead><tr><th>N°</th><th>Hypothèse fictive ajoutée par le groupe</th></tr></thead><tbody>" + ''.join(f"<tr><td><b>{h['id']}</b></td><td>{esc(h['txt'])}</td></tr>" for h in D['hypotheses']) + "</tbody></table>"
def coso_table():
    return "<table><thead><tr><th>Composante</th><th>Principes COSO mobilisés</th><th>Maturité</th><th>Cible</th><th>Lacune retenue</th></tr></thead><tbody>" + ''.join(f"<tr><td><b>{CK[c['k']]}</b></td><td>{esc(c['principes'].replace('Principes ', '').replace('Principe ', ''))}</td><td class='c'>{c['mat']}/4</td><td class='c'>{c['cible']}/4</td><td>{esc(c['lacune'])}</td></tr>" for c in D['coso']) + "</tbody></table>"
def trace_table():
    rows = ''
    for i in D['indices']:
        rs = [r for r in D['risks'] if i['id'] in r['indices']]
        rows += f"<tr><td class='c'><b>{i['id']}</b></td><td>{esc(i['txt'])}</td><td>{', '.join(r['id'] for r in rs)}</td><td>{', '.join(sorted({x['id'] for r in rs for x in D['recos'] if r['id'] in x['risques']}))}</td></tr>"
    return f"<table><thead><tr><th>#</th><th>Indice du cas</th><th>Risques alimentés</th><th>Recommandations</th></tr></thead><tbody>{rows}</tbody></table>"
def heatmap_svg():
    cell, x0, y0 = 62, 46, 18; out = [f'<svg viewBox="0 0 {x0 + 5*cell + 8} {y0 + 5*cell + 40}" class="fig-svg sq" role="img" aria-label="Matrice P×G">']
    cols = {'hi': ('#F9DCD8', '#C2392B'), 'mid': ('#FBEBC8', '#B9770E'), 'lo': ('#D7EDDF', '#2D7D4F')}
    for g in range(5, 0, -1):
        for p in range(1, 6):
            x, y, s = x0 + (p - 1) * cell, y0 + (5 - g) * cell, p * g; bg, fg = cols[zone(s)]
            out.append(f'<rect x="{x}" y="{y}" width="{cell-3}" height="{cell-3}" rx="7" fill="{bg}"/><text x="{x+cell-8}" y="{y+cell-9}" font-size="9" text-anchor="end" fill="{fg}" opacity=".6">{s}</text>')
            ids = [r['id'] for r in D['risks'] if r['p'] == p and r['g'] == g]
            for k, i in enumerate(ids): out.append(f'<text x="{x+7}" y="{y+17+k*14}" font-size="11" font-weight="700" fill="{fg}">{i}</text>')
    for p in range(1, 6): out.append(f'<text x="{x0+(p-1)*cell+cell/2-2}" y="{y0+5*cell+14}" font-size="11" text-anchor="middle" fill="#555">P{p}</text>')
    for g in range(1, 6): out.append(f'<text x="{x0-8}" y="{y0+(5-g)*cell+cell/2+2}" font-size="11" text-anchor="end" fill="#555">G{g}</text>')
    out.append(f'<text x="{x0+2.5*cell-2}" y="{y0+5*cell+32}" font-size="10" text-anchor="middle" fill="#777">Probabilité (P) →     Gravité (G) en lignes ↑</text></svg>')
    return ''.join(out)
def box(x, y, w, h, t, sub='', fill='#E4F1E9', stroke='#1F6B45', fs=11):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>'
    lines = t.split('\n'); top = y + h / 2 - (len(lines) - 1) * 7 + 4 - (6 if sub else 0)
    for i, l in enumerate(lines): s += f'<text x="{x+w/2}" y="{top+i*14}" font-size="{fs}" font-weight="700" text-anchor="middle" fill="#17231D">{esc(l)}</text>'
    if sub: s += f'<text x="{x+w/2}" y="{y+h-9}" font-size="9" text-anchor="middle" fill="#555">{esc(sub)}</text>'
    return s
def arrow(x1, y1, x2, y2, dash=False):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#1F6B45" stroke-width="1.6" fill="none" {"stroke-dasharray=\"5 4\"" if dash else ""} marker-end="url(#ah)"/>'
DEFS = '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#1F6B45"/></marker></defs>'
def flow_svg():
    steps = [('1', 'Cadrage', '13 hypothèses'), ('2', 'Registre', '11 risques'), ('3', 'Cotation', 'P × G justifié'), ('4', 'Acteurs', 'RACI, conflits'), ('5', 'COSO', '5 composantes'), ('6', 'Incidents', 'circuit, criticité'), ('7', 'Recomman-\ndations', '7 actions, KPI'), ('8', 'Livrables', 'cohérence')]
    s = f'<svg viewBox="0 0 740 150" class="fig-svg">{DEFS}'
    for i, (n, t, sub) in enumerate(steps):
        x = 8 + i * 91; s += box(x, 38, 78, 70, f'{t}', sub, '#E4F1E9' if i < 7 else '#FBEBC8', '#1F6B45' if i < 7 else '#B9770E', 11) + f'<circle cx="{x+39}" cy="30" r="11" fill="#1F6B45"/><text x="{x+39}" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#fff">{n}</text>'
        if i < 7: s += arrow(x + 79, 73, x + 90, 73)
    s += '<text x="370" y="136" font-size="10" text-anchor="middle" fill="#666">Chaque étape alimente la suivante ; une même source de données sert à toutes les productions.</text></svg>'
    return s
def chain_svg():
    nodes = [('6', 'Indices\ndu cas'), ('11', 'Risques'), ('5', 'Lacunes\nCOSO'), ('7', 'Recomman-\ndations'), ('7', 'Indicateurs\n(KPI)')]
    s = f'<svg viewBox="0 0 740 130" class="fig-svg">{DEFS}'
    for i, (n, t) in enumerate(nodes):
        x = 6 + i * 146; s += f'<rect x="{x}" y="20" width="126" height="84" rx="12" fill="#fff" stroke="#1F6B45" stroke-width="1.4"/><text x="{x+63}" y="56" font-size="26" font-weight="700" text-anchor="middle" fill="#1F6B45">{n}</text>'
        for j, l in enumerate(t.split('\n')): s += f'<text x="{x+63}" y="{76+j*13}" font-size="11" text-anchor="middle" fill="#17231D">{esc(l)}</text>'
        if i < 4: s += arrow(x + 128, 62, x + 144, 62)
    s += '<text x="370" y="122" font-size="10" text-anchor="middle" fill="#666">Fil conducteur imposé : risque identifié → lacune de contrôle (COSO) → décision proposée → indicateur de suivi.</text></svg>'
    return s
def arch_svg():
    s = f'<svg viewBox="0 0 740 300" class="fig-svg">{DEFS}'
    s += box(270, 6, 200, 46, 'data/paymaroc.json', 'source unique de vérité', '#FBEBC8', '#B9770E')
    s += box(20, 96, 150, 44, 'tools/build.py', 'contrôles + data.js + Excel')
    s += box(200, 96, 150, 44, 'build_excel_view.py', 'valeurs recalculées')
    s += box(380, 96, 150, 44, 'export_docx / note / pptx', 'extraction du site (Playwright)')
    s += box(560, 96, 160, 44, 'build_pages / build_artifact', 'bundle minifié (esbuild)')
    s += box(20, 190, 150, 44, 'Classeur Excel', '15 feuilles, 466 formules', '#fff')
    s += box(200, 190, 150, 44, 'Site interactif', '17 pages, 3 déploiements', '#fff')
    s += box(380, 190, 150, 44, 'Word · PowerPoint', 'rapport, note, présentation', '#fff')
    s += box(560, 190, 160, 44, 'GitHub Pages · claude.ai', 'versions publiques', '#fff')
    for x in (95, 275, 455, 640): s += arrow(370 if x in (275, 455) else (300 if x == 95 else 440), 52, x, 96)
    for x in (95, 275, 455, 640): s += arrow(x, 140, x, 190)
    s += box(20, 258, 700, 34, 'Contrôles : 10 vérifications du site · 11 contrôles du classeur · 6 comparaisons site/Excel · 3 séries de tests navigateur · recalcul indépendant', '', '#F4F8F5', '#8FB3A0', 10)
    return s + '</svg>'
def perf_svg():
    rows = [('Première image (ms)', 680, 400), ('Contenu affiché (ms)', 1783, 1230), ('Données au démarrage (Ko)', 182, 51), ('Requêtes au démarrage', 15, 3)]
    s = '<svg viewBox="0 0 740 190" class="fig-svg">'; s += '<text x="6" y="14" font-size="10" fill="#666">Simulation : mobile 4G lente, processeur ralenti ×4. Valeurs arrondies ; après = ordre de grandeur (≈).</text>'
    for i, (lab, a, b) in enumerate(rows):
        y = 30 + i * 38; m = max(a, b); s += f'<text x="6" y="{y+12}" font-size="11" fill="#17231D">{lab}</text>'
        s += f'<rect x="200" y="{y}" width="{a/m*400}" height="12" rx="3" fill="#C9D6CE"/><text x="{205+a/m*400}" y="{y+10}" font-size="10" fill="#555">avant : {a}</text>'
        s += f'<rect x="200" y="{y+15}" width="{b/m*400}" height="12" rx="3" fill="#1F6B45"/><text x="{205+b/m*400}" y="{y+25}" font-size="10" fill="#1F6B45" font-weight="700">après : ≈{b}</text>'
    return s + '</svg>'

CSS = """
@page{size:A4;margin:24mm 17mm 20mm 17mm}@page :first{margin:0}
*{box-sizing:border-box}html{font-family:'Liberation Serif',Georgia,'Times New Roman',serif;font-size:10.6pt;line-height:1.46;color:#17231d}
body{margin:0}h1,h2,h3,h4,th,.kick,.cap,.tag,.box b.t,.toc,.callout b{font-family:Inter,'Helvetica Neue',Arial,sans-serif}
h1{font-size:19pt;color:#1f6b45;margin:9mm 0 5mm;padding-bottom:2mm;border-bottom:2px solid #1f6b45;letter-spacing:-.01em;break-before:auto;break-after:avoid}h1.pb{break-before:page;margin-top:0}
h2{font-size:13pt;margin:7mm 0 2.5mm;color:#17231d;break-after:avoid}h3{font-size:11pt;margin:5mm 0 1.5mm;color:#1f6b45;break-after:avoid}
p{margin:0 0 2.6mm;text-align:justify;hyphens:auto}ul,ol{margin:0 0 3mm 5mm;padding:0}li{margin:0 0 1.2mm}
table{width:100%;border-collapse:collapse;margin:2mm 0 1mm;font-family:Inter,Arial,sans-serif;font-size:8.2pt;line-height:1.3;break-inside:auto}
th{background:#1f6b45;color:#fff;text-align:left;padding:1.6mm 2mm;font-weight:600}td{padding:1.5mm 2mm;border-bottom:.3mm solid #d3ddd7;vertical-align:top}
tr{break-inside:avoid}tbody tr:nth-child(even) td{background:#f4f8f5}td.c,th.c{text-align:center}
.cap{font-size:8.6pt;font-weight:700;margin:4mm 0 1mm;color:#17231d;break-after:avoid}.src{font-family:Inter,Arial,sans-serif;font-size:7.6pt;color:#666;margin:0 0 4mm;break-before:avoid}
.fig{break-inside:avoid;margin:2mm 0 3mm}.fig-svg{width:100%;height:auto;display:block}.fig-svg.sq{max-width:112mm;margin:0 auto}.fig-svg text{font-family:Inter,Arial,sans-serif}
.callout{border-left:1.2mm solid #1f6b45;background:#e4f1e9;padding:2.4mm 3.5mm;margin:3mm 0;border-radius:0 2mm 2mm 0;font-size:9.6pt;break-inside:avoid}
.callout.warn{border-color:#b9770e;background:#fbebc8}.callout.lim{border-color:#c2392b;background:#fbe6e3}.callout b{font-size:8.6pt;text-transform:uppercase;letter-spacing:.05em}
.tag{display:inline-block;font-size:7pt;font-weight:700;padding:.2mm 1.6mm;border-radius:2mm;letter-spacing:.03em;white-space:nowrap}
.t-cad{background:#d9e6f5;color:#1c3f73}.t-cho{background:#e4f1e9;color:#1f6b45}.t-hyp{background:#fbebc8;color:#7a4a00}.t-ver{background:#d7eddf;color:#1b5e3a}.t-nv{background:#f9dcd8;color:#8b1e14}
.z{display:inline-block;min-width:6mm;text-align:center;font-weight:700;border-radius:1.5mm;padding:0 1mm}.z-hi{background:#f9dcd8;color:#c2392b}.z-mid{background:#fbebc8;color:#b9770e}.z-lo{background:#d7eddf;color:#2d7d4f}
.cover{height:297mm;padding:34mm 24mm 24mm;background:linear-gradient(160deg,#e4f1e9 0%,#fff 46%);display:flex;flex-direction:column;break-after:page;position:relative}
.cover .bar{position:absolute;left:0;top:0;right:0;height:9mm;background:#1f6b45}.cover img.lg{width:78mm;margin:6mm 0 18mm}.cover .kick{font-size:9pt;letter-spacing:.14em;text-transform:uppercase;color:#1f6b45;font-weight:700}
.cover h1{font-size:26pt;line-height:1.15;border:0;margin:3mm 0 4mm;padding:0;break-before:auto}.cover .sub{font-size:13pt;color:#4a5a51;font-family:Inter,Arial,sans-serif;margin-bottom:14mm}
.cover .meta{margin-top:auto;font-family:Inter,Arial,sans-serif;font-size:9pt;color:#4a5a51;line-height:1.6;border-top:.4mm solid #1f6b45;padding-top:4mm}
.toc{font-size:9.2pt}.toc div{display:flex;gap:2mm;padding:.75mm 0;border-bottom:.25mm dotted #aab8af}.toc .n{width:9mm;color:#1f6b45;font-weight:700}.toc .t{flex:1}.toc .pg{width:8mm;text-align:right;font-weight:600}.toc .l2 .n{padding-left:5mm;color:#777;font-weight:500}.toc .l2{font-size:8.6pt;color:#3d4a43;padding:.45mm 0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:5mm}.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin:3mm 0}.kpis div{border:.3mm solid #d3ddd7;border-radius:2mm;padding:2.5mm;text-align:center;font-family:Inter,Arial,sans-serif;font-size:7.8pt;color:#555}.kpis b{display:block;font-size:17pt;color:#1f6b45;line-height:1.1}
code{font-family:'DejaVu Sans Mono',monospace;font-size:8pt;background:#eef3f0;padding:.2mm 1mm;border-radius:1mm}
"""
H1 = []   # (id, numéro, titre, niveau)
def h(level, num, title, cls=''):
    sid = f"s{num.replace('.', '_')}"; annex = num.isalpha(); H1.append((sid, '' if annex else num, title, level))
    return f'<h{level} id="{sid}" class="{cls}">{"" if annex else num + " "}{esc(title)}</h{level}>'
TAG = {'cad': '<span class="tag t-cad">CADRE IMPOSÉ</span>', 'cho': '<span class="tag t-cho">CHOIX DE L\'ASSISTANT</span>', 'hyp': '<span class="tag t-hyp">HYPOTHÈSE</span>', 'ver': '<span class="tag t-ver">VÉRIFIÉ</span>', 'nv': '<span class="tag t-nv">NON VÉRIFIÉ</span>'}
def cap(kind, n, t, src=''): return f'<div class="cap">{kind} {n}. {esc(t)}</div>'
def src(t): return f'<div class="src">{t}</div>'

def body():
    B = []
    A = B.append
    # ------------------------------------------------------------------ 1
    A(h(1, '1', 'Objet du document et conventions de lecture', 'pb'))
    A("""<p>Ce rapport décrit <b>comment</b> les livrables du Sujet 04 (« Maîtrise des risques d'une fintech en phase de croissance », cas PayMaroc) ont été produits : les fondements théoriques mobilisés, la démarche suivie étape par étape, l'outillage, les contrôles de qualité, les erreurs rencontrées et les limites. Il répond à la demande du groupe G5 de disposer d'un compte rendu complet des processus et démarches de travail, sur le plan théorique comme sur le plan pratique.</p>""")
    A(h(2, '1.1', 'Qui a fait quoi'))
    A("""<p>Le groupe G5 (BENCHRIF Mohamed Youssef, ABERCHAN Youssef) est le <b>propriétaire et le responsable du dossier</b>. Les analyses, documents et le site ont été produits avec l'assistance d'un assistant d'intelligence artificielle (Claude, Anthropic), à partir d'instructions successives données par le groupe. L'assistant a rédigé des premiers jets de l'analyse (risques, cotations, diagnostic, recommandations), généré les fichiers (Word, Excel, PowerPoint), construit et publié le site, puis vérifié le résultat. Les choix de contenu sont donc des <b>propositions</b> que le groupe doit comprendre, valider et pouvoir défendre : le livret évalue la soutenance individuelle et précise que les deux membres doivent savoir expliquer toutes les parties.</p>""")
    A(h(2, '1.2', 'Étiquettes utilisées dans ce document'))
    A(f"""<table><thead><tr><th style="width:34mm">Étiquette</th><th>Signification</th></tr></thead><tbody>
<tr><td>{TAG['cad']}</td><td>Exigence ou limite fixée par le livret de projet ou par la consigne initiale.</td></tr>
<tr><td>{TAG['cho']}</td><td>Décision de conception prise par l'assistant, non imposée : à valider ou à retirer par le groupe.</td></tr>
<tr><td>{TAG['hyp']}</td><td>Information fictive ajoutée pour faire vivre le cas (volumes, délais, effectifs, cibles). Toujours signalée comme telle dans les livrables.</td></tr>
<tr><td>{TAG['ver']}</td><td>Résultat contrôlé par un test, un recalcul ou une lecture du fichier produit.</td></tr>
<tr><td>{TAG['nv']}</td><td>Point qui n'a pas pu être vérifié dans la session (voir la section 8).</td></tr></tbody></table>""")
    A(h(2, '1.3', 'Sources réellement consultées'))
    A("""<ul><li><b>Livret de projet « Contrôle continu intégré 5GF »</b> (12 pages) et <b>répartition des groupes</b> : lus intégralement. Ils fixent le cadre, le barème, les livrables et la grille de notation.</li>
<li><b>Consigne initiale du groupe</b> : le cas PayMaroc, les six indices de départ, le périmètre méthodologique, l'ordre des étapes et les cinq vérifications de qualité.</li>
<li><b>Référentiel COSO (2013)</b> : l'assistant s'est appuyé sur sa connaissance générale du référentiel (objectifs, cinq composantes, dix-sept principes). Le texte officiel n'a pas été consulté dans la session.</li>
<li><b>Supports de cours</b> de la professeure : <b>non fournis</b>. Les définitions utilisées doivent donc être confrontées aux supports.</li></ul>""")
    A('<div class="callout warn"><b>À retenir</b><br>Les références citées dans les livrables se limitent à COSO (2013), au livret et aux supports de cours de l\'école ; aucune autre source externe n\'a été consultée. Rien n\'a été recopié d\'un document tiers : le contenu est une rédaction originale, fondée sur le cas et sur les connaissances générales de l\'assistant.</div>')
    # ------------------------------------------------------------------ 2
    A(h(1, '2', 'Le cadre imposé par le livret'))
    A(f"""<p>{TAG['cad']} Le livret impose un seul projet intégré par binôme : « chaque risque prioritaire doit être relié à un problème de gouvernance ou de contrôle interne, puis à une recommandation concrète ». Le tableau 1 résume ce qui a structuré tout le travail.</p>""")
    A('<div class="cap">Tableau 1. Les contraintes du livret et de la consigne</div><table><thead><tr><th style="width:38mm">Domaine</th><th>Contrainte</th></tr></thead><tbody>'
      '<tr><td><b>Acquis autorisés</b></td><td>Contrôle interne, séances 1 à 7 (fondements, limites, acteurs et responsabilités, cinq composantes COSO 2013, circulation de l\'information). Gestion des risques financiers, séances 1 à 4 (identification, typologie, cartographie qualitative, gouvernance et conflits d\'intérêts).</td></tr>'
      '<tr><td><b>Hors périmètre</b></td><td>Modèles quantitatifs de risque de marché ou de crédit, gestion actif-passif, actuariat et solvabilité, dérivés de couverture, simulations avancées, audit détaillé des cycles, et le référentiel sectoriel réservé au sujet 02. Aucune de ces techniques n\'est utilisée.</td></tr>'
      '<tr><td><b>Barème</b></td><td>Probabilité P et gravité G de 1 à 5, justifiées par un indice du cas ; priorité indicative : 1–5 faible, 6–12 modéré, 15–25 élevé. Le produit P × G est « une règle pédagogique de classement », jamais une probabilité statistique, une perte attendue ou une mesure financière.</td></tr>'
      '<tr><td><b>Registre</b></td><td>Au moins huit risques propres au cas, avec cause, événement de risque et conséquence distincts, cotation justifiée et mesure de contrôle associée.</td></tr>'
      '<tr><td><b>Recommandations</b></td><td>Au moins cinq, suivant la chaîne risque → lacune COSO → action → responsable → indicateur, avec bénéfice, faisabilité et limites.</td></tr>'
      '<tr><td><b>Livrables</b></td><td>Rapport (12 à 16 pages hors annexes, APA 7), classeur Excel, matrice des responsabilités et schémas, note de décision d\'une page, présentation de 10 à 12 diapositives (12 minutes + 8 minutes de questions). Tous doivent mener à la même conclusion.</td></tr>'
      '<tr><td><b>Honnêteté</b></td><td>Toute information complémentaire (volumes, délais, effectifs, niveaux de service) est explicitement signalée « Hypothèse ».</td></tr>'
      '<tr><td><b>Évaluation</b></td><td>20 points : notions (3), identification et typologie (3), cartographie et priorités (3), contrôle interne COSO (4), gouvernance et parties prenantes (3), recommandations et livrables (2), soutenance individuelle (2).</td></tr></tbody></table>')
    A(src('Source : livret de projet (EMSI Tanger, s. d.) et consigne du groupe G5.'))
    # ------------------------------------------------------------------ 3
    A(h(1, '3', 'Fondements théoriques mobilisés', 'pb'))
    A('<p>Cette section présente les notions sur lesquelles repose le travail et indique, pour chacune, la manière dont elle a été utilisée. Les définitions sont celles du référentiel et de la pratique courante ; elles sont à rapprocher des supports de cours.</p>')
    A(h(2, '3.1', 'Le contrôle interne et le référentiel COSO (2013)'))
    A("""<p>Le COSO définit le contrôle interne comme un <b>processus</b> mis en œuvre par l'organe de gouvernance, la direction et le personnel, destiné à fournir une <b>assurance raisonnable</b> quant à la réalisation d'objectifs relatifs aux opérations, au reporting et à la conformité. Cette définition contient deux idées essentielles pour le projet : le contrôle interne n'est pas une fonction mais un processus qui engage tous les acteurs, et il ne garantit jamais une maîtrise absolue.</p>
<p><b>Les cinq composantes</b> forment l'ossature du diagnostic : l'environnement de contrôle (intégrité, structures, responsabilités), l'évaluation des risques, les activités de contrôle, l'information et la communication, le pilotage et la surveillance. Le référentiel les décline en <b>dix-sept principes</b>. <b>Limites inhérentes</b> : jugement humain faillible, rapport coût/bénéfice des contrôles, collusion, contournement par la direction, défaillances simples.</p>""")
    A(f"""<p><b>Usage dans le projet.</b> {TAG['cad']} Les cinq composantes sont évaluées sous l'angle imposé par le sujet : l'<b>alerte</b>, l'<b>information</b> et le <b>suivi</b>. Pour chacune, le diagnostic relie des observations concrètes du cas à des principes précis (par exemple les principes 13 à 15 pour l'information et la communication). {TAG['cho']} Le niveau de maturité de 1 à 4 est une échelle qualitative propre à l'assistant (1 informel, 2 partiel, 3 défini et appliqué, 4 piloté), non issue du référentiel.</p>""")
    A(h(2, '3.2', 'Identification, typologie et chaîne de causalité du risque'))
    A("""<p>Un risque est un événement incertain pouvant affecter la réalisation des objectifs. Pour éviter la confusion la plus fréquente, le projet applique une <b>chaîne de causalité en trois maillons</b> : la <b>cause</b> (situation qui rend l'événement possible), l'<b>événement de risque</b> (ce qui se produit) et la <b>conséquence</b> (effets financier, opérationnel et réputationnel). Un risque est typé selon la <b>nature de son impact principal</b> : opérationnel (processus, systèmes, tiers), financier (pertes, tensions sur les fonds) ou de conformité (exigences applicables à l'activité).</p>
<p>La démarche d'identification est <b>ancrée dans le cas</b> : chacun des six indices de départ doit alimenter au moins un risque. Quand un risque pertinent n'a aucun indice direct (par exemple la fraude), il est conservé mais qualifié d'<b>inférence</b> et coté avec prudence ; voir le point 3.6.</p>""")
    A(h(2, '3.3', 'Cotation qualitative et cartographie P × G'))
    A("""<p>La cotation attribue à chaque risque une probabilité (1 à 5) et une gravité (1 à 5). Ces échelles sont <b>ordinales</b> : un 4 n'est pas « deux fois » un 2. C'est pourquoi le livret qualifie le produit P × G de règle de classement et non de mesure : multiplier deux rangs ordinaux produit un score commode pour trier, pas une grandeur. La matrice 5 × 5 (figure 1) regroupe les risques en trois zones.</p>""")
    A(f'<div class="fig">{heatmap_svg()}<div class="cap" style="text-align:center">Figure 1. Cartographie qualitative P × G des onze risques</div>{src("Source : registre du projet. Zones : élevé 15–25 (rouge), modéré 6–12 (orange), faible 1–5 (vert).")}</div>')
    A(f"""<p>{TAG['cho']} <b>Règle de départage.</b> Le barème ne dit pas comment ordonner deux risques de même score. L'assistant a retenu : score décroissant, puis gravité décroissante, puis probabilité décroissante, puis ordre des identifiants. Exemple : R01 (4 × 5) précède R04 (5 × 4) parce que sa gravité est maximale. Cette règle est écrite dans les livrables et implémentée par formule dans le classeur.</p>""")
    A(h(2, '3.4', 'Gouvernance, parties prenantes et conflits d\'objectifs'))
    A("""<p>La gouvernance répond à trois questions : <b>qui décide</b>, <b>qui est responsable</b>, <b>qui est informé</b>. Le projet mobilise quatre outils. (1) La <b>cartographie des parties prenantes</b>, internes (Direction, Produit/Commerce, Tech/IT, Opérations, Support, Contrôle interne) et externes (prestataire technologique, clients, partenaires bancaires, régulateur), avec leur pouvoir et leur intérêt. (2) L'analyse des <b>conflits d'objectifs</b>, c'est-à-dire des situations où deux acteurs sont légitimement poussés vers des buts opposés, ici surtout la vitesse commerciale contre la validation préalable. (3) La <b>matrice RACI</b> (Réalise, Approuve, Consulté, Informé), avec la règle <b>un seul « A » par activité</b> : sans approbateur unique, la responsabilité se dilue. (4) La <b>séparation des tâches</b> : celui qui développe, celui qui valide et celui qui déploie ne doivent pas être confondus.</p>
<p>Le compromis central du sujet (rapidité commerciale, niveau de risque acceptable, solidité des contrôles) est traité par une <b>appétence qualitative au risque</b> : des règles écrites qui disent, domaine par domaine, ce que l'organisation accepte ou non.</p>""")
    A(h(2, '3.5', 'Gestion des incidents et circuit d\'alerte'))
    A("""<p>Un incident suit un cycle : <b>détection, déclaration, classification, escalade, traitement, clôture, retour d'expérience</b>. La classification est le point faible du cas (les incidents sont transmis au support sans criticité). Elle conditionne tout le reste : un incident grave traité comme un incident ordinaire amplifie les autres risques. Dans le référentiel COSO, ce dispositif relève de l'<b>information et communication</b> (l'alerte arrive-t-elle à la bonne personne ?) et du <b>pilotage et surveillance</b> (l'anomalie donne-t-elle lieu à un suivi et à une amélioration ?).</p>""")
    A(f"""<p>{TAG['cho']} <b>Règle de criticité.</b> La criticité retenue est le <b>niveau le plus élevé</b> parmi quatre dimensions (disponibilité du service, impact financier, conformité et données, étendue), et non leur somme : un seul critère grave suffit à qualifier l'incident de grave. Quatre niveaux (C1 à C4) ont des délais cibles de prise en charge de 15 minutes, 1 heure, 4 heures et 24 heures {TAG['hyp']} (hypothèse H11).</p>""")
    A(h(2, '3.6', 'Honnêteté méthodologique : fait, inférence, hypothèse'))
    A(f"""<p>La consigne impose de séparer ce qui est établi de ce qui est supposé. Le projet distingue trois statuts. <b>Fait du cas</b> : fourni par le livret (6 risques s'appuient sur un indice direct). <b>Inférence</b> : risque déduit des lacunes observées, sans indice direct, avec une probabilité cotée prudemment (5 risques : R07, R08, R09, R10, R11). <b>Hypothèse</b> : information ajoutée par le groupe (13 hypothèses, H01 à H13, listées en annexe). Cette classification est visible dans le registre, dans le rapport et dans le site (mode transparence).</p>""")
    A(h(2, '3.7', 'Principes d\'ingénierie et d\'apprentissage mobilisés'))
    A(f"""<p>{TAG['cho']} Au-delà du fond, la production repose sur des principes généraux d'ingénierie, appliqués ici à un projet académique : une <b>source unique de vérité</b> (chaque donnée n'existe qu'à un endroit, tous les livrables en sont dérivés, ce qui garantit la cohérence exigée) ; la <b>traçabilité</b> (chaque chiffre renvoie à son origine) ; la <b>vérification automatique</b> (des contrôles rejouables plutôt que des relectures) ; la <b>divulgation progressive</b> (du résumé au détail) ; et le <b>double codage</b> de l'information visuelle (couleur et libellé, jamais la couleur seule). Pour le mode entraînement, l'assistant s'est inspiré du principe de la <b>répétition espacée</b> (système de boîtes de Leitner, 1972) : les fiches échouées reviennent plus souvent. C'est une version simplifiée, sans calendrier de révision.</p>""")
    # ------------------------------------------------------------------ 4
    A(h(1, '4', 'La démarche pratique, étape par étape', 'pb'))
    A(f'<p>La consigne fixait un ordre de travail (du cadrage aux recommandations) et des vérifications finales. L\'assistant l\'a suivi en le découpant en huit étapes, dont la dernière (production des livrables et contrôle de leur cohérence) est un ajout de sa part. La figure 2 les résume.</p><div class="fig">{flow_svg()}<div class="cap" style="text-align:center">Figure 2. Les huit étapes de la démarche</div></div>')
    A(h(2, '4.1', 'Étape 1 : cadrage du scénario et hypothèses'))
    A(f"""<p><b>Entrées</b> : livret, consigne. <b>Travail</b> : lecture intégrale des deux PDF ; extraction des contraintes (tableau 1) ; description de PayMaroc (fintech de portefeuille électronique) ; liste des six indices de départ. <b>Décision</b> : tout chiffre absent du livret devient une hypothèse numérotée. <b>Sortie</b> : 13 hypothèses (tableau 2), chacune citée dans les livrables par son numéro.</p>
<div class="cap">Tableau 2. Hypothèses fictives retenues</div>{hyp_table()}{src("Source : analyse du groupe. Aucune de ces informations ne provient du livret.")}""")
    A(h(2, '4.2', 'Étape 2 : registre des risques'))
    A(f"""<p><b>Méthode.</b> Pour chaque indice, l'assistant a cherché ce qui pourrait mal se passer (événement de risque), pourquoi c'est possible (cause) et ce que cela coûterait (conséquences). Les risques sont ensuite typés et reliés à un responsable et à une mesure de contrôle. <b>Résultat</b> : onze risques (six opérationnels, trois financiers, deux de conformité), dont les quatre premiers du classement sont R01 (défaillance du prestataire unique), R04 (incident critique mal traité), R02 (mise en production défectueuse) et R03 (pertes sur opérations annulées).</p>""")
    A(f"""<p><b>Contrôle de couverture.</b> Les six indices sont tous exploités (tableau 3). La remontée est automatique : le contrôle de qualité du site échoue si un indice n'alimente aucun risque.</p><div class="cap">Tableau 3. Couverture des indices du cas</div>{trace_table()}{src("Source : registre du projet.")}""")
    A(h(2, '4.3', 'Étape 3 : cotation et justification'))
    A(f"""<p>Chaque probabilité et chaque gravité est accompagnée d'une justification écrite qui cite un indice (« Hausse des annulations déjà constatée, indice 1 »). Les risques d'inférence reçoivent des probabilités basses (1 à 3) avec la mention explicite qu'aucun indice direct n'existe. Le tableau 4 donne le registre synthétique classé.</p><div class="cap">Tableau 4. Registre des risques classé (cotation actuelle)</div>{risk_table()}{src("Source : registre du projet ; départage par score, gravité, probabilité, identifiant.")}""")
    A(f'<div class="callout warn"><b>Point de vigilance</b><br>Les cotations sont des <b>appréciations qualitatives</b> de l\'assistant. Elles sont défendables parce qu\'adossées à un indice, mais d\'autres cotations resteraient défendables. Le groupe doit pouvoir expliquer chaque note ; le mode « entraînement » du site génère une fiche « défendre la cotation de Rxx » pour chacun des onze risques.</div>')
    A(h(2, '4.4', 'Étape 4 : acteurs, gouvernance et matrice RACI'))
    A("""<p><b>Résultat</b> : dix parties prenantes (six internes, quatre externes) avec rôle, objectif, pouvoir et intérêt ; <b>six conflits d'objectifs</b> (par exemple Produit/Commerce contre Contrôle interne : vitesse de mise sur le marché contre validation préalable) ; une <b>carte acteurs–risques</b> distinguant pour chaque risque son pilote, les acteurs qui contribuent à sa cause et ceux qui en subissent l'impact ; deux <b>schémas de gouvernance</b> (actuel, avec un Contrôle interne à l'écart de la décision, et cible, avec un comité mensuel Risques & Incidents, une validation avant mise en production et un registre unique) ; une <b>matrice RACI de douze activités</b> avec un seul approbateur par ligne. Le principe directeur : l'opérationnel porte le risque, le Contrôle interne donne un avis indépendant et suit les actions, la Direction arbitre.</p>""")
    A(h(2, '4.5', 'Étape 5 : diagnostic des cinq composantes COSO'))
    A(f"""<p>Pour chaque composante, l'assistant a rédigé la question à documenter (celle du livret), trois observations concrètes tirées du cas, la lacune qui en résulte, puis les trois lectures alerte / information / suivi. Les deux composantes les plus faibles, <b>Information et communication</b> et <b>Pilotage et surveillance</b> (maturité 1 sur 4), sont celles par lesquelles une alerte devrait circuler et être suivie.</p><div class="cap">Tableau 5. Diagnostic COSO synthétique</div>{coso_table()}{src("Source : analyse du groupe ; échelle de maturité qualitative (hypothèse H12).")}""")
    A(h(2, '4.6', 'Étape 6 : dispositif d\'incidents'))
    A("""<p>Le dispositif comprend un <b>circuit en sept étapes</b> (détecter, déclarer, classer, router et escalader, traiter, clôturer, réviser), une <b>grille de criticité C1 à C4</b> avec délais cibles et destinataires, et un <b>tableau de suivi</b> de huit incidents d'exemple (fictifs, H13) reliés chacun à un risque, un responsable, une cause racine et une action. Le site propose un simulateur de classification : on choisit un niveau sur chacune des quatre dimensions et la criticité s'affiche avec ses délais et ses destinataires.</p>""")
    A(h(2, '4.7', 'Étape 7 : recommandations'))
    A(f"""<p>Sept recommandations suivent la chaîne imposée. L'ordre de priorité est une <b>appréciation qualitative</b> de l'assistant, non calculée : il tient compte du score des risques couverts, de la position de la lacune dans le diagnostic COSO et de la faisabilité (effort, dépendances). Les quatre premières sont à lancer dans les 30 premiers jours. Chaque recommandation précise le bénéfice attendu, la faisabilité et les limites, y compris celles du plan lui-même : le risque R01 reste à 15 (élevé) après toutes les actions, car un contrat ne remplace pas une solution de secours complète.</p><div class="cap">Tableau 6. Les sept recommandations</div>{reco_table()}{src("Source : analyse du groupe. Cibles chiffrées des indicateurs : hypothèse H11.")}""")
    A(f"""<p>{TAG['cho']} <b>Levier et simulation de plan.</b> Pour aider à hiérarchiser, l'assistant a ajouté un indicateur de <b>levier</b> : la réduction de score cumulée sur les risques couverts lorsqu'une recommandation est seule active. Pour chaque risque, P et G avancent de leur valeur actuelle vers une valeur cible, en proportion des recommandations actives qui le couvrent, avec arrondi. Avec les sept actions, les risques élevés passent de 4 à 1 et le score moyen de 12,8 à 7,1. <b>Ce mécanisme n'appartient pas au cours</b> : c'est une illustration qualitative fondée sur des cibles hypothétiques (H12). Il est présenté comme telle partout, et peut être retiré sans altérer le dossier.</p>""")
    A(h(2, '4.8', 'Étape 8 : production des livrables et cohérence'))
    A(f"""<p>Les cinq livrables imposés ont été produits à partir d'une <b>même source de données</b> : le rapport Word (22 pages dont 14 avant les annexes après conversion de contrôle, annexe H comprise), le classeur Excel (15 feuilles, 466 formules), la matrice des responsabilités (pages du site et feuille RACI), la note de décision d'une page, la présentation de 12 diapositives avec notes d'orateur. S'y ajoutent un site interactif de 17 pages et un mode d'entraînement. Le fil conducteur est repris tel quel dans tous les documents (figure 3).</p><div class="fig">{chain_svg()}<div class="cap" style="text-align:center">Figure 3. La chaîne commune à tous les livrables</div></div>""")
    # ------------------------------------------------------------------ 5
    A(h(1, '5', 'Le dispositif technique et la chaîne de production'))
    A(f"""<p>{TAG['cho']} Le choix structurant est la <b>source unique de vérité</b> : un fichier <code>data/paymaroc.json</code> contient les risques, cotations, justifications, acteurs, RACI, diagnostic COSO, recommandations, grille d'incidents et hypothèses. Des scripts en dérivent tous les livrables. Modifier une cotation à un endroit la met à jour dans le site, l'Excel, le Word et la présentation après régénération. La figure 4 montre l'architecture.</p><div class="fig">{arch_svg()}<div class="cap" style="text-align:center">Figure 4. Architecture de production</div></div>""")
    A("""<h3>Outils utilisés</h3><table><thead><tr><th style="width:42mm">Besoin</th><th>Outil</th><th>Rôle</th></tr></thead><tbody>
<tr><td>Données et scripts</td><td>JSON, Python 3, JavaScript</td><td>Modèle de données, génération des fichiers, interface du site</td></tr>
<tr><td>Classeur Excel</td><td>openpyxl</td><td>Feuilles, formules, validations, mises en forme conditionnelles, graphiques</td></tr>
<tr><td>Documents Word et PowerPoint</td><td>python-docx, python-pptx</td><td>Mise en page, tableaux, images, notes d'orateur, masque des diapositives</td></tr>
<tr><td>Vérification des calculs</td><td>LibreOffice (tableur indépendant)</td><td>Recalcul des 466 formules, conversion en PDF pour contrôler la pagination</td></tr>
<tr><td>Tests d'interface</td><td>Playwright (Chromium)</td><td>Ouverture des pages, clics, mesures, captures d'écran, génération de ce PDF</td></tr>
<tr><td>Optimisation</td><td>esbuild</td><td>Regroupement et minification des scripts et des styles</td></tr>
<tr><td>Versionnage et publication</td><td>Git, GitHub, GitHub Pages, page privée claude.ai</td><td>Historique, relecture, publication du site en trois endroits</td></tr></tbody></table>""")
    A(h(2, '5.1', 'Génération des livrables depuis le site rendu'))
    A("""<p>Le rapport Word et la note ne sont pas rédigés deux fois : le rapport existe sous forme de page du site, construit à partir des données, et un script extrait sa structure (titres, paragraphes, tableaux, figures en images) pour l'écrire en Word. Cette méthode évite les divergences entre le site et le document. Revers de la médaille : un défaut de la page du site se répercute dans le Word, ce qui est arrivé une fois (voir la section 8).</p>""")
    A(h(2, '5.2', 'Optimisation du chargement'))
    A(f"""<p>Une passe d'optimisation a réduit le temps de chargement : regroupement et minification des scripts, styles intégrés à la page, chargement à la demande des pages lourdes (classeur de 100 Ko, rapport, entraînement), texte courant en police système (aucune police externe bloquante), police des titres chargée après l'affichage et écran de démarrage immédiat. La figure 5 compare les mesures avant et après, dans une simulation de mobile en 4G lente.</p><div class="fig">{perf_svg()}<div class="cap" style="text-align:center">Figure 5. Chargement du site, avant et après optimisation</div>{src("Source : mesures du projet (Playwright, réseau et processeur bridés). Résultats simulés, non obtenus sur un téléphone réel.")}</div>""")
    A(h(2, '5.3', 'Accessibilité et conception visuelle'))
    A("""<p>Les choix visuels suivent quelques règles : le niveau de risque est toujours exprimé par une couleur <b>et</b> un libellé ; les animations respectent le réglage système « réduire les animations » ; les contrôles se manipulent au clavier (recherche, curseur de compromis, fiches d'entraînement) ; le contraste est vérifié visuellement en mode clair et sombre. L'identité visuelle (logo en grille 3 × 3, case ambre pour le risque repéré) reprend la matrice de risques. <b>Limite</b> : aucun audit d'accessibilité complet (lecteur d'écran, contraste mesuré) n'a été réalisé.</p>""")
    # ------------------------------------------------------------------ 6
    A(h(1, '6', 'Chronologie des demandes et des réalisations'))
    A("""<p>Le travail s'est déroulé par itérations à partir des demandes du groupe. Chaque itération s'est terminée par une vérification avant livraison. Le tableau 7 en donne la trace.</p>
<div class="cap">Tableau 7. Séquence du travail</div><table><thead><tr><th style="width:8mm">#</th><th style="width:44mm">Demande du groupe</th><th>Réalisation</th><th style="width:44mm">Vérification</th></tr></thead><tbody>
<tr><td>1</td><td>Cadrage et site avec tableau de bord</td><td>Lecture des PDF ; modèle de données ; site multi-pages ; registre, cartographie, acteurs, RACI, COSO, incidents, recommandations ; rapport, note et présentation intégrés</td><td>Tests navigateur sans erreur ; captures ; pagination du rapport par conversion</td></tr>
<tr><td>2</td><td>Fichiers Word, Excel, PowerPoint</td><td>Rapport, note et présentation générés depuis le site ; premier classeur Excel</td><td>Conversion PDF ; recalcul Excel ; nombre de pages</td></tr>
<tr><td>3</td><td>Dépôt GitHub, relecture, fusion, branche principale</td><td>Branche, demande de fusion, fusion, création de <code>main</code></td><td>Lecture de l'état distant</td></tr>
<tr><td>4</td><td>Publication en ligne et adresse personnalisée</td><td>Page privée claude.ai ; dépôt public et GitHub Pages ; correction de l'arborescence envoyée</td><td>Comparaison octet à octet des fichiers en ligne</td></tr>
<tr><td>5</td><td>Plus d'interactivité et de transparence</td><td>Fiche de calcul des scores, mode transparence, traçabilité, simulateur de plan, recherche</td><td>Tests de fonctionnalités</td></tr>
<tr><td>6</td><td>Grille de notation et mode entraînement</td><td>Page de grille (couverture du dossier) ; 73 fiches ; jury simulé ; annexe F du rapport</td><td>Tests ; relecture des vérifications automatiques</td></tr>
<tr><td>7</td><td>Excel détaillé, calculs et tableaux</td><td>15 feuilles, simulateur, 11 contrôles, graphiques ; page Excel du site ; annexe G</td><td>Recalcul indépendant ; comparaison site/Excel</td></tr>
<tr><td>8</td><td>Logo partout</td><td>Création du logo ; site, rapport, note, PowerPoint (masque), Excel</td><td>Lecture des fichiers produits ; rendu PDF</td></tr>
<tr><td>9</td><td>Site plus rapide</td><td>Optimisation (section 5.2)</td><td>Mesures avant/après ; 17 pages en accès direct</td></tr>
<tr><td>10</td><td>Apparence créative et transitions</td><td>Icônes, anneaux, héros, heatmap tactile, transitions</td><td>Tests ; échantillonnage image par image de l'animation</td></tr>
<tr><td>11</td><td>Ce rapport</td><td>Rapport méthodologique (PDF)</td><td>Relecture du PDF</td></tr></tbody></table>""")
    A(src('Source : historique du projet (dépôt Git de travail).'))
    # ------------------------------------------------------------------ 7
    A(h(1, '7', 'Contrôle qualité et validation'))
    A(f"""<p>La consigne fixait cinq vérifications avant de finaliser chaque livrable. Elles ont été transformées en <b>contrôles automatiques</b> rejouables (tableau 8), puis complétées par des tests techniques.</p>
<div class="cap">Tableau 8. Les cinq vérifications de la consigne et leur preuve</div><table><thead><tr><th style="width:52mm">Vérification imposée</th><th>Comment elle est contrôlée</th><th style="width:20mm">Statut</th></tr></thead><tbody>
<tr><td>Cause, événement et conséquence distincts sur chaque risque</td><td>Contrôle du site (champs renseignés, cause ≠ événement) ; contrôle de la feuille Contrôles du classeur</td><td>{TAG['ver']}</td></tr>
<tr><td>Aucune méthode hors périmètre</td><td>Recherche automatique des termes exclus dans toutes les données (hors la phrase de cadrage qui les cite) ; relecture</td><td>{TAG['ver']}</td></tr>
<tr><td>Cinq composantes COSO avec observations concrètes</td><td>Contrôle : cinq composantes, au moins trois observations chacune, angle alerte/information/suivi</td><td>{TAG['ver']}</td></tr>
<tr><td>Cinq recommandations minimum selon la chaîne risque → COSO → action → KPI</td><td>Contrôle : sept recommandations complètes ; chaque risque couvert par au moins une recommandation</td><td>{TAG['ver']}</td></tr>
<tr><td>Hypothèses signalées et cohérence entre livrables</td><td>Chaque renvoi H01 à H13 pointe vers une hypothèse existante ; source de données unique ; six résultats comparés entre Excel et site, identiques</td><td>{TAG['ver']}</td></tr></tbody></table>""")
    A(f"""<h3>Tests techniques</h3><div class="kpis"><div><b>10</b>contrôles du site</div><div><b>11</b>contrôles du classeur</div><div><b>6</b>comparaisons site / Excel</div><div><b>3</b>séries de tests navigateur</div></div>
<ul><li><b>Calculs.</b> Les 466 formules du classeur ont été recalculées par un tableur indépendant : aucune erreur ; les résultats (4 risques élevés, score moyen 12,8, 7,1 après plan complet, rang des risques) correspondent à ceux du site.</li>
<li><b>Interface.</b> Trois séries de tests pilotent un navigateur : tableau de bord, compromis, surbrillance, page Excel, simulateur du registre, recherche, plan d'action, traçabilité, filtres, entraînement, grille, transitions, affichage étroit sans débordement. Elles ont été rejouées sur la version de développement, la version publique et la version claude.ai.</li>
<li><b>Accès direct.</b> Chacune des 17 pages a été ouverte sur une visite neuve pour détecter les erreurs de chargement.</li>
<li><b>Documents.</b> Les fichiers Word, PowerPoint et Excel ont été convertis en PDF pour contrôler la mise en page et la pagination.</li></ul>""")
    # ------------------------------------------------------------------ 8
    A(h(1, '8', 'Anomalies rencontrées et corrections'))
    A("""<p>Cette section est volontairement transparente : elle liste les défauts découverts pendant le travail. Ils ont tous été corrigés, mais ils montrent où le risque d'erreur se concentre.</p>
<div class="cap">Tableau 9. Anomalies et corrections</div><table><thead><tr><th style="width:55mm">Anomalie</th><th>Cause</th><th style="width:48mm">Correction</th></tr></thead><tbody>
<tr><td>Structure de la page « rapport » cassée après la figure des scénarios</td><td>Une expression régulière trop gourmande avait supprimé du code HTML ; le reste du rapport se retrouvait imbriqué</td><td>Remplacée par un paramètre explicite ; découverte lors de l'export Word</td></tr>
<tr><td>Barres du classement affichées vides</td><td>Éléments « en ligne » ignorant largeur et hauteur</td><td>Affichage en bloc ; découvert à la vérification du site publié</td></tr>
<tr><td>Images PNG du logo vides au premier export</td><td>Image locale bloquée dans une page de test</td><td>Rendu par navigation directe vers le fichier</td></tr>
<tr><td>Défilement horizontal sur téléphone</td><td>Grilles et tableaux sans largeur minimale</td><td>Largeurs minimales, conteneurs défilants</td></tr>
<tr><td>Compteur « incidents suivis » surévalué (Excel)</td><td>La ligne de note sous le tableau était comptée</td><td>Comptage sur la colonne de criticité</td></tr>
<tr><td>Dépôt public sans dossiers (fichiers à plat)</td><td>L'arborescence n'avait pas été conservée lors de l'envoi manuel des fichiers</td><td>Réorganisation et poussée directe</td></tr>
<tr><td>Tests instables après le chargement à la demande</td><td>Les tests supposaient un rendu instantané</td><td>Attente explicite des éléments (défaut des tests, non du site)</td></tr>
<tr><td>Suppression de branche refusée (erreur 403)</td><td>Droits de la session insuffisants</td><td>Opération laissée au propriétaire du dépôt</td></tr></tbody></table>""")
    A(src('Source : journal de travail du projet.'))
    # ------------------------------------------------------------------ 9
    A(h(1, '9', 'Limites et points de vigilance'))
    A("""<div class="callout lim"><b>Ce qu'il faut savoir avant de rendre le dossier</b><br>Le contenu est un <b>premier jet produit par une intelligence artificielle</b>. Il est cohérent et vérifié techniquement, mais il n'a pas été validé par la professeure : le groupe doit le relire, le confronter aux supports de cours et se l'approprier avant remise.</div>
<h3>Limites de fond</h3><ul>
<li><b>Fictif.</b> Le cas est fictif : les 13 hypothèses (volumes, délais, effectifs) ne reposent sur aucune donnée réelle ; les incidents du tableau de suivi sont des exemples.</li>
<li><b>Qualitatif.</b> Les cotations, les niveaux de maturité, les cibles et les délais sont des appréciations. P × G classe ; il ne mesure rien.</li>
<li><b>Définitions.</b> Les supports de cours n'ont pas été consultés : certaines définitions ou conventions (échelle de maturité, grille de criticité) peuvent différer de celles de la professeure.</li>
<li><b>Au-delà du cours.</b> Plusieurs éléments sont des ajouts de l'assistant qui ne figurent pas dans le livret : le levier et la simulation de plan, le triangle du compromis, la règle de départage, la criticité par maximum. Ils sont signalés comme tels ; le groupe peut les garder, les expliquer ou les retirer.</li>
<li><b>Référentiel.</b> Le référentiel COSO n'a pas été relu à la source ; les numéros de principes cités sont à vérifier dans le texte officiel.</li></ul>
<h3>Limites de vérification</h3><ul>
<li>Les fichiers Word, Excel et PowerPoint n'ont pas été ouverts dans Microsoft Office, seulement convertis avec LibreOffice : la pagination exacte peut différer. """ + TAG['nv'] + """</li>
<li>Le site n'a pas été testé sur un téléphone réel ni dans plusieurs navigateurs ; les mesures de vitesse sont simulées. """ + TAG['nv'] + """</li>
<li>Aucun audit complet d'accessibilité n'a été mené. """ + TAG['nv'] + """</li></ul>
<h3>Limites de confidentialité et de propriété</h3><ul>
<li>Le site public est lisible par toute personne qui connaît l'adresse, et propose le téléchargement des quatre fichiers (noms du binôme compris).</li>
<li>Le code publié est minifié ; la version lisible est dans un dépôt privé, dont le propriétaire est le groupe.</li></ul>""")
    # ------------------------------------------------------------------ 10
    A(h(1, '10', 'Recommandations pour la suite'))
    A("""<ol><li><b>Se les approprier.</b> Utiliser le mode entraînement (73 fiches) chacun de son côté, puis le jury simulé de 8 minutes à deux : c'est la meilleure préparation à la soutenance.</li>
<li><b>Confronter aux supports de cours.</b> Vérifier les définitions, l'échelle de maturité, les principes COSO cités et la terminologie de la professeure ; corriger le fichier de données si besoin.</li>
<li><b>Décider du sort des ajouts.</b> Pour chaque élément « au-delà du cours » (levier, simulation, triangle), décider de le garder, de le présenter comme illustration ou de le retirer.</li>
<li><b>Valider ou remplacer les hypothèses</b> avec la professeure ; adapter les cibles chiffrées.</li>
<li><b>Régénérer après toute modification.</b> Modifier <code>data/paymaroc.json</code>, puis relancer les scripts de génération (annexe C) : site, Excel, Word, note et présentation restent cohérents.</li>
<li><b>Contrôler dans les logiciels cibles</b> : ouvrir les trois fichiers dans Word, Excel et PowerPoint, vérifier la pagination et l'affichage.</li>
<li><b>Décider de la diffusion</b> : conserver ou non le site public et ses téléchargements.</li></ol>""")
    # ------------------------------------------------------------------ annexes
    A(h(1, 'A', 'Annexe A : glossaire', 'pb'))
    A("""<table><thead><tr><th style="width:40mm">Terme</th><th>Définition dans ce document</th></tr></thead><tbody>
<tr><td><b>COSO</b></td><td>Référentiel de contrôle interne (2013) : trois catégories d'objectifs, cinq composantes, dix-sept principes.</td></tr>
<tr><td><b>Risque</b></td><td>Événement incertain pouvant affecter les objectifs, décrit par une cause, un événement et des conséquences.</td></tr>
<tr><td><b>P, G, P × G</b></td><td>Probabilité et gravité qualitatives de 1 à 5 ; leur produit sert à classer les risques.</td></tr>
<tr><td><b>Fait / inférence / hypothèse</b></td><td>Statuts d'une information : fournie par le cas, déduite des lacunes, ou ajoutée par le groupe.</td></tr>
<tr><td><b>Lacune de contrôle</b></td><td>Absence ou faiblesse d'un contrôle rattachée à une composante COSO.</td></tr>
<tr><td><b>RACI</b></td><td>Matrice Réalise / Approuve / Consulté / Informé, avec un seul approbateur par activité.</td></tr>
<tr><td><b>Appétence au risque</b></td><td>Niveau de risque qu'une organisation accepte, ici exprimé de façon qualitative par domaine.</td></tr>
<tr><td><b>Criticité C1 à C4</b></td><td>Niveau de gravité d'un incident, déterminé par le critère le plus élevé.</td></tr>
<tr><td><b>Levier</b></td><td>Réduction de score cumulée si une recommandation est seule active (illustration, H12).</td></tr>
<tr><td><b>Source unique de vérité</b></td><td>Principe selon lequel chaque donnée n'existe qu'à un endroit et alimente tous les livrables.</td></tr></tbody></table>""")
    A(h(1, 'B', 'Annexe B : références'))
    refs = ''.join(f'<li style="padding-left:9mm;text-indent:-9mm">{esc(x)}</li>' for x in D['meta']['references'])
    A(f"""<h3>Références citées dans les livrables du projet</h3><ul style="list-style:none;margin-left:0">{refs}</ul>
<h3>Références propres à ce document</h3><ul style="list-style:none;margin-left:0">
<li style="padding-left:9mm;text-indent:-9mm">EMSI Tanger. (s. d.). <i>Répartition des groupes et attribution des projets – Contrôle continu intégré 5GF</i>. École Marocaine des Sciences de l'Ingénieur.</li>
<li style="padding-left:9mm;text-indent:-9mm">Leitner, S. (1972). <i>So lernt man lernen: Angewandte Lernpsychologie</i>. Herder. (Principe de répétition espacée, simplifié dans le mode entraînement.)</li></ul>
<div class="callout warn"><b>À vérifier</b><br>Le COSO (2013), les supports de cours et l'ouvrage de Leitner n'ont <b>pas</b> été consultés à la source dans la session : les références sont citées de mémoire de l'assistant. La troisième référence des livrables (« Supports de cours et TD ») désigne des documents que l'assistant n'a pas reçus : le groupe doit la confirmer avec les intitulés exacts de la professeure, ou la retirer.</div>""")
    A(h(1, 'C', 'Annexe C : structure du projet et régénération'))
    A("""<table><thead><tr><th style="width:55mm">Élément</th><th>Rôle</th></tr></thead><tbody>
<tr><td><code>data/paymaroc.json</code></td><td>Source unique : risques, cotations, justifications, acteurs, RACI, COSO, recommandations, incidents, hypothèses, questions du jury</td></tr>
<tr><td><code>assets/*.js, styles.css</code></td><td>Interface du site (données, composants, vues, rapport, entraînement, classeur, interface)</td></tr>
<tr><td><code>tools/build.py</code></td><td>Contrôles de cohérence, génération des données du site et du classeur Excel</td></tr>
<tr><td><code>tools/build_excel_view.py</code></td><td>Lecture du classeur recalculé pour la page Excel du site</td></tr>
<tr><td><code>tools/export_docx.js</code> + <code>make_docx.py</code></td><td>Rapport Word depuis la page du site</td></tr>
<tr><td><code>tools/export_note.js</code> + <code>make_note_docx.py</code></td><td>Note de décision Word</td></tr>
<tr><td><code>tools/export_pptx.js</code> + <code>make_pptx.py</code></td><td>Présentation PowerPoint</td></tr>
<tr><td><code>tools/capture_interface.js</code> + <code>add_interface_shots.py</code></td><td>Captures de l'interface du site, ajoutées à la diapositive 3 du PowerPoint et à l'annexe H du rapport Word</td></tr>
<tr><td><code>tools/build_pages.py</code>, <code>build_artifact.py</code></td><td>Versions publiables du site (minifiées)</td></tr>
<tr><td><code>tools/test_*.js</code>, <code>perf.js</code></td><td>Tests navigateur et mesures de chargement</td></tr>
<tr><td><code>tools/build_method_report.py</code></td><td>Ce rapport méthodologique</td></tr></tbody></table>
<p class="src">Ordre de régénération après une modification des données : <code>build.py</code>, <code>build_excel_view.py</code>, exports Word / note / PowerPoint, <code>add_interface_shots.py</code> (captures), <code>build_pages.py</code>, puis tests.</p>""")
    return '\n'.join(B)

def toc(nums):
    rows = []
    for sid, num, title, level in H1:
        pg = nums.get(sid, '')
        rows.append(f'<div class="{"l2" if level == 2 else "l1"}"><span class="n">{num}</span><span class="t">{esc(title)}</span><span class="pg">{pg}</span></div>')
    return '<div class="toc">' + ''.join(rows) + '</div>'

def page_html(nums, cover_only=False):
    H1.clear(); content = body()
    cover = f"""<section class="cover"><div class="bar"></div><img class="lg" src="data:image/png;base64,{logo_h_b64}"><div class="kick">Contrôle continu intégré · Contrôle interne × Gestion des risques financiers</div>
<h1>Rapport méthodologique</h1><div class="sub">Processus et démarches de travail : fondements théoriques et mise en pratique<br>Projet PayMaroc, Sujet 04 : maîtrise des risques d'une fintech en phase de croissance</div>
<div class="callout" style="margin:0;max-width:128mm"><b>Nature du document</b><br>Compte rendu transparent de la démarche suivie par le groupe G5 avec l'assistance de l'intelligence artificielle Claude (Anthropic). Il distingue le cadre imposé, les choix de l'assistant, les hypothèses et ce qui reste à vérifier.</div>
<div class="meta"><b>Groupe G5</b> · BENCHRIF Mohamed Youssef · ABERCHAN Youssef<br>Génie Financier 5GF · EMSI Tanger · Encadrante : Prof. Zenab Elmenzhi<br>Année universitaire 2026–2027 · Version du 19 novembre 2026</div></section>"""
    sommaire = f'<h1 style="margin-top:0">Sommaire</h1>{toc(nums)}<div class="callout" style="margin-top:7mm"><b>Comment lire ce rapport</b><br>Les sections 1 à 3 posent le cadre et la théorie ; les sections 4 et 5 décrivent la pratique ; les sections 6 à 8 donnent les preuves (chronologie, contrôles, anomalies) ; les sections 9 et 10 exposent les limites et les suites à donner ; les annexes A à C fournissent glossaire, références et structure du projet.</div>'
    if cover_only: return f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Couverture</title><style>{CSS}</style></head><body>{cover}</body></html>'
    return f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Rapport méthodologique PayMaroc G5</title><style>{CSS}</style></head><body>{cover}{sommaire}{content}</body></html>'

def render(htmlp, pdfp, hf=True):
    js = f"""const {{ chromium }} = require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{htmlp}');await p.waitForTimeout(300);
const hdr=`<div style="width:100%;font-family:Arial,sans-serif;font-size:7.5pt;color:#555;padding:0 17mm;display:flex;align-items:center;justify-content:space-between;border-bottom:.3mm solid #1F6B45;margin-top:0;padding-bottom:1.5mm"><span style="display:flex;align-items:center;gap:6px"><img src="data:image/png;base64,{logo_b64}" style="height:16px"/><b style="color:#1F6B45">PayMaroc</b></span><span>Rapport méthodologique : processus et démarches de travail</span></div>`;
const ftr=`<div style="width:100%;font-family:Arial,sans-serif;font-size:7.5pt;color:#555;padding:0 17mm;display:flex;justify-content:space-between"><span>Groupe G5 · 5GF · EMSI Tanger</span><span>Page <span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`;
await p.pdf({{path:'{pdfp}',format:'A4',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:{'true' if hf else 'false'},headerTemplate:hdr,footerTemplate:ftr}});await b.close()}})()"""
    open(f'{TMP}/r.js', 'w').write(js)
    subprocess.run(['node', f'{TMP}/r.js'], check=True, cwd=ROOT)

if __name__ == '__main__':
    import pypdf
    html1 = page_html({}); p1 = f'{TMP}/pass1.html'; open(p1, 'w', encoding='utf-8').write(html1); render(p1, f'{TMP}/pass1.pdf')
    r = pypdf.PdfReader(f'{TMP}/pass1.pdf'); norm = lambda t: re.sub(r'[^\w]|_', '', t)
    txt = [norm(p.extract_text()) for p in r.pages]
    start = next(i for i, t in enumerate(txt) if i > 0 and 'Sommaire' in t)      # page du sommaire
    nums = {}
    for sid, num, title, level in H1:
        key = norm(f'{num}{title}')
        for i in range(start + 1, len(txt)):
            if key in txt[i]: nums[sid] = i + 1; break
    html2 = page_html(nums); p2 = f'{TMP}/pass2.html'; open(p2, 'w', encoding='utf-8').write(html2); render(p2, f'{TMP}/body.pdf')
    pc = f'{TMP}/cover.html'; open(pc, 'w', encoding='utf-8').write(page_html({}, cover_only=True)); render(pc, f'{TMP}/cover.pdf', hf=False)
    body, cover = pypdf.PdfReader(f'{TMP}/body.pdf'), pypdf.PdfReader(f'{TMP}/cover.pdf')
    w = pypdf.PdfWriter(); w.add_page(cover.pages[0])
    for pg in body.pages[1:]: w.add_page(pg)
    w.add_metadata({'/Title': 'Rapport méthodologique : processus et démarches de travail (PayMaroc, G5)', '/Author': 'Groupe G5 (BENCHRIF Mohamed Youssef, ABERCHAN Youssef) avec assistance IA', '/Subject': 'Sujet 04 : maîtrise des risques d\'une fintech en phase de croissance'})
    w.write(OUT)
    n = len(pypdf.PdfReader(OUT).pages); missing = [t for s_, nn, t, l in H1 if s_ not in nums]
    print('OK', OUT, n, 'pages ; cover pages:', len(cover.pages), '; sections sans numéro :', missing or 'aucune')
