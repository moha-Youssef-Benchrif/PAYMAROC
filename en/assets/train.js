/* Grille de notation (couverture du dossier) et mode entraînement (fiches + jury simulé) */
const LS = { get(k, d) { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } } };
const MEMBERS = D.meta.membres;
const TRN = { m: 0, mode: 'cards', cat: "All", weak: false, cur: null, rev: false, jury: null };

/* ---------- Fiches générées à partir des données ---------- */
let _deck = null;
function buildDeck() {
  if (_deck) return _deck; const d = [];
  const cev = r => `<div class="cev"><div><h5>Cause</h5>${esc(r.cause)}</div><div><h5>Event</h5>${esc(r.evenement)}</div><div><h5>Consequences</h5><b>Fin.</b> ${esc(r.cons.fin)}<br><b>Op.</b> ${esc(r.cons.op)}<br><b>Rep.</b> ${esc(r.cons.rep)}</div></div>`;
  D.risks.forEach(r => {
    d.push({ id: 'cot-' + r.id, cat: "Rating", q: `Defend the rating of ${r.id}: ${r.titre}.`, a: `<p><b>P = ${r.p}</b>: ${esc(r.justP)}</p><p><b>G = ${r.g}</b>: ${esc(r.justG)}</p><p>Score ${r.p * r.g} (${ZL[zone(r.p * r.g)]}). Nature: ${r.basis}. Case clues: ${r.indices.join(', ')}.</p>` });
    d.push({ id: 'chn-' + r.id, cat: "Risks", q: `What is the cause → event → consequences chain of ${r.id} (${r.titre}) ?`, a: cev(r) });
    const rcs = recosOf(r.id);
    d.push({ id: 'rec-' + r.id, cat: "Recommendations", q: `For ${r.id}: which COSO gap, which control, which recommendation and which owner?`, a: `<p><b>Gap (${CK[r.coso]}):</b> ${esc(r.lacune)}</p><p><b>Check:</b> ${esc(r.controle)}</p><p><b>Recommendation(s):</b> ${rcs.map(x => `${x.id} ${esc(x.titre)} (${esc(A(x.resp).nom)}, KPI: ${esc(x.kpi)})`).join("; ")}</p>` });
  });
  D.coso.forEach(c => d.push({ id: 'cos-' + c.k, cat: 'COSO', q: `What does the diagnosis of “ ${CK[c.k]} ” show (maturity, observations, gap)?`, a: `<p><b>Maturity ${c.mat}/4</b> (target ${c.cible}). ${esc(c.q)}</p><ul>${c.obs.map(o => `<li>${esc(o)}</li>`).join('')}</ul><p><b>Gap:</b> ${esc(c.lacune)}</p>` }));
  D.conflits.forEach(k => d.push({ id: 'cf-' + k.id, cat: "Governance", q: `Which conflict of objectives opposes ${k.entre.map(x => A(x).nom).join(" and ")} ?`, a: `<p>${esc(k.txt)}</p><p>Risks concerned: ${k.risques.join(', ')}.</p>` }));
  D.raci.rows.forEach((r, i) => { const col = D.raci.cols, ap = col.filter((c, j) => r.v[j].startsWith('A')).map(c => A(c).nom), re = col.filter((c, j) => r.v[j].includes('R')).map(c => A(c).nom); d.push({ id: 'rac-' + i, cat: "Governance", q: `In the RACI, who approves and who performs: “ ${r.act} » ?`, a: `<p><b>Approves (A):</b> ${ap.join(', ')}<br><b>Performs (R):</b> ${re.join(', ')}</p><p class="small muted">Current finding: ${esc(r.constat)}</p>` }); });
  d.push({ id: 'met-pg', cat: "Method", q: "What does P × G mean, and what does it not mean?", a: `<p>${esc(D.meta.regleCotation)}</p><p>Thresholds: ${esc(D.meta.bareme)}.</p>` });
  d.push({ id: 'met-tie', cat: "Method", q: "How do you break a tie between two risks with the same score?", a: `<p>${esc(D.meta.departage)}</p><p>Example: R01 (4 × 5) comes before R04 (5 × 4) because its severity is higher.</p>` });
  d.push({ id: 'met-fait', cat: "Method", q: "What is the difference between a case fact, an inference and a hypothesis?", a: `<p><b>Case fact:</b> provided by the brief (${D.risks.filter(r => r.basis === "Case fact").length} risks rely on it).<br><b>Inference:</b> risk deduced from gaps, with no direct clue (${D.risks.filter(r => r.basis !== "Case fact").length} risks, cautious probability).<br><b>Hypothesis:</b> information added by the group (${D.hypotheses.length} in total, flagged H01 to H13).</p>` });
  d.push({ id: 'met-hp', cat: "Method", q: "Which techniques are out of scope, and why?", a: `<p>${esc(D.meta.horsPerimetre)}</p><p>Continuous assessment covers only sessions 1 to 7 of internal control and 1 to 4 of financial risk management.</p>` });
  d.push({ id: 'met-ar', cat: "Method", q: "What are the three decisions to get Management to take?", a: `<ol>${W3().map(w => { const rc = D.recos.find(r => r.id === w.rc); return `<li><b>${esc(w.t)}</b>: ${rc.id} ${esc(rc.titre)} (${esc(A(rc.resp).nom)})</li>`; }).join('')}</ol>` });
  d.push({ id: 'met-cp', cat: "Method", q: "What is the trade-off between commercial speed, acceptable risk and strength of controls?", a: `<p>${D.scenarios.map(s => `<b>${esc(s.nom)}</b>: speed ${s.rap}/5, risk ${s.risque}/5, controls ${s.ctrl}/5.`).join('<br>')}</p><p>Recommended: scenario C, with a two-lane release gate (fast for minor changes, full for payment).</p>` });
  d.push({ id: 'met-cr', cat: "Method", q: "How is the criticality of an incident determined, and what happens for a C1?", a: `<p>Criticality is the highest level among four dimensions: ${D.grille.dims.map(x => x.nom.toLowerCase()).join(', ')}. Maximum, not sum.</p><p><b>C1 :</b> ${esc(D.grille.niveaux[0].delai)}; ${esc(D.grille.niveaux[0].escalade)}.</p>` });
  D.jury.forEach((j, i) => d.push({ id: 'jur-' + i, cat: 'Jury', q: j.q, a: `<p>${esc(j.r)}</p>` }));
  return _deck = d;
}
const trKey = m => 'pm_train_' + m;
const trState = m => LS.get(trKey(m), {});
const isAcq = e => e && e.b >= 2;
function trStats(m, deck = buildDeck()) { const st = trState(m); const by = {}; deck.forEach(c => { const o = by[c.cat] = by[c.cat] || { n: 0, acq: 0, rev: 0 }; o.n++; const e = st[c.id]; if (isAcq(e)) o.acq++; else if (e) o.rev++; }); const n = deck.length, acq = deck.filter(c => isAcq(st[c.id])).length; return { by, n, acq, pct: Math.round(acq / n * 100), seen: Object.keys(st).length }; }
function trPick() {
  const st = trState(MEMBERS[TRN.m]); let pool = buildDeck().filter(c => (TRN.cat === "All" || c.cat === TRN.cat) && (!TRN.weak || (st[c.id] && !isAcq(st[c.id]))));
  if (!pool.length) return null; if (pool.length > 1 && TRN.cur) pool = pool.filter(c => c.id !== TRN.cur.id);
  const w = c => { const e = st[c.id]; return !e ? 3 : e.b === 0 ? 4 : e.b === 1 ? 2 : e.b === 2 ? 1 : .3; };
  let t = pool.reduce((a, c) => a + w(c), 0) * Math.random(); for (const c of pool) { t -= w(c); if (t <= 0) return c; } return pool[0];
}
function trRate(level) {
  const c = TRN.cur; if (!c) return; const m = MEMBERS[TRN.m], st = trState(m), e = st[c.id] || { b: 0, n: 0 };
  e.n++; e.b = level === "yes" ? Math.min(e.b + 1, 3) : level === 'moyen' ? 1 : 0; st[c.id] = e; LS.set(trKey(m), st);
  if (TRN.jury && !TRN.jury.done) { TRN.jury.log.push({ id: c.id, q: c.q, level }); }
}

