/* Vues du site */
const V = {};
const hd = (t, sub, extra = '') => `<div class="top"><div><h1>${t}</h1><p class="sub">${sub}</p></div><div class="tools">${extra}</div></div>`;
const kpi = (v, l, n, col, viz) => `<div class="card kpi"><div class="kpi-t"><div class="v" ${col ? `style="color:var(--${col})"` : ''}>${v}</div><div class="l">${l}</div>${n ? `<div class="n">${n}</div>` : ''}</div>${viz ? `<div class="kpi-viz">${viz}</div>` : ''}</div>`;
const incState = () => { try { const s = JSON.parse(localStorage.getItem('pm_inc') || 'null'); if (s) return s; } catch (e) { } return JSON.parse(JSON.stringify(D.incidents)); };
const incSave = l => { try { localStorage.setItem('pm_inc', JSON.stringify(l)); } catch (e) { } };
let INC = incState();
const critZ = c => ({ C1: 'hi', C2: 'hi', C3: 'mid', C4: 'lo' }[c]);

V.dash = () => {
  const rk = ranked().filter(r => !S.cat || r.cat === S.cat), cnt = z => rk.filter(r => zone(sc(r).s) === z).length;
  const avg = (rk.reduce((a, r) => a + sc(r).s, 0) / rk.length).toFixed(1);
  const open = INC.filter(i => i.statut !== "Closed").length, c12 = INC.filter(i => i.statut !== "Closed" && ['C1', 'C2'].includes(i.crit)).length;
  const mat = (D.coso.reduce((a, c) => a + c.mat, 0) / 5).toFixed(1);
  return hd("Dashboard", `PayMaroc — ${D.meta.problematique}`, `<a class="btn" href="../downloads/Guide_Visual_Site_PayMaroc_G5_EN.pdf" download>⬇ Visual guide (PDF, 25 pp.)</a><a class="btn" href="../downloads/Guide_Visual_Site_PayMaroc_G5_Short_EN.pdf" download>⬇ Short guide (PDF, 8 pp.)</a>`) + `
  ${heroBlock()}
  <div class="note" style="margin-bottom:14px"><b>Reading:</b> ${S.mode === 'now' ? "current rating" : "target rating after actions (hypothesis)"} · ${D.meta.regleCotation}</div>
  <div class="grid g4" style="margin-bottom:14px">
    ${kpi(rk.length, S.cat ? "risks " + D.cats[S.cat].toLowerCase() + 's' : "risks in the register", "3 categories · " + D.risks.filter(r => r.basis === "Case fact").length + " case facts, " + D.risks.filter(r => r.basis !== "Case fact").length + " inferences", '', ringZones(rk))}
    ${kpi(cnt('hi'), "high risks (15–25)", cnt('mid') + " moderate · " + cnt('lo') + " low", 'hi', ringPct(cnt('hi') / Math.max(rk.length, 1), 'hi'))}
    ${kpi(avg, "average P × G score", "a reading aid, not an expected loss", '', ringPct(+avg / 25, zone(+avg)))}
    ${kpi(mat + ' / 4', "average COSO maturity", "target " + (D.coso.reduce((a, c) => a + c.cible, 0) / 5).toFixed(1) + " (hypothesis)", 'mid', ringPct(+mat / 4, 'mid', D.coso.reduce((a, c) => a + c.cible, 0) / 5 / 4))}
  </div>
  <div class="grid g21" style="margin-bottom:14px">
    <div class="card"><div class="row" style="margin-bottom:8px"><h3 style="margin:0">Qualitative P × G map</h3><span class="sp"></span><div class="seg" role="group" aria-label="Filter by category"><button data-cat="" aria-pressed="${!S.cat}">All</button>${Object.keys(D.cats).map(k => `<button data-cat="${k}" aria-pressed="${S.cat === k}">${D.cats[k]}</button>`).join('')}</div></div>${heatmap(r => !S.cat || r.cat === S.cat)}<p class="small muted" style="margin:8px 0 0">Click a risk to show cause → event → consequences. Cells also show the score and level (colour + label).</p></div>
    <div class="card"><h3>Risk ranking</h3>${bars(rk)}<p class="small muted" style="margin:8px 0 0">${D.meta.departage}</p></div>
  </div>
  <div class="grid g3" style="margin-bottom:14px">
    <div class="card"><h3>Typology</h3>${donut()}<p class="small muted" style="margin:8px 0 0">Operational · Financial · Compliance, depending on the nature of the main impact.</p></div>
    <div class="card"><h3>COSO maturity</h3>${radar(280)}</div>
    <div class="card"><h3>Incidents (fictional examples)</h3><div class="grid g2" style="margin-bottom:8px">${kpi(open, "open", '', '')}${kpi(c12, "open C1/C2", '', c12 ? 'hi' : 'lo')}</div><p class="small">Full tracking, classification and reporting in the tab <a href="#/incidents">Incidents</a>.</p><p class="small">${hyp('H13')}</p></div>
  </div>
  <div class="card" style="margin-bottom:14px"><h3>The four priorities and their decision chain</h3>
  ${topN(4).map(r => { const rc = recosOf(r.id).sort((a, b) => a.prio - b.prio)[0]; return `<div style="margin:12px 0"><div class="row" style="margin-bottom:6px">${chip(r)} <b>${esc(r.titre)}</b> ${tagZ(sc(r).s)} <span class="muted small">P${sc(r).p} × G${sc(r).g} = ${sc(r).s}</span></div>${chainFor(rc, r.id)}</div>`; }).join('')}
  </div>
  <div class="card"><h3>Trade-off between commercial speed / acceptable risk / strength of controls</h3>${scenarioChart()}</div>`;
};
function scenarioChart(note = true) {
  const dims = [['rap', "Commercial speed", 'var(--accent)'], ["risk", "Residual risk", 'var(--hi)'], ['ctrl', "Strength of controls", 'var(--brand)']];
  return `<div class="grid g3">${D.scenarios.map(s => `<div class="card ${s.id === 'C' ? '' : ''}" style="${s.id === 'C' ? 'border:2px solid var(--brand)' : ''}"><h4>${s.id === 'C' ? '★ ' : ''}${esc(s.nom)}</h4>${dims.map(([k, l, c]) => `<div style="margin:6px 0"><div class="row small"><span>${l}</span><span class="sp"></span><b>${s[k]}/5</b></div><div style="height:9px;background:var(--surface2);border-radius:5px"><div style="height:100%;width:${s[k] * 20}%;background:${c};border-radius:5px"></div></div></div>`).join('')}<p class="small muted" style="margin:8px 0 0">${esc(s.txt)}</p></div>`).join('')}</div>${note ? `<p class="small muted" style="margin:8px 0 0">Qualitative scores out of 5 assigned by the group ${hyp('H12')} — they illustrate the trade-off, they measure nothing.</p>` : ''}`;
}

