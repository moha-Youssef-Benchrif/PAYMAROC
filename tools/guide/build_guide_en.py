# Guide visuel du site, version anglaise (long 25 pp + court 8 pp).
# Usage : python3 build_guide_en.py [dossier_captures] [dossier_sortie]  — puis node pdf.js
import sys, os
S = (sys.argv[1] if len(sys.argv) > 1 else '/tmp/pdf_en/s').rstrip('/') + '/'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/tmp/pdf_en'
os.makedirs(OUT, exist_ok=True)

CSS = '''
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box}body{margin:0;font-family:Inter,"Helvetica Neue",Arial,sans-serif;color:#14231B;font-size:10.5pt;line-height:1.38}
section{width:297mm;height:210mm;page-break-after:always;position:relative;overflow:hidden}
.cover{background:#10221A;color:#E9F1EC;display:flex;align-items:center;padding:0 22mm;gap:16mm}
.cv-l{flex:1.2}.cv-r{flex:1}.cv-r img{width:100%;border-radius:10px;box-shadow:0 8px 30px #0006}
.eb{color:#E0A32E;letter-spacing:.14em;font-weight:600;font-size:10pt;margin:0 0 6mm}
h1{font-size:34pt;line-height:1.08;margin:0 0 6mm}.sub{font-size:14pt;color:#BFD3C8;margin:0 0 10mm}.meta{color:#9FB8AB;font-size:10.5pt;margin:0 0 6mm}.meta2{color:#9FB8AB;font-size:9pt}
.pg{background:#F4F7F3;padding:14mm 16mm 16mm}
header{display:flex;align-items:baseline;gap:6mm;border-bottom:2px solid #1F6B45;padding-bottom:3mm;margin-bottom:6mm;flex-wrap:wrap}
.k{font-size:9pt;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#1F6B45}
h2{font-size:19pt;margin:0;flex:1;line-height:1.15}.route{font-family:monospace;font-size:9pt;background:#E3EEE7;color:#1F6B45;padding:1mm 3mm;border-radius:6px}
.body{display:flex;gap:8mm;align-items:flex-start}.txt{width:80mm;flex:none}.vis{flex:1;min-width:0}
.blk{margin-bottom:4.5mm}h3{font-size:10pt;margin:0 0 1.5mm;color:#1F6B45;text-transform:uppercase;letter-spacing:.06em}
p{margin:0 0 2mm}ul{margin:0;padding-left:4.5mm}li{margin-bottom:1.5mm}
.fig{display:block;width:auto;max-width:100%;margin:0 auto 4mm;border:1px solid #C9D7CE;border-radius:8px;background:#fff}
.figbox{overflow:hidden;border:1px solid #C9D7CE;border-radius:8px;background:#fff;margin-bottom:3mm}
.cap{font-size:8.5pt;color:#475A50;margin:0}
.t{font-size:8.5pt;font-weight:600;padding:.4mm 2mm;border-radius:5px}.t-f{background:#D3EADB;color:#1F6B45}.t-i{background:#E3E8F6;color:#2B4A9E}.t-h{background:#F8E8C5;color:#7A4D05}
.pg::after{content:counter(p);position:absolute;right:16mm;bottom:7mm;font-size:9pt;color:#475A50}body{counter-reset:p}section{counter-increment:p}.end{background:#10221A;color:#E9F1EC;border-radius:12px;padding:16mm 12mm}.big{font-size:20pt;font-weight:700;margin-bottom:4mm}
'''
def cap(t): return f'<p class="cap">{t}</p>'
def lst(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def block(h, body): return f'<div class="blk"><h3>{h}</h3>{body}</div>'
def img(n, h=None, top=None):
    if top: return f'<div class="figbox" style="height:{top}mm"><img src="file://{S}{n}.png" style="width:100%"></div>'
    return f'<img class="fig" src="file://{S}{n}.png" style="max-height:{h or 110}mm">'

def cover(eb, title, sub):
    return f'''<section class="cover"><div class="cv-l"><p class="eb">{eb}</p><h1>{title}</h1><p class="sub">{sub}</p>
<p class="meta">Managing the risks of a fintech in its growth phase · Topic 04<br>Group G5 · BENCHRIF Mohamed Youssef, ABERCHAN Youssef<br>Financial Engineering 5GF · EMSI Tanger · Prof. Zenab Elmenzhi</p>
<p class="meta2">Fictional case. Screenshots come from the site itself; figures added to the case are hypotheses (H01 to H13).</p></div>
<div class="cv-r"><img src="file://{S}dash_1.png"></div></section>'''
def wrap(c, pages): return f'<!doctype html><html lang="en"><meta charset="utf-8"><style>{CSS}</style><body>{c}{"".join(pages)}</body></html>'

# ====================== LONG GUIDE ======================
L = []
def page(kicker, title, route, left, right):
    L.append(f'<section class="pg"><header><span class="k">{kicker}</span><h2>{title}</h2><span class="route">{route}</span></header><div class="body"><div class="txt">{left}</div><div class="vis">{right}</div></div></section>')

page('Overview', 'One site, one common thread, 17 pages', 'Sidebar + top banner',
 block('What the site is for', '<p>It gathers the whole PayMaroc analysis in one application: the risks, their owners, the internal-control diagnosis, the action plan and the defence preparation. Every page reads <b>the same data source</b>: changing a rating updates everything.</p>') +
 block('The common thread (top banner)', '<p><b>6</b> case clues → <b>11</b> risks → <b>5</b> COSO gaps → <b>7</b> recommendations → <b>7</b> monitoring indicators. Each number is clickable and leads to the matching page.</p>') +
 block('Three labels to know', '<p><span class="t t-f">Case fact</span> information from the brief · <span class="t t-i">Inference</span> deduced, probability rated cautiously · <span class="t t-h">Hypothesis</span> added by the group (H01 to H13), to be validated.</p>') +
 block('Four families of pages', lst(['<b>Steering</b>: dashboard', '<b>Analysis</b>: scoping, register, mapping, actors, governance, COSO, incidents, recommendations', '<b>Method</b>: transparency, training', '<b>Deliverables</b>: Excel, report, note, defence, grid, quality check'])),
 img('app_view', top=118) + cap('Sidebar (navigation), common-thread banner and home page. Screenshot of the site.'))

page('Steering', 'Dashboard: the answer on one page', '#/dash',
 block('What the page shows', '<p>The project question, four findings to remember, the ranking of actions by leverage and the <b>speed / risk / control trade-off</b> as a triangle.</p>') +
 block('How to read it', lst(['<b>Key takeaways</b>: 4 high risks out of 11; the action with the highest leverage is REC3; after the full plan, R01 remains high (15).', '<b>Where to act first</b>: bars = cumulated score points of the risks covered by each action (hypothesis H12).', '<b>Triangle</b>: point C (controlled growth) is the scenario closest to the recommended trade-off; the marker can be moved with the arrow keys.'])) +
 block('Remember', '<p>Leverage is a qualitative order of magnitude used to prioritise, not a financial gain.</p>'),
 img('dash_0', top=92) + img('dash_3', h=55))

page('Analysis', 'Scoping and hypotheses: what is given, what is added', '#/cadrage',
 block('What the page shows', '<p>PayMaroc’s profile, the team, the <b>rating scale</b>, the risk typology and the list of 13 fictional hypotheses (headcounts, volumes, deadlines).</p>') +
 block('How to read it', lst(['The table of the six clues links each clue of the case to the risks it justifies: no clue is left aside.', 'Scale: P from 1 to 5, G from 1 to 5, priority 1–5 low, 6–12 moderate, 15–25 high.', 'The green box reminds that P × G is a pedagogical ranking rule, not a statistical probability or an expected loss.'])) +
 block('Remember', '<p>The hypotheses are explicitly named: they are the first thing to validate with the professor.</p>'),
 img('cadrage_2', h=62) + img('cadrage_4', h=70))

page('Analysis', 'Risk register: eleven risks, one ranking', '#/registre',
 block('What the page shows', '<p>The full register: for each risk, the category (Operational, Financial, Compliance), P, G, the P × G score, the level, the <b>owner</b>, the COSO component affected and the associated recommendation.</p>') +
 block('How to read it', lst(['The filters at the top (category, level) isolate a subset.', 'Ranking follows the rule: score descending, then severity, then probability, then identifier.', 'The <b>cause → event → consequences</b> detail (financial, operational, reputational) is read from the mapping page.', 'Export to an Excel workbook or CSV.'])) +
 block('Remember', '<p>R01 (single provider) and R04 (critical incident handled as an ordinary one) lead with 20.</p>'),
 img('registre_0', top=150) + cap('Register extract (start of the table).'))

page('Analysis', 'P × G mapping: seeing where the risks concentrate', '#/carto',
 block('What the page shows', '<p>A 5 × 5 matrix where each risk is placed by its probability (columns) and its severity (rows).</p>') +
 block('How to read it', lst(['Colours: green low, orange moderate, red high. The number at the bottom right of a cell is its P × G score.', 'Clicking a risk shows cause, event and consequences.', 'The filters (All, Operational, Financial, Compliance) isolate a category.'])) +
 block('Caution', '<p>On the site, severity is in rows and probability in columns. The rating is qualitative and defensible, not measured.</p>'),
 img('carto_0', h=150))
page('Analysis', 'Rating simulator: testing other scores', '#/carto (continued)',
 block('What the section shows', '<p>One P slider and one G slider per risk, with the score recalculated on the right.</p>') +
 block('How to read it', lst(['Moving a slider recalculates the score, the level, the ranking and every page of the site.', 'The justification of each score stays visible and every change is flagged (log on the Transparency page).', '“Reset ratings” restores the group’s rating.'])) +
 block('Remember', '<p>Useful to defend a rating before the jury: what happens if P goes from 4 to 3?</p>'),
 img('carto_1', h=150))
page('Analysis', 'Actors and risks: who owns, who bears', '#/acteurs',
 block('What the page shows', '<p>Ten actors (six internal, four external) linked to the eleven risks. It answers: <b>who is responsible for what</b>?</p>') +
 block('How to read it', lst(['<b>Solid line</b>: the actor owns the risk. <b>Red dashed</b>: contributes to the cause. <b>Dotted</b>: bears the impact.', 'Clicking an actor or a risk isolates its links.'])) +
 block('Remember', '<p>Several serious risks have no clear owner: this is the finding that the target governance addresses.</p>'),
 img('acteurs_0', h=150))
page('Analysis', 'Actors × risks matrix: the same map as a table', '#/acteurs (continued)',
 block('What the section shows', '<p>For each actor and each risk, a code: <b>P</b> owner, <b>S</b> source (contributes to the cause), <b>I</b> impacted.</p>') +
 block('How to read it', lst(['Read a row: everything an actor does or bears (Management owns R01, R06, R10 and R11).', 'Read a column: who is involved in a given risk.', 'A risk with no “P” in its column has no designated owner.'])) +
 block('Remember', '<p>The matrix is used to spot responsibility gaps before building the RACI.</p>'),
 img('acteurs_1', h=150))
page('Analysis', 'Conflicting objectives: why the risks persist', '#/acteurs (continued)',
 block('What the section shows', '<p>Six conflicts between actors (K1 to K6), each linked to the risks it feeds. Example, <b>K1</b>: Product / Sales wants to go fast, Internal control has neither a mandate nor a place in the decision circuit.</p>') +
 block('How to read it', lst(['Each conflict names the two parties, describes the tension and shows the risks concerned (badges coloured by level).', 'The conflicts rely on the clues of the case, for example Support receiving every report without a classification mandate (K4).'])) +
 block('Remember', '<p>The risks come less from a lack of tools than from undefined responsibilities and trade-offs.</p>'),
 img('acteurs_5', h=150))
page('Analysis', 'Current governance: where the circuit breaks', '#/gouv (“Current” button)',
 block('What the page shows', '<p>A diagram of actors and flows, with a <b>Current / Target</b> button. The current view shows the problematic flows in red.</p>') +
 block('How to read it', lst(['Commercial pressure lands directly on Tech / IT, without validation (clue 6).', 'Incidents reach Support with no criticality criterion (clue 4).', 'Internal control has no place in decisions (clue 5); there is no arbitration body.'])),
 img('gouv_0', h=150))
page('Analysis', 'Target governance: three simple additions', '#/gouv (“Target” button)',
 block('What the view shows', '<p>The same diagram after reorganisation. The green frames are the added components.</p>') +
 block('How to read it', lst(['A monthly <b>Risk &amp; Incident Committee</b>: Management arbitrates growth and risk there.', 'A <b>go/no-go gate</b> before any release to production, with a risk opinion from Internal control.', 'A <b>single register</b> where Support reports and where C1 incidents are notified.', 'Principles: operations carry the risk, Internal control gives an independent opinion, Management arbitrates.'])),
 img('gouv_cible', h=150))
page('Analysis', 'RACI matrix: one final owner per decision', '#/gouv (continued)',
 block('What the section shows', '<p>Twelve activities (report, classify, escalate, approve a release, keep the register…) crossed with seven actors, and the <b>current finding</b> for each.</p>') +
 block('How to read it', lst(['<b>R</b> performs · <b>A</b> approves (only one per row) · <b>C</b> consulted · <b>I</b> informed.', 'The provider is only consulted or an executor, never a decision-maker.', 'The last column explains what is missing today, for example “no classification; Support forwards without a criterion”.', 'An automatic check verifies the single-“A”-per-row rule.'])) +
 block('Remember', '<p>The RACI turns the diagnosis into named responsibilities, the basis of recommendation REC5.</p>'),
 img('gouv_1', top=150) + cap('Target RACI matrix (top extract).'))
page('Analysis', 'COSO diagnosis: five components, five gaps', '#/coso',
 block('What the page shows', '<p>A maturity radar (current versus target) and one card per COSO 2013 component, with concrete observations tied to the case and the gap identified.</p>') +
 block('How to read it', lst(['Scale: 1 informal, 2 partial, 3 defined and applied, 4 managed.', 'Solid line: current maturity (2/4 for three components, 1/4 for <i>Information and communication</i> and <i>Monitoring activities</i>). Dashed: target 3/4.', 'Each card gives the <b>alert · information · follow-up angle</b>, the linked risks and the recommendation answering the gap.'])) +
 block('Caution', '<p>The scale and targets are a qualitative appraisal by the group (hypothesis H12), not a formal assessment.</p>'),
 img('coso_0', h=100) + img('coso_1', h=50))
page('Analysis', 'Incident framework: circuit and criticality grid', '#/incidents',
 block('What the page shows', '<p>The seven-step escalation circuit and the C1 to C4 criticality grid with deadlines, escalation and people informed.</p>') +
 block('How to read it', lst(['Steps: detect, report, classify, route and escalate, handle, close, review.', 'C1 Critical: response within 15 min, Management informed within 30 min, crisis cell. C4 Minor: 24 h, level-1 Support.', 'A C1 or C2 incident goes up to Management and Internal control.'])) +
 block('Caution', '<p>The deadlines (15 min, 1 h, 4 h, 24 h) are a hypothesis (H11) to be validated.</p>'),
 img('incidents_0', h=150))
page('Analysis', 'Classification simulator: applying the grid', '#/incidents (continued)',
 block('What the section shows', '<p>Four drop-down lists, one per dimension, and the result displayed below.</p>') +
 block('How to read it', lst(['The level retained is the <b>highest of the four dimensions</b>: a maximum, not a sum.', 'In the screenshot: complete payment outage + potentially unmet requirement + all customers affected = <b>C1 Critical</b>, response within 15 min, Management and Internal control informed.', 'A “Report an incident” form adds a case to the tracking table.'])) +
 block('Remember', '<p>A single serious criterion is enough to classify the incident high: this is what prevents a critical incident from being handled as an ordinary one (R04).</p>'),
 img('inc_sim_c1', h=150))
page('Analysis', 'Incident tracking table: the circuit in action', '#/incidents (continued)',
 block('What the section shows', '<p>Eight <b>example, fictional</b> incidents (hypothesis H13), each linked to a risk, an owner, a root cause and an action.</p>') +
 block('How to read it', lst(['Each row: date, source, department, criticality, register risk, status (editable), response time in minutes.', 'The root cause and corrective action show how an incident feeds the monthly review.', 'CSV and “Examples” buttons to export or reload the cases.'])) +
 block('Remember', '<p>The table illustrates how the single register works; these are not real PayMaroc data.</p>'),
 img('incidents_5', top=150) + cap('Extract of the tracking table (example incidents).'))
page('Analysis', 'Recommendations: an action-plan simulator', '#/recos',
 block('What the page shows', '<p>Seven recommendations chained <b>risk → COSO gap → action → owner → indicator</b>, and a simulator that shows the effect of a plan on the ratings.</p>') +
 block('How to read it', lst(['Tick the recommendations launched, or use “Wave 1”, “All”, “None”.', 'For each risk, the coloured bar moves from the current score towards the target, in proportion to the actions covering it.', 'Screenshot, full plan: 4 high risks → 1 and average score 12.8 → 7.1. R01 stays at 15.', '“Show this plan across the whole site” applies the “after” rating to the other pages.'])) +
 block('Caution', '<p>This is a qualitative illustration (hypothesis H12), not a forecast.</p>'),
 img('recos_0', h=150))
page('Analysis', 'Action cards, calendar and trade-off', '#/recos (continued)',
 block('What the section shows', '<p>One card per recommendation (REC1 to REC7), a calendar in three waves (0–30, 30–90, 90–180 days) and the comparison of three scenarios.</p>') +
 block('How to read it', lst(['The card gives the risk covered, the COSO gap, the action, the owner, the person who validates and the indicator with its target (for example 95% of incidents classified within 30 minutes).', 'The scenarios compare commercial speed, residual risk and robustness of controls, scored out of 5: <i>speed first</i>, <i>maximum caution</i> and <i>controlled growth</i> (recommended).'])) +
 block('Caution', '<p>The scores out of 5 are the group’s appraisals: they illustrate the trade-off, they measure nothing.</p>'),
 img('recos_2', h=48) + img('recos_1', h=50) + img('dash_3', h=48))
page('Method', 'Transparency: where each figure comes from', '#/transparence',
 block('What the page shows', '<p>An interactive diagram linking the <b>case clues</b>, the <b>risks</b> and the <b>recommendations</b>, the list of hypotheses, a change log and the raw data.</p>') +
 block('How to read it', lst(['Choosing a COSO gap at the top filters the diagram.', 'Clicking a clue, a risk or a recommendation shows the whole chain leading to it.', 'Transparency mode adds the fact / inference / hypothesis label everywhere on the site.'])) +
 block('Remember', '<p>Nothing is asserted without a source: each risk points to a clue of the case or is declared as an inference.</p>'),
 img('transparence_0', h=150))
page('Method', 'Training: revision cards and mock jury', '#/entrainement',
 block('What the page shows', '<p>73 revision cards by theme (rating, risks, recommendations, COSO, governance, method, jury) and an 8-minute mock jury of questions, with separate tracking for each member.</p>') +
 block('How to read it', lst(['Choose a member, then “Cards” or “Mock jury”.', 'Answer aloud, reveal the answer, then self-assess; the points to review are listed at the end.', 'Progress is saved separately for each member.'])) +
 block('Caution', '<p>Counters start at 0%: the tool does not grade the quality of answers, it helps to practise.</p>'),
 img('entrainement_full', h=60) + img('entr_jury', h=60))
page('Deliverables', 'Excel, report and note: the deliverables inside the site', '#/excel · #/rapport · #/note',
 block('What the pages show', lst(['<b>Excel workbook (L2)</b>: preview of the risk summary, of the formulas used and of the site / workbook comparison.', '<b>Report (L1)</b>: the content of the report, readable directly in the site.', '<b>Decision note (L4)</b>: weaknesses, evidence in the case, actions, owners and indicators.'])) +
 block('How to read it', lst(['The Excel page states, result by result, whether the workbook and the site give the same figure (number of risks, scores, levels).', 'Each deliverable is still produced from the same data file as the site.'])) +
 block('Remember', '<p>A single data file feeds the site and the documents: they cannot contradict each other.</p>'),
 img('excel_0', top=95) + img('excel_3', h=48))
page('Deliverables', 'Defence: outline, advice and jury questions', '#/soutenance',
 block('What the page shows', '<p>The 12-slide outline split between two voices (total 11.4 minutes), the defence advice and the likely jury questions with prepared answers.</p>') +
 block('How to read it', lst(['The table gives, for each slide, who speaks and for how long.', 'Core advice: come back to the thread <b>risk → COSO gap → action → indicator</b>, distinguish fact, inference and hypothesis, recall that P × G ranks without measuring, own the limits (R01 stays high).', 'The “Start the presentation” button opens the site’s slideshow mode.'])),
 img('soutenance_0', h=72) + img('soutenance_2', h=60))
page('Deliverables', 'Marking grid and quality check', '#/grille · #/qualite',
 block('What the pages show', '<p><b>Marking grid</b>: where the file answers each criterion of the brief (20 points) and what is still to be checked. <b>Quality check</b>: ten checks computed automatically on the data.</p>') +
 block('How to read it', lst(['A green tick = condition verified in the data (at least 8 risks, five COSO components, a single “A” per RACI row, each risk linked to a recommendation…).', 'The defence criteria remain “to work on”: the site cannot verify them.'])) +
 block('Caution', '<p>The grid checks presence, quantity and consistency; it grades neither the argumentation nor the oral, and does not predict the mark.</p>'),
 img('qualite_0', h=100) + img('grille_0', h=24))
page('To conclude', 'Reading the site with perspective', '',
 block('What the site does well', lst(['Links each figure to a source (clue, inference, hypothesis).', 'Makes the analysis manipulable: ratings, action plan, incident classification.', 'Keeps a single data source for the site, Excel, Word, PDF and PowerPoint.'])) +
 block('Its limits', lst(['Fictional case: no real PayMaroc data.', 'Thirteen hypotheses remain to be validated with the professor.', 'Subjective P × G rating; simulations are indicative, not forecasts.', 'The site does not replace written argumentation or the oral.'])) +
 block('Next step', '<p>Validate the hypotheses, check the vocabulary against the course material, then rehearse the defence with the mock jury.</p>'),
 '<div class="end"><p class="big">Question → risks → COSO → actions → follow-up</p><p>The common thread to keep in mind during the presentation.</p></div>')

long_cover = cover('VISUAL GUIDE TO THE INTERACTIVE SITE', 'Understanding the PayMaroc site, page by page',
                   'Each part of the site, what it shows, how to read it and what to remember.')
open(f'{OUT}/guide.html', 'w').write(wrap(long_cover, L)); print('long', len(L) + 1)

# ====================== SHORT GUIDE ======================
CSS += '''
.top{display:flex;gap:6mm;margin-bottom:5mm}.top .blk{flex:1;margin:0}
.duo{display:flex;gap:6mm;align-items:flex-start}.duo>div{flex:1;min-width:0}
.duo .figbox,.duo .fig{margin-bottom:2mm}
.small{font-size:9.5pt}
'''
P = []
def spage(kicker, title, route, top, figs):
    P.append(f'<section class="pg"><header><span class="k">{kicker}</span><h2>{title}</h2><span class="route">{route}</span></header><div class="top small">{top}</div><div class="duo">{figs}</div></section>')
def col(f, c): return f'<div>{f}{cap(c)}</div>'

spage('Overview', 'One site, one common thread, 17 pages', 'sidebar + banner',
 block('What the site is for', '<p>The whole PayMaroc analysis in one application: risks, owners, COSO, action plan, defence. Every page reads <b>the same data source</b>: changing a rating updates everything.</p>') +
 block('The common thread', '<p><b>6</b> clues → <b>11</b> risks → <b>5</b> COSO gaps → <b>7</b> recommendations → <b>7</b> indicators. Every number is clickable.</p>') +
 block('Labels', '<p><span class="t t-f">Case fact</span> <span class="t t-i">Inference</span> <span class="t t-h">Hypothesis</span> (H01 to H13, to be validated)</p>'),
 col(img('app_view', top=112), 'Navigation, common-thread banner and dashboard.'))
spage('Risks', 'Register and mapping: eleven risks, one ranking', '#/registre · #/carto',
 block('Register', lst(['Category, P, G, P × G score, level, owner, COSO component, recommendation.', 'Filters by category and level; export to Excel or CSV.'])) +
 block('Mapping', lst(['Severity in rows, probability in columns; green low, orange moderate, red high.', 'Clicking a risk shows cause → event → consequences; the simulator recalculates the whole site.'])) +
 block('Remember', '<p>4 high risks out of 11; R01 and R04 lead (20). P × G ranks, it does not measure.</p>'),
 col(img('registre_0', top=118), 'Register (extract)') + col(img('carto_0', top=118), 'P × G matrix'))
spage('Responsibilities', 'Actors, governance and RACI: who decides what', '#/acteurs · #/gouv',
 block('Actors and conflicts', lst(['Ten actors linked to the risks: solid line = owner, dashed = contributes to the cause, dotted = bears the impact.', 'Six conflicting objectives (K1 to K6) explain why the risks persist.'])) +
 block('Target governance', lst(['Monthly Risk &amp; Incident Committee, go/no-go gate, single register.', 'RACI: twelve activities, a single “A” per row.'])) +
 block('Remember', '<p>The risks come mostly from undefined responsibilities and trade-offs.</p>'),
 col(img('acteurs_0', top=108), 'Actor–risk map') + col(img('gouv_cible', top=108), 'Target governance (“Target” button)'))
spage('Internal control', 'COSO and incidents: diagnosis and alert circuit', '#/coso · #/incidents',
 block('COSO', lst(['Maturity radar: 2/4 for three components, 1/4 for Information and communication and Monitoring activities; target 3/4 (hypothesis H12).', 'One card per component: observations, gap, linked risks.'])) +
 block('Incidents', lst(['7-step circuit, C1 to C4 grid (deadlines are hypothesis H11).', 'Criticality is the maximum of the four dimensions; the screenshot example gives C1, response within 15 min.'])) +
 block('Remember', '<p>A single serious criterion is enough to classify high: a critical incident is no longer handled as an ordinary one.</p>'),
 col(img('coso_0', h=116), 'Maturity by component') + col(img('inc_sim_c1', h=116), 'Classification simulator'))
spage('Action', 'Recommendations: the simulated action plan', '#/recos',
 block('What the page shows', '<p>Seven recommendations chained risk → COSO gap → action → owner → indicator, in three waves (0–30, 30–90, 90–180 days).</p>') +
 block('Simulator', lst(['Tick the recommendations; each risk moves from its current score towards its target.', 'Full plan: 4 → 1 high risk, average score 12.8 → 7.1; R01 stays at 15.'])) +
 block('Caution', '<p>Qualitative illustration (hypothesis H12), not a forecast.</p>'),
 col(img('recos_0', top=125), 'Action-plan simulator, full plan activated'))
spage('Method and deliverables', 'Transparency, training, defence', '#/transparence · #/entrainement · #/soutenance',
 block('Transparency', '<p>Links clues, risks and recommendations; transparency mode labels fact, inference or hypothesis.</p>') +
 block('Training', '<p>73 revision cards and a mock jury, with separate tracking for each member.</p>') +
 block('Defence', '<p>12-slide outline with two voices (11.4 min), defence advice and likely jury questions.</p>'),
 col(img('transparence_0', top=105), 'Traceability clue → risk → recommendation') + col(img('soutenance_0', top=105), 'Presentation outline (extract)'))
spage('To conclude', 'Quality check and limits', '#/qualite · #/grille',
 block('Quality check', '<p>Ten checks computed on the data: at least 8 risks, five COSO components, a single “A” per RACI row, each risk linked to a recommendation.</p>') +
 block('Limits', lst(['Fictional case; 13 hypotheses to validate with the professor.', 'Subjective rating; indicative simulations.', 'The grid grades neither argumentation nor the oral.'])) +
 block('Next step', '<p>Validate the hypotheses, check the vocabulary against the course, rehearse the defence.</p>'),
 col(img('qualite_0', top=105), 'Automatic quality check'))
short_cover = cover('VISUAL GUIDE · SHORT VERSION', 'Understanding the PayMaroc site, page by page'.replace('Understanding the PayMaroc site, page by page', 'The PayMaroc site in 8 pages'),
                    'The essentials of each part of the site: what it shows and how to read it.')
open(f'{OUT}/short.html', 'w').write(wrap(short_cover, P)); print('short', len(P) + 1)