/* ---------- Page Entraînement ---------- */
function fmtT(s) { s = Math.max(0, s); return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); }
V.entrainement = () => {
  const deck = buildDeck(), cats = ["All", ...[...new Set(deck.map(c => c.cat))]];
  const me = MEMBERS.map((m, i) => ({ m, s: trStats(m, deck) })), cur = me[TRN.m];
  const head = hd("Training", "Each member must be able to defend the whole file: revision sheets and mock jury", `<div class="seg" role="group" aria-label="Member">${MEMBERS.map((m, i) => `<button data-tm="${i}" aria-pressed="${TRN.m === i}">${esc(m)}</button>`).join('')}</div><div class="seg" role="group" aria-label="Mode"><button data-tmode="cards" aria-pressed="${TRN.mode === 'cards'}">Cards</button><button data-tmode="jury" aria-pressed="${TRN.mode === 'jury'}">Mock jury</button></div>`);
  const prog = `<div class="grid g2" style="margin-bottom:14px">${me.map((x, i) => `<div class="card"><div class="row"><b>${esc(x.m)}</b><span class="sp"></span><span class="score" style="color:var(--${x.s.pct >= 70 ? 'lo' : x.s.pct >= 35 ? 'mid' : 'hi'})">${x.s.pct}%</span></div><div class="pg"><i style="width:${x.s.pct}%"></i></div><p class="small muted" style="margin:6px 0 0">${x.s.acq} cards mastered out of ${x.s.n} · ${x.s.seen} views</p></div>`).join('')}</div>`;
  if (TRN.mode === 'jury') return head + prog + juryView();
  const c = TRN.cur && (TRN.cat === "All" || TRN.cur.cat === TRN.cat) ? TRN.cur : (TRN.cur = trPick());
  const st = trState(MEMBERS[TRN.m]);
  return head + prog + `<div class="card" style="margin-bottom:14px"><div class="row"><b class="small">Theme</b>${cats.map(k => `<button class="btn" data-tcat="${k}" aria-pressed="${TRN.cat === k}">${k}</button>`).join('')}<span class="sp"></span><label class="small"><input type="checkbox" id="t-weak" data-tweak ${TRN.weak ? 'checked' : ''}> Only to review</label></div>
  <div class="row small muted" style="margin-top:8px">${Object.entries(cur.s.by).map(([k, v]) => `<span>${k} ${v.acq}/${v.n}</span>`).join(' · ')}</div></div>
  ${c ? `<div class="fc" aria-live="polite"><div class="small muted">${c.cat} · ${st[c.id] ? (isAcq(st[c.id]) ? 'acquise' : "to review") : 'nouvelle'}</div><div class="q">${esc(c.q)}</div>
  ${TRN.rev ? `<div class="a">${c.a}</div><div class="row" style="margin-top:14px"><span class="small muted">Your answer was…</span><button class="btn" data-rate="non">✘ To review <kbd>1</kbd></button><button class="btn" data-rate="moyen">~ Hesitant <kbd>2</kbd></button><button class="btn pri" data-rate="oui">✔ I knew it <kbd>3</kbd></button></div>` : `<div class="row" style="margin-top:14px"><button class="btn pri" data-reveal>See the answer <kbd>Space</kbd></button><button class="btn" data-skip>Skip</button></div><p class="small muted">Answer aloud before revealing, as in front of the jury.</p>`}</div>` : `<div class="card"><p>${TRN.weak ? "No card to review for this theme: well done, or change theme." : "No card."}</p></div>`}
  <p class="small muted" style="margin-top:10px">Progress saved in this browser, separately for each member. The cards come from the same data as the register, the report and the presentation. <button class="btn" data-treset>↺ Reset ${esc(MEMBERS[TRN.m])}</button></p>`;
};
function juryView() {
  const J = TRN.jury;
  if (!J) return `<div class="card"><h3>Mock jury: 8 minutes of questions</h3><p>Randomly drawn questions (jury, ratings, COSO, governance, method). Answer aloud, then reveal the answer and rate yourself. At the end you get the list of points to review.</p><button class="btn pri" data-jstart>▶ Start for ${esc(MEMBERS[TRN.m])}</button></div>`;
  if (J.done) { const n = J.log.length, ok = J.log.filter(x => x.level === "yes").length, rev = J.log.filter(x => x.level !== "yes"); return `<div class="card"><h3>Session summary</h3><p><b>${ok}/${n}</b> questions mastered${n ? ` (${Math.round(ok / n * 100)}%)` : ''}.</p>${rev.length ? `<p class="small"><b>To review:</b></p><ul class="small">${rev.map(x => `<li>${esc(x.q)}</li>`).join('')}</ul>` : "<p>No question to review.</p>"}<button class="btn pri" data-jstart>New session</button> <button class="btn" data-tmode="cards">Back to the cards</button></div>`; }
  const c = J.q; return `<div class="card"><div class="row"><b>Question ${J.log.length + (J.rated ? 0 : 1)}</b><span class="sp"></span><span class="score" id="jt" style="font-size:1.4rem">${fmtT(J.dur - Math.floor((Date.now() - J.t0) / 1000))}</span><button class="btn" data-jend>Finish</button></div></div>
  <div class="fc"><div class="small muted">${c.cat}</div><div class="q">${esc(c.q)}</div>${TRN.rev ? `<div class="a">${c.a}</div><div class="row" style="margin-top:14px"><button class="btn" data-rate="non">✘ To review <kbd>1</kbd></button><button class="btn" data-rate="moyen">~ Hesitant <kbd>2</kbd></button><button class="btn pri" data-rate="oui">✔ I knew it <kbd>3</kbd></button></div>` : `<div class="row" style="margin-top:14px"><button class="btn pri" data-reveal>See the answer <kbd>Space</kbd></button></div>`}</div>`;
}
function jStart() { const pool = buildDeck().filter(c => ['Jury', "Rating", 'COSO', "Governance", "Method"].includes(c.cat)); TRN.jury = { t0: Date.now(), dur: 480, log: [], pool: pool.sort(() => Math.random() - .5), i: 0, done: false }; TRN.jury.q = TRN.jury.pool[0]; TRN.cur = TRN.jury.q; TRN.rev = false; clearInterval(TRN.iv); TRN.iv = setInterval(() => { const el = $('#jt'); if (!el || !TRN.jury || TRN.jury.done) return clearInterval(TRN.iv); const left = TRN.jury.dur - Math.floor((Date.now() - TRN.jury.t0) / 1000); el.textContent = fmtT(left); if (left <= 0) { TRN.jury.done = true; clearInterval(TRN.iv); render(); } }, 500); }