V.cadrage = () => hd("Scenario framing", "Case facts, hypotheses, methodological scope") + `
<div class="grid g2" style="margin-bottom:14px">
 <div class="card"><h3>PayMaroc (fictional case)</h3><p>Payment fintech offering a fast-growing e-wallet. It records more cancelled transactions and occasional application outages, and depends on a technology provider; incidents are not documented under a common procedure.</p>
 <div class="note"><b>Research question:</b> ${D.meta.problematique}</div></div>
 <div class="card"><h3>Team</h3><p><b>Group ${D.meta.groupe}</b> · ${D.meta.sujet} · ${D.meta.filiere}<br>${D.meta.membres.join(' · ')}<br>${D.meta.ecole} · ${D.meta.professeur} · ${D.meta.annee}</p>
 <div class="note warn"><b>Out of scope:</b> ${D.meta.horsPerimetre}</div></div>
</div>
<div class="card" style="margin-bottom:14px"><h3>The six starting clues — all used</h3><div class="tw"><table><thead><tr><th>#</th><th>Case clue</th><th>Linked risks</th></tr></thead><tbody>${D.indices.map(i => `<tr><td><b>${i.id}</b></td><td>${esc(i.txt)}</td><td>${D.risks.filter(r => r.indices.includes(i.id)).map(chip).join(' ')}</td></tr>`).join('')}</tbody></table></div></div>
<div class="grid g2" style="margin-bottom:14px">
 <div class="card"><h3>Qualitative scale</h3><p><b>P</b>: 1 very unlikely → 5 very likely, justified by a case clue.<br><b>G</b>: 1 limited impact → 5 very high impact (financial, operational, reputational).<br><b>Indicative priority</b>: ${D.meta.bareme}.</p><div class="note">${D.meta.regleCotation}</div>
 <p class="small" style="margin-top:8px"><span class="tag fact">Case fact</span> the rating relies on a clue provided in the case. <span class="tag infer">Inference</span> no direct clue: risk deduced from gaps, probability rated cautiously.</p></div>
 <div class="card"><h3>Typology used</h3><p><b>Operational</b>: failure of processes, systems, people or technology third parties (R01, R02, R04, R05, R06, R07).<br><b>Financial</b>: losses or strain on funds, outside quantitative models (R03, R08, R11).<br><b>Compliance</b>: meeting the requirements that apply to payment activity (R09, R10).</p><p class="small muted">A risk is classified by the nature of its main impact; many have cross effects.</p></div>
</div>
<div class="card"><h3>List of fictional hypotheses</h3><p class="small muted">Any additional information (volumes, deadlines, headcount, SLAs) is declared here. Hypotheses are cited by number in the register and the report.</p><div class="tw"><table><thead><tr><th>N°</th><th>Hypothesis</th></tr></thead><tbody>${D.hypotheses.map(h => `<tr><td>${hyp(h.id)}</td><td>${esc(h.txt)}</td></tr>`).join('')}</tbody></table></div></div>`;

V.registre = () => {
  const rows = ranked().filter(r => (!V._cat || r.cat === V._cat) && (!V._z || zone(sc(r).s) === V._z));
  const f = (k, v, l) => `<button class="btn" data-f="${k}:${v}" aria-pressed="${(k === 'cat' ? V._cat : V._z) === v}">${l}</button>`;
  return hd("Risk register", `${D.risks.length} risks · cause → event → consequences · justified rating · associated control`, `<a class="btn pri" href="../downloads/Livrable2_Risk_Register_PayMaroc_G5_EN.xlsx" download>⬇ Excel workbook</a><button class="btn" id="csv-reg">⬇ CSV</button>`) + `
  <div class="row" style="margin-bottom:10px"><b class="small">Category</b>${f('cat', '', "All")}${Object.keys(D.cats).map(k => f('cat', k, D.cats[k])).join('')}<span class="sp"></span><b class="small">Level</b>${f('z', '', "All")}${['hi', 'mid', 'lo'].map(z => f('z', z, ZL[z])).join('')}</div>
  <div class="tw"><table><thead><tr><th>Rank</th><th>ID</th><th>Risk</th><th>Category</th><th>P</th><th>G</th><th>P×G</th><th>Level</th><th>Owner</th><th>COSO</th><th>Rec.</th>${S.tr ? '<th>Sources</th>' : ''}</tr></thead><tbody>
  ${rows.map(r => { const c = sc(r); return `<tr style="cursor:pointer" data-risk="${r.id}"><td><b>${rankOf(r.id)}</b></td><td>${chip(r)}</td><td><b>${esc(r.titre)}</b><div class="small muted">${esc(r.evenement)}</div></td><td>${D.cats[r.cat]}</td><td>${c.p}</td><td>${c.g}</td><td class="score" style="color:var(--${zone(c.s)})">${c.s}</td><td>${tagZ(c.s)}</td><td>${esc(A(r.owner).nom)}</td><td class="small">${CK[r.coso]}</td><td>${recosOf(r.id).map(x => x.id).join(', ')}</td>${S.tr ? `<td class="small">${basisTag(r)}<br>Clues ${r.indices.join(', ')}${hrefs(r).length ? '<br>' + hrefs(r).map(h => hyp(h)).join(' ') : ''}</td>` : ''}</tr>`; }).join('')}</tbody></table></div>
  <p class="small muted" style="margin-top:8px">Click a row: cause, event, consequences, justification of ratings, control measure. ${D.meta.regleCotation}</p>`;
};