/* ---------- Page Grille de notation ---------- */
function CRIT() {
  const R_ = D.risks, all = (...a) => a.every(Boolean);
  return [
    { id: 'notions', n: "Mastery of concepts", pts: 3, obs: "Precision of the concepts studied; integration of the two subjects.", ou: [['cadrage', "Scoping"], ['coso', 'COSO'], ['transparence', "Transparency"]],
      auto: [["P × G rule stated as a pedagogical rule", /pédagogique/.test(D.meta.regleCotation)], ["Each recommendation links a risk (risk management) to a COSO gap (internal control)", D.recos.every(r => r.risques.length && r.coso)], ["Qualitative scale, thresholds and tie-break rule are explicit", all(D.meta.bareme, D.meta.departage)]] },
    { id: 'typo', n: "Identification and typology", pts: 3, obs: "Relevance of the eight risks, causes and consequences.", ou: [['registre', "Register"], ['cadrage', "Scoping"]],
      auto: [[`${R_.length} risks in the register (minimum 8)`, R_.length >= 8], ["Distinct cause, event and three consequences for each risk", R_.every(r => r.cause && r.evenement && r.cause !== r.evenement && r.cons.fin && r.cons.op && r.cons.rep)], ["The three categories (operational, financial, compliance) are represented", new Set(R_.map(r => r.cat)).size === 3], ["All six case clues are used", D.indices.every(i => R_.some(r => r.indices.includes(i.id)))]] },
    { id: 'carto', n: "Mapping and priorities", pts: 3, obs: "Justified rating, consistent ranking, readable presentation.", ou: [['carto', "Mapping"], ['dash', "Dashboard"]],
      auto: [["Each P and G rating is justified", R_.every(r => r.justP && r.justG)], ["Each risk cites its clues; inferences are flagged", R_.every(r => r.indices.length && r.basis)], ["Ranking with an explicit tie-break rule (score, severity, probability, identifier)", !!D.meta.departage && /gravité/.test(D.meta.departage)]] },
    { id: 'coso', n: "Internal control: COSO / AMMC", pts: 4, obs: "Diagnosis applied to the case; correct sector use of the AMMC.", ou: [['coso', 'COSO']], note: "The AMMC framework is reserved for topic 02: not applicable here and deliberately not used.",
      auto: [["Five COSO components documented", D.coso.length === 5], ["At least three concrete observations per component", D.coso.every(c => c.obs.length >= 3)], ["Each component read through the lens of alert · information · follow-up", D.coso.every(c => c.alerte && c.info && c.suivi)]] },
    { id: 'gouv', n: "Governance and stakeholders", pts: 3, obs: "Roles, responsibilities, conflicting objectives and information flow.", ou: [['acteurs', "Actors"], ['gouv', "Governance and RACI"], ['incidents', 'Incidents']],
      auto: [[`${D.actors.length} stakeholders (internal and external)`, D.actors.some(a => a.type === 'int') && D.actors.some(a => a.type === 'ext')], [`${D.conflits.length} conflicts of objectives analysed`, D.conflits.length >= 3], ["RACI: one A per activity", D.raci.rows.every(r => r.v.filter(x => x.startsWith('A')).length === 1)], ["Alert circuit and criticality grid defined", D.grille.etapes.length > 0 && D.grille.niveaux.length > 0]] },
    { id: 'reco', n: "Recommendations and deliverables", pts: 2, obs: "Feasibility of measures, quality of the report and tables.", ou: [['recos', "Recommendations"], ['rapport', "Report"], ['note', "Grade"], ['soutenance', "Defence"]],
      auto: [[`${D.recos.length} recommendations (minimum 5) with owner and KPI`, D.recos.length >= 5 && D.recos.every(r => r.resp && r.kpi)], ["Benefit, feasibility and limits for each", D.recos.every(r => r.benefice && r.faisabilite && r.limites)], ["Five deliverables available: report, register (Excel), RACI matrix, note, presentation", ['rapport', 'registre', 'gouv', 'note', 'soutenance'].every(k => NAV.some(n => n[0] === k))]] },
    { id: 'sout', n: "Individual defence", pts: 2, obs: "Personal mastery, argumentation and answers to questions.", ou: [['entrainement', "Training"], ['soutenance', "Defence"]], manual: true, auto: [] }
  ];
}
const CHK = [
  ['prob', "The research question is formulated and addressed throughout the file.", () => !!D.meta.problematique],
  ['reg', "The register contains at least eight case-specific risks and a justification of the scores.", () => D.risks.length >= 8 && D.risks.every(r => r.justP && r.justG)],
  ['coso', "The five COSO components are examined with concrete observations.", () => D.coso.length === 5 && D.coso.every(c => c.obs.length >= 3)],
  ['gouv', "Actors' responsibilities and governance gaps are made explicit.", () => D.raci.rows.length > 0 && D.conflits.length > 0 && D.risks.every(r => r.lacune)],
  ['reco', "At least five recommendations each link a risk, a weakness and an action.", () => D.recos.length >= 5 && D.recos.every(r => r.risques.length && r.coso && r.action)],
  ['hyp', "Fictional hypotheses are flagged and external sources are cited.", () => D.hypotheses.length > 0 && D.meta.references.length > 0],
  ['dfd', "Both members can explain every part and defend the choices.", null]
];
V.grille = () => {
  const C = CRIT(), sa = LS.get('pm_grille', {}), ck = LS.get('pm_chk', {}), tot = C.reduce((a, c) => a + c.pts, 0);
  const done = C.filter(c => !c.manual && c.auto.every(x => x[1])), ptsAuto = done.reduce((a, c) => a + c.pts, 0);
  const tr = MEMBERS.map(m => ({ m, s: trStats(m) }));
  const saLab = ["Not assessed", "To strengthen", "Solid"];
  return hd("Marking grid", "Where the file meets each criterion of the brief (20 points) and what remains to check", '') + `
  <div class="note warn" style="margin-bottom:14px"><b>What this page is, and is not.</b> It automatically checks what can be checked in the data (presence, quantity, consistency). It grades neither the quality of the argument nor the defence: it is not a forecast of your grade.</div>
  <div class="grid g3" style="margin-bottom:14px"><div class="card kpi"><div class="v">${done.length}/${C.length - 1}</div><div class="l">writing criteria automatically verified</div></div><div class="card kpi"><div class="v">${ptsAuto}/${tot - 2}</div><div class="l">points covered by these checks (excluding defence)</div></div><div class="card kpi"><div class="v">${tr.map(x => x.s.pct + "%").join(' · ')}</div><div class="l">cards mastered: ${tr.map(x => esc(x.m.split(' ')[0])).join(' · ')}</div></div></div>
  ${C.map(c => { const okAll = c.auto.every(x => x[1]); return `<div class="card" style="margin-bottom:12px"><div class="row"><h3 style="margin:0">${c.n}</h3><span class="tag" style="background:var(--surface2);color:var(--ink2);border-color:var(--line)">${c.pts} pts</span>${c.manual ? "<span class=\"tag z-mid\">To work on together</span>" : okAll ? "<span class=\"tag z-lo\">✔ Verified</span>" : "<span class=\"tag z-hi\">To fix</span>"}</div>
  <p class="small muted" style="margin:4px 0 8px">Expected by the brief: ${esc(c.obs)}</p>${c.note ? `<p class="small" style="color:var(--mid)">${esc(c.note)}</p>` : ''}
  ${c.auto.length ? `<ul class="chk">${c.auto.map(x => `<li class="${x[1] ? 'ok' : 'ko'}"><b>${x[1] ? '✔' : '✘'}</b> ${esc(x[0])}</li>`).join('')}</ul>` : `<p class="small">Practise together: ${tr.map(x => `<b>${esc(x.m)}</b> ${x.s.acq}/${x.s.n} cards mastered`).join(' · ')}. Each member answers alone, as on defence day.</p>`}
  <div class="row small" style="margin-top:6px"><span class="muted">See:</span>${c.ou.map(o => `<a href="#/${o[0]}" class="tag">${o[1]}</a>`).join(' ')}<span class="sp"></span><label>My opinion <select data-sa="${c.id}">${saLab.map((l, i) => `<option value="${i}" ${(sa[c.id] || 0) === i ? 'selected' : ''}>${l}</option>`).join('')}</select></label></div></div>`; }).join('')}
  <div class="card"><h3>Before submitting the project</h3><p class="small muted">The brief's checklist. Verifiable boxes tick themselves; the last one is for you to tick.</p>
  ${CHK.map(([id, t, f]) => { const auto = f ? f() : null, on = f ? auto : !!ck[id]; return `<label class="plan-row" style="margin-bottom:6px"><input type="checkbox" ${f ? 'disabled' : `data-chk="${id}"`} ${on ? 'checked' : ''}><span>${esc(t)}${f ? ` <span class="small muted">(${on ? "automatically verified" : "to fix"})</span>` : ` <span class="small muted">(to be confirmed by yourselves${tr.every(x => x.s.pct >= 70) ? ": your cards are over 70% mastered" : ": see Training"})</span>`}</span></label>`; }).join('')}</div>`;
};