V.carto = () => hd("P × G map", "Reasoned ranking of risks — changing a rating updates the whole site", `<button class="btn" id="reset-ov">↺ Reset ratings</button>`) + `
<div class="grid g21" style="margin-bottom:14px"><div class="card"><h3>Rating matrix ${S.mode === 'target' ? "(target)" : "(current)"}</h3><div id="hm-wrap">${heatmap()}</div></div><div class="card"><h3>The three zones</h3>
<p><span class="tag z-hi">▲ High</span> 15–25: immediate action, followed by Management.</p><p><span class="tag z-mid">◆ Moderate</span> 6–12: action plan and follow-up by the risk owner.</p><p><span class="tag z-lo">● Low</span> 1–5: periodic monitoring.</p><div class="note">${D.meta.regleCotation}</div>
<h3 style="margin-top:14px">Reading the priorities</h3><p class="small" id="top4">${topN(4).map(r => `${chip(r)} ${esc(r.titre)} (${sc(r).s})`).join('<br>')}</p></div></div>
<div class="card"><h3>Rating simulator</h3>${S.mode === 'target' ? "<p class=\"note warn\">Switch to “Current rating” (top) to edit P and G.</p>" : "<p class=\"small muted\">Adjust P and G (1–5) to test a different assessment. The justification of each rating remains visible; any change is flagged.</p>"}
${ranked().map(r => { const c = sc(r); return `<div class="slrow"><span>${chip(r)}</span><span class="small"><b>${esc(r.titre)}</b></span><label class="f sl2">P = ${c.p}<input type="range" min="1" max="5" value="${c.p}" data-sl="${r.id}:p" ${S.mode === 'target' ? 'disabled' : ''}></label><label class="f sl2">G = ${c.g}<input type="range" min="1" max="5" value="${c.g}" data-sl="${r.id}:g" ${S.mode === 'target' ? 'disabled' : ''}></label><span class="score" style="color:var(--${zone(c.s)})">${c.s}</span></div>`; }).join('')}</div>`;

V.acteurs = () => hd("Stakeholders and actor–risk map", "Who owns, who contributes, who bears the impact — and where objectives diverge") + `
<div class="card" style="margin-bottom:14px"><h3>Actor–risk map</h3>${actorMap(V._hl)}</div>
<div class="card" style="margin-bottom:14px"><h3>Actors × risks matrix</h3><div class="tw"><table><thead><tr><th>Actor</th>${ranked().map(r => `<th>${r.id}</th>`).join('')}</tr></thead><tbody>${D.actors.map(a => `<tr><td><b>${esc(a.nom)}</b></td>${ranked().map(r => { const v = r.owner === a.id ? 'P' : r.sources.includes(a.id) ? 'S' : r.impacted.includes(a.id) ? 'I' : ''; return `<td style="text-align:center">${v ? `<span class="rc ${v === 'P' ? 'rc-A' : v === 'S' ? 'z-hi' : 'rc-C'}">${v}</span>` : ''}</td>`; }).join('')}</tr>`).join('')}</tbody></table></div><p class="small muted" style="margin-top:6px">P pilot (owner) · S source (contributes to the cause) · I impacted.</p></div>
<div class="card" style="margin-bottom:14px"><h3>Internal and external stakeholders</h3><div class="tw"><table><thead><tr><th>Stakeholder</th><th>Type</th><th>Role</th><th>Objective</th><th>Power</th><th>Interest</th></tr></thead><tbody>${D.actors.map(a => `<tr><td><b>${esc(a.nom)}</b></td><td>${a.type === 'int' ? "Internal" : "External"}</td><td>${esc(a.role)}</td><td>${esc(a.objectif)}</td><td>${a.pouvoir}</td><td>${a.interet}</td></tr>`).join('')}</tbody></table></div><p class="small muted" style="margin-top:6px">Power and interest: qualitative assessment by the group ${hyp('H12')}.</p></div>
<div class="card"><h3>Conflicting objectives</h3>${D.conflits.map(k => `<div class="row" style="padding:8px 0;border-bottom:1px solid var(--line);align-items:flex-start"><b>${k.id}</b><div style="flex:1 1 300px"><b>${k.entre.map(x => esc(A(x).nom)).join(' ↔ ')}</b><br>${esc(k.txt)}</div><div>${k.risques.map(x => chip(R(x))).join(' ')}</div></div>`).join('')}</div>`;

V.gouv = () => hd("Governance and responsibilities", "Current / target schemas and RACI matrix") + `
<div class="card" style="margin-bottom:14px"><div class="row" style="margin-bottom:10px"><h3 style="margin:0">Governance schema</h3><span class="sp"></span><div class="seg" role="group"><button data-gv="now" aria-pressed="${V._gv !== 'target'}">Current</button><button data-gv="target" aria-pressed="${V._gv === 'target'}">Target</button></div></div>${govSvg(V._gv === 'target' ? 'target' : 'now')}
<div class="legend">${V._gv === 'target' ? "<span><i style=\"border-color:var(--brand)\"></i>Organised decision / alert flow</span><span class=\"muted\">Green boxes: added components (committee, gate, register).</span>" : "<span><i style=\"border-color:var(--hi)\"></i>Problematic flow</span><span class=\"muted\">Internal control isolated from the decision circuit; support without a mandate to classify; no arbitration body.</span>"}</div>
${V._gv === 'target' ? `<p class="small" style="margin-top:8px"><b>Principles:</b> the operational side owns the risk; Internal control gives an independent opinion and follows up; Management arbitrates the trade-off in the monthly committee; the provider is managed by contract (SLA) rather than endured.</p>` : `<p class="small" style="margin-top:8px"><b>Finding:</b> commercial pressure goes straight to Tech (clue 6) without validation, incidents reach Support with no criteria (clue 4), and Internal control has no place in decisions (clue 5).</p>`}</div>
<div class="card"><div class="row" style="margin-bottom:10px"><h3 style="margin:0">Target RACI matrix</h3><span class="sp"></span><button class="btn" id="csv-raci">⬇ CSV</button></div>${raciTable(true)}<p class="small" style="margin-top:6px" id="raci-check"></p></div>`;

V.coso = () => hd("COSO 2013 diagnosis", "Five components read through the lens of alerting, information and follow-up") + `
<div class="grid g21" style="margin-bottom:14px"><div class="card"><h3>Maturity by component</h3>${radar(320)}<p class="small muted">Scale and targets: qualitative assessment by the group ${hyp('H12')}.</p></div>
<div class="card"><h3>Summary</h3><div class="tw"><table><thead><tr><th>Component</th><th>Current</th><th>Target</th></tr></thead><tbody>${D.coso.map(c => `<tr><td>${CK[c.k]}</td><td><b>${c.mat}/4</b></td><td>${c.cible}/4</td></tr>`).join('')}</tbody></table></div><div class="note" style="margin-top:10px">The two weakest components — <b>Information and communication</b> and <b>Monitoring</b> — are the ones through which an alert should flow and be followed up.</div></div></div>
${D.coso.map((c, i) => `<div class="card" style="margin-bottom:12px"><div class="row"><h3 style="margin:0">${i + 1}. ${CK[c.k]}</h3><span class="tag ${c.mat <= 1 ? 'z-hi' : 'z-mid'}">Maturity ${c.mat}/4</span><span class="muted small">${c.principes}</span></div><p class="muted" style="margin:6px 0"><i>${c.q}</i></p>
<div class="grid g2"><div><div class="sec" style="margin-top:4px">Concrete observations</div><ul>${c.obs.map(o => `<li>${esc(o)}</li>`).join('')}</ul><div class="note warn"><b>Gap:</b> ${esc(c.lacune)}</div></div>
<div><div class="sec" style="margin-top:4px">Alert · information · follow-up angle</div><p class="small"><b>Alert:</b> ${esc(c.alerte)}<br><b>Information:</b> ${esc(c.info)}<br><b>Follow-up:</b> ${esc(c.suivi)}</p><p class="small"><b>Linked risks:</b> ${D.risks.filter(r => r.coso === c.k).map(chip).join(' ')}<br><b>Recommendations:</b> ${D.recos.filter(x => x.coso === c.k).map(x => `<a href="#/recos">${x.id}</a>`).join(', ')}</p></div></div></div>`).join('')}`;