/* ---------- Événements ---------- */
document.addEventListener('click', e => {
  const t = e.target;
  const tm = t.closest('[data-tm]'); if (tm) { TRN.m = +tm.dataset.tm; TRN.cur = null; TRN.rev = false; KEEP = true; return render(); }
  const md = t.closest('[data-tmode]'); if (md) { TRN.mode = md.dataset.tmode; if (TRN.mode === 'cards') { TRN.cur = null; TRN.rev = false; } KEEP = true; return render(); }
  const ct = t.closest('[data-tcat]'); if (ct) { TRN.cat = ct.dataset.tcat; TRN.cur = null; TRN.rev = false; KEEP = true; return render(); }
  if (t.closest('[data-reveal]')) { TRN.rev = true; KEEP = true; return render(); }
  if (t.closest('[data-skip]')) { TRN.cur = trPick(); TRN.rev = false; KEEP = true; return render(); }
  const rt = t.closest('[data-rate]'); if (rt) return rate(rt.dataset.rate);
  if (t.closest('[data-jstart]')) { jStart(); KEEP = true; return render(); }
  if (t.closest('[data-jend]')) { if (TRN.jury) { TRN.jury.done = true; clearInterval(TRN.iv); } KEEP = true; return render(); }
  if (t.closest('[data-treset]')) { LS.set(trKey(MEMBERS[TRN.m]), {}); TRN.cur = null; KEEP = true; return render(); }
});
function rate(level) {
  if (!TRN.cur) return; trRate(level);
  if (TRN.jury && !TRN.jury.done && TRN.mode === 'jury') { TRN.jury.i++; TRN.jury.q = TRN.jury.pool[TRN.jury.i % TRN.jury.pool.length]; TRN.cur = TRN.jury.q; } else TRN.cur = trPick();
  TRN.rev = false; KEEP = true; render();
}
document.addEventListener('change', e => {
  const t = e.target;
  if (t.dataset.tweak !== undefined) { TRN.weak = t.checked; TRN.cur = null; KEEP = true; render(); }
  if (t.dataset.sa) { const v = LS.get('pm_grille', {}); v[t.dataset.sa] = +t.value; LS.set('pm_grille', v); }
  if (t.dataset.chk) { const v = LS.get('pm_chk', {}); v[t.dataset.chk] = t.checked; LS.set('pm_chk', v); }
});
document.addEventListener('keydown', e => {
  if (cur !== 'entrainement' || /INPUT|SELECT|TEXTAREA/.test((document.activeElement || {}).tagName) || e.ctrlKey || e.metaKey) return;
  if ($('#pal') && $('#pal').classList.contains('on')) return;
  if (e.key === ' ' && !TRN.rev && TRN.cur) { e.preventDefault(); TRN.rev = true; KEEP = true; render(); }
  else if (TRN.rev && ['1', '2', '3'].includes(e.key)) rate(["no", 'moyen', "yes"][+e.key - 1]);
});