V.incidents = () => {
  const l = INC; const w = l.filter(i => i.pec > 0); const avg = w.length ? Math.round(w.reduce((a, i) => a + i.pec, 0) / w.length) : 0;
  const lv = D.grille.niveaux;
  const opts = (arr, sel) => arr.map(x => `<option ${x === sel ? 'selected' : ''}>${x}</option>`).join('');
  return hd("Incident framework", "Reporting, classification, escalation and follow-up circuit") + `
<div class="card" style="margin-bottom:14px"><h3>Alert escalation circuit</h3><div class="steps">${D.grille.etapes.map(e => `<div class="s"><i>${e.n}</i> <b>${e.t}</b>${esc(e.d)}</div>`).join('')}</div>
<div class="tw" style="margin-top:12px"><table><thead><tr><th>Level</th><th>Target time ${hyp('H11')}</th><th>Escalation</th><th>Informed</th></tr></thead><tbody>${lv.map(n => `<tr><td><span class="tag z-${critZ(n.c)}">${n.c} ${n.nom}</span></td><td>${n.delai}</td><td>${n.escalade}</td><td>${n.qui.map(x => esc(A(x).nom)).join(', ')}</td></tr>`).join('')}</tbody></table></div></div>
<div class="grid g2" style="margin-bottom:14px"><div class="card"><h3>Classification simulator</h3><p class="small muted">Rule: criticality is the highest level among the four dimensions (maximum, not sum).</p>
${D.grille.dims.map(d => `<label class="f" style="margin-bottom:8px">${d.nom}<select data-dim="${d.k}">${d.niv.map((n, i) => `<option value="${i}">${i} — ${n}</option>`).join('')}</select></label>`).join('')}
<div class="res" id="sim-res"></div></div>
<div class="card"><h3>Report an incident</h3><div class="grid g2"><label class="f" style="grid-column:1/-1">Description<input type="text" id="n-desc" placeholder="What happened?"></label>
<label class="f">Source<select id="n-src">${opts(["Customer", "Monitoring", "Tech team", 'Support', "Provider", "Internal control"])}</select></label>
<label class="f">Service<input type="text" id="n-svc" placeholder="e.g. Transfers"></label>
<label class="f">Related risk<select id="n-risk">${D.risks.map(r => `<option value="${r.id}">${r.id} — ${esc(r.titre.slice(0, 38))}</option>`).join('')}</select></label>
<label class="f">Owner<select id="n-resp">${D.actors.filter(a => a.type === 'int').map(a => `<option value="${a.id}">${a.nom}</option>`).join('')}</select></label>
<div style="grid-column:1/-1" class="small">Criticality suggested by the simulator: <b id="n-crit">C4</b></div></div><button class="btn pri" id="n-add" style="margin-top:10px">Add to the tracking table</button><p class="small muted">Saved locally in your browser.</p></div></div>
<div class="grid g4" style="margin-bottom:12px">${kpi(l.length, "incidents tracked", '')}${kpi(l.filter(i => i.statut !== "Closed").length, "open", '')}${kpi(l.filter(i => i.statut !== "Closed" && ['C1', 'C2'].includes(i.crit)).length, "open C1/C2", '', 'hi')}${kpi(avg + ' min', "average response time", "incidents handled")}</div>
<div class="card"><div class="row" style="margin-bottom:8px"><h3 style="margin:0">Incident tracking table</h3>${hyp('H13')}<span class="sp"></span><button class="btn" id="csv-inc">⬇ CSV</button><button class="btn" id="inc-reset">↺ Examples</button></div>
<div class="tw"><table><thead><tr><th>ID</th><th>Date</th><th>Source</th><th>Description</th><th>Service</th><th>Crit.</th><th>Risk</th><th>Owner</th><th>Status</th><th>Resp. (min)</th><th>Root cause</th><th>Action</th><th>Due date</th></tr></thead><tbody>
${l.map((i, k) => `<tr><td><b>${i.id}</b></td><td class="small">${i.date}</td><td>${i.source}</td><td>${esc(i.desc)}</td><td>${esc(i.service)}</td><td><span class="tag z-${critZ(i.crit)}">${i.crit}</span></td><td>${chip(R(i.risque))}</td><td>${esc(A(i.resp).nom)}</td><td><select data-st="${k}">${opts(["Open", "In progress", "Escalated", "Closed"], i.statut)}</select></td><td>${i.pec}</td><td class="small">${esc(i.cause)}</td><td class="small">${esc(i.action)}</td><td class="small">${i.ech}</td></tr>`).join('')}</tbody></table></div></div>`;
};

V.recos = () => hd("Prioritised recommendations", "Risk → COSO gap → action → owner → KPI", `<button class="btn" id="csv-rec">⬇ CSV</button>`) + planCard() + `
<div class="card" style="margin-bottom:14px"><h3>Implementation schedule ${hyp('H11')}</h3><div class="grid g3">${["Wave 1 (0–30 days)", "Wave 2 (30–90 days)", "Wave 3 (90–180 days)"].map(v => `<div style="border-top:3px solid var(--brand);padding-top:6px"><b>${v}</b>${D.recos.filter(r => r.vague === v).sort((a, b) => a.prio - b.prio).map(r => `<div class="small" style="margin:4px 0"><b>${r.id}</b> (priority ${r.prio}) ${esc(r.titre)}</div>`).join('')}</div>`).join('')}</div></div>
${[...D.recos].sort((a, b) => a.prio - b.prio).map(rc => `<div class="card" style="margin-bottom:12px"><div class="row"><span class="tag z-${rc.prio <= 3 ? 'hi' : 'mid'}">Priority ${rc.prio}</span><h3 style="margin:0">${rc.id} — ${esc(rc.titre)}</h3></div>${chainFor(rc)}
<div class="grid g3" style="margin-top:10px"><div class="small"><b>Detailed action</b><br>${esc(rc.action)}</div><div class="small"><b>Expected benefit</b><br>${esc(rc.benefice)}</div><div class="small"><b>Feasibility</b>: ${esc(rc.faisabilite)}<br><b>Limits</b>: ${esc(rc.limites)}</div></div>
<p class="small muted" style="margin:8px 0 0">Intended effect on the rating ${hyp('H12')}: ${rc.risques.map(id => { const r = R(id), b = base(r), t = r.target; return `${id} ${b.s} → ${t.p * t.g}`; }).join(' · ')}</p></div>`).join('')}
<div class="card" style="margin-bottom:14px"><h3>Speed / risk / control trade-off</h3>${scenarioChart()}
<div class="grid g2" style="margin-top:12px"><div><h4>Proposed qualitative risk appetite</h4><div class="tw"><table><thead><tr><th>Domain</th><th>Appetite</th><th>Rule</th></tr></thead><tbody>${D.appetence.map(a => `<tr><td>${a.domaine}</td><td><b>${a.niveau}</b></td><td class="small">${a.regle}</td></tr>`).join('')}</tbody></table></div></div>
<div><h4>Two-lane release gate</h4><div class="tw"><table><thead><tr><th>Lane</th><th>When</th><th>Control</th></tr></thead><tbody><tr><td><b>Fast</b></td><td>Minor change, outside the payment flow</td><td>Checklist, rollback planned, Tech validation</td></tr><tr><td><b>Standard</b></td><td>Any change touching payment, funds or compliance</td><td>Risk/compliance opinion (Internal control), Management arbitration in case of disagreement</td></tr></tbody></table></div></div></div></div>`;

V.soutenance = () => hd("Defence", "12 minutes by two speakers + 8 minutes of questions", `<button class="btn pri" id="open-deck">▶ Start the presentation (12 slides)</button><a class="btn" href="../downloads/Livrable5_Presentation_PayMaroc_G5_EN.pptx" download>⬇ PowerPoint (.pptx)</a><a class="btn" href="../downloads/Slideshow_PayMaroc_G5_EN.pptx" download>⬇ Slideshow (8 slides)</a><a class="btn" href="../downloads/Slideshow_PayMaroc_G5_Short_EN.pptx" download>⬇ Short slideshow (5 slides)</a>`) + `
<div class="grid g2" style="margin-bottom:14px"><div class="card"><h3>Presentation outline</h3><div class="tw"><table><thead><tr><th>#</th><th>Slide</th><th>Who</th><th>Duration</th></tr></thead><tbody>${SLIDES.map((s, i) => `<tr><td>${i + 1}</td><td>${s.t}</td><td>${s.who}</td><td>${s.sec} s</td></tr>`).join('')}</tbody></table></div><p class="small muted" style="margin-top:6px">Total: ${Math.round(SLIDES.reduce((a, s) => a + s.sec, 0) / 60 * 10) / 10} min. Both members take part in every stage and must be able to defend the whole.</p></div>
<div class="card"><h3>Defence tips</h3><ul><li>Always return to the thread: risk → COSO gap → action → KPI.</li><li>Distinguish case fact, inference and hypothesis.</li><li>Remind that P × G ranks, it does not measure.</li><li>Own the limits (R01 remains high after actions).</li></ul></div></div>
<div class="card"><h3>Likely jury questions</h3>${D.jury.map(j => `<details><summary>${esc(j.q)}</summary><p>${esc(j.r)}</p></details>`).join('')}</div>`;

V.qualite = () => {
  const c = QA();
  return hd("Quality control", "Automatic checks computed on the site data (single source)") + `<div class="card">${c.map(x => `<div class="qarow"><b class="${x.ok ? 'ok' : 'ko'}">${x.ok ? '✔' : '✘'}</b><div><b>${x.t}</b><div class="small muted">${x.d}</div></div></div>`).join('')}</div>
  <p class="small muted" style="margin-top:10px">The five deliverables (report, Excel workbook, matrix, note, presentation) are generated from the same data: same priority risks, same gaps, same decisions.</p>`;
};
function QA() {
  const out = []; const add = (t, ok, d) => out.push({ t, ok, d });
  add("At least 8 risks, with cause ≠ event ≠ consequences", D.risks.length >= 8 && D.risks.every(r => r.cause && r.evenement && r.cause !== r.evenement && r.cons.fin && r.cons.op && r.cons.rep), `${D.risks.length} risks; each has a cause, an event and three consequences (financial, operational, reputational).`);
  const txt = JSON.stringify({ ...D, meta: { ...D.meta, horsPerimetre: '' } }); const bad = txt.match(/\bVaR\b|\bPD\b|\bLGD\b|\bALM\b|AMMC|Bâle|solvabilité|dérivés/gi);
  add("No out-of-scope method", !bad, bad ? "Terms detected: " + [...new Set(bad)].join(', ') : "No excluded term in the data (VaR, PD/LGD, ALM, AMMC…) apart from the scoping mention.");
  add("Five COSO components documented with concrete observations", D.coso.length === 5 && D.coso.every(c => c.obs.length >= 3 && c.lacune), "Each component: question, ≥ 3 case-related observations, gap, alert/information/follow-up angle.");
  add("At least 5 recommendations Risk → COSO → Action → Owner → KPI", D.recos.length >= 5 && D.recos.every(r => r.risques.length && r.coso && r.action && r.resp && r.kpi), `${D.recos.length} complete recommendations.`);
  const refs = [...txt.matchAll(/H(\d\d)/g)].map(m => 'H' + m[1]); const unk = refs.filter(h => !D.hypotheses.some(x => x.id === h));
  add("Hypotheses explicitly flagged", D.hypotheses.length > 0 && !unk.length, `${D.hypotheses.length} hypotheses declared; each reference (H01…) points to an existing hypothesis.`);
  const ids = D.risks.map(r => r.id), cov = ids.filter(i => recosOf(i).length);
  add("Each risk is linked to a COSO gap and at least one recommendation", cov.length === ids.length && D.risks.every(r => r.lacune && r.coso), `${cov.length}/${ids.length} risks covered.`);
  add("All six case clues are used", D.indices.every(i => D.risks.some(r => r.indices.includes(i.id))), "Each clue is linked to at least one risk.");
  const one = D.raci.rows.every(r => r.v.filter(x => x.startsWith('A')).length === 1 && r.v.some(x => x.includes('R')));
  add("RACI: exactly one “A” and at least one “R” per row", one, `${D.raci.rows.length} activities checked.`);
  const hi = D.risks.filter(r => base(r).s >= 15);
  add("Each high risk has a priority action (wave 1 or 2)", hi.every(r => recosOf(r.id).some(x => x.prio <= 4)), "High risks: " + hi.map(r => r.id).join(', ') + '.');
  add("P × G rule stated as a pedagogical rule", /pédagogique/.test(D.meta.regleCotation), D.meta.regleCotation);
  return out;
}
