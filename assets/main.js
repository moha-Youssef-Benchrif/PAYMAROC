/* Icônes de navigation (trait, 24 px) */
const NAVICON = {
  dash: '<rect x="3" y="3" width="7" height="9" rx="1.6"/><rect x="14" y="3" width="7" height="5" rx="1.6"/><rect x="14" y="12" width="7" height="9" rx="1.6"/><rect x="3" y="16" width="7" height="5" rx="1.6"/>',
  cadrage: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.5"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3"/>',
  registre: '<path d="M9 6h12M9 12h12M9 18h12"/><circle cx="4.5" cy="6" r="1.2"/><circle cx="4.5" cy="12" r="1.2"/><circle cx="4.5" cy="18" r="1.2"/>',
  carto: '<rect x="3" y="3" width="5.5" height="5.5" rx="1.2"/><rect x="9.25" y="3" width="5.5" height="5.5" rx="1.2"/><rect x="15.5" y="3" width="5.5" height="5.5" rx="1.2"/><rect x="3" y="9.25" width="5.5" height="5.5" rx="1.2"/><rect x="9.25" y="9.25" width="5.5" height="5.5" rx="1.2"/><rect x="15.5" y="9.25" width="5.5" height="5.5" rx="1.2"/><rect x="3" y="15.5" width="5.5" height="5.5" rx="1.2"/><rect x="9.25" y="15.5" width="5.5" height="5.5" rx="1.2"/><rect x="15.5" y="15.5" width="5.5" height="5.5" rx="1.2"/>',
  acteurs: '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.6 2.7-6 6-6s6 2.4 6 6"/><circle cx="17.5" cy="9" r="2.5"/><path d="M16 14.2c3 .2 5 2 5 5"/>',
  gouv: '<rect x="9" y="3" width="6" height="5" rx="1.2"/><rect x="3" y="16" width="6" height="5" rx="1.2"/><rect x="15" y="16" width="6" height="5" rx="1.2"/><path d="M12 8v4M6 16v-4h12v4"/>',
  coso: '<path d="M12 3l8.6 6.2-3.3 10.1H6.7L3.4 9.2z"/><path d="M12 8.5l3.6 2.6-1.4 4.2H9.8l-1.4-4.2z"/>',
  incidents: '<path d="M5 21V4M5 4h11.5l-2 4 2 4H5"/>',
  recos: '<circle cx="12" cy="12" r="9"/><path d="M7.8 12.4l2.9 2.9 5.5-5.8"/>',
  transparence: '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  entrainement: '<path d="M4 20l1-4.2L16.6 4.2a2.1 2.1 0 013 3L8 18.9z"/><path d="M14 6.8l3.2 3.2"/>',
  excel: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9.5h18M3 14.5h18M9.5 4v16"/>',
  rapport: '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h6M9 16h6"/>',
  note: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>',
  soutenance: '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M12 16v4M8 20h8M10.5 8l4 2-4 2z"/>',
  grille: '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 9l1.4 1.4L12 8M8 15l1.4 1.4L12 14M14.5 9.5H17M14.5 15.5H17"/>',
  qualite: '<path d="M12 3l8 3v6c0 4.5-3.2 7.8-8 9-4.8-1.2-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 5-5"/>'
};
const navIcon = k => NAVICON[k] ? `<svg viewBox="0 0 24 24" aria-hidden="true">${NAVICON[k]}</svg>` : '';
const NAV = [['grp', 'Pilotage'], ['dash', '◧', 'Tableau de bord'], ['grp', 'Analyse'], ['cadrage', '◎', 'Cadrage et hypothèses'], ['registre', '☰', 'Registre des risques'], ['carto', '▦', 'Cartographie P × G'], ['acteurs', '⚇', 'Acteurs et conflits'], ['gouv', '⛓', 'Gouvernance et RACI'], ['coso', '⬠', 'Diagnostic COSO'], ['incidents', '⚑', 'Incidents'], ['recos', '✔', 'Recommandations'], ['grp', 'Méthode'], ['transparence', '◌', 'Transparence'], ['entrainement', '✎', 'Entraînement'], ['grp', 'Livrables'], ['excel', '▤', 'Classeur Excel (L2)'], ['rapport', '❡', 'Rapport (L1)'], ['note', '✉', 'Note de décision (L4)'], ['soutenance', '▶', 'Soutenance (L5)'], ['grille', '☑', 'Grille de notation'], ['qualite', '✓', 'Contrôle qualité']];
const TITLES = { dash: 'Tableau de bord', cadrage: 'Cadrage', registre: 'Registre', carto: 'Cartographie', acteurs: 'Acteurs', gouv: 'Gouvernance', coso: 'COSO', incidents: 'Incidents', recos: 'Recommandations', rapport: 'Rapport', note: 'Note de décision', soutenance: 'Soutenance', qualite: 'Qualité', transparence: 'Transparence', entrainement: 'Entraînement', grille: 'Grille de notation', excel: 'Classeur Excel' };
let cur = 'dash', KEEP = false;
function shell() {
  $('#app').innerHTML = `<aside class="side" id="side"><a class="brand" href="#/dash" aria-label="PayMaroc, retour au tableau de bord"><svg class="logo-mark" viewBox="0 0 48 48" role="img" aria-label="Logo PayMaroc"><rect width="48" height="48" rx="12" fill="var(--brand)"/><g fill="none" stroke="var(--surface)" stroke-opacity=".4"><rect x="8" y="8" width="8" height="8" rx="2"/><rect x="8" y="20" width="8" height="8" rx="2"/><rect x="20" y="8" width="8" height="8" rx="2"/></g><g fill="var(--surface)"><rect x="7.5" y="31.5" width="9" height="9" rx="2.2"/><rect x="19.5" y="31.5" width="9" height="9" rx="2.2"/><rect x="19.5" y="19.5" width="9" height="9" rx="2.2"/><rect x="31.5" y="31.5" width="9" height="9" rx="2.2"/><rect x="31.5" y="19.5" width="9" height="9" rx="2.2"/></g><rect x="31.5" y="7.5" width="9" height="9" rx="2.2" fill="#F0B656"/></svg><div><b class="wm">Pay<span>Maroc</span></b><small>Maîtrise des risques · G5 · 5GF</small></div></a>
  <div style="margin:2px 8px 4px"><button class="btn themebtn" type="button" style="width:100%;justify-content:center;min-height:40px"></button></div>
  <nav class="nav" id="nav">${NAV.map(n => n[0] === 'grp' ? `<div class="grp">${n[1]}</div>` : `<a href="#/${n[0]}" data-n="${n[0]}"><span class="ic">${navIcon(n[0]) || n[1]}</span>${n[2]}</a>`).join('')}</nav>
  <div><div class="grp" style="font-size:.68rem;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin:4px 8px">Cotation affichée</div><div class="seg" style="margin:4px 8px;display:flex"><button id="m-now" style="flex:1">Actuelle</button><button id="m-tgt" style="flex:1">Cible</button><button id="m-plan" style="flex:1">Plan</button></div><div id="ovflag" class="small" style="margin:6px 8px;color:var(--mid)"></div><div class="row" style="margin:6px 8px"><button class="btn" id="tr-toggle" aria-pressed="false" title="Affiche la provenance de chaque chiffre">◌ Transparence</button><button class="btn" id="theme">◐ Thème</button></div><div style="margin:6px 8px"><button class="btn" id="srch" style="width:100%;text-align:left">⌕ Rechercher <span class="muted small" style="float:right">Ctrl K</span></button></div></div>
  <div class="foot">${D.meta.ecole} · ${D.meta.professeur}<br>Cas fictif — hypothèses signalées.<br>P × G : règle pédagogique.</div></aside>
  <main class="main" id="view" tabindex="-1"></main>`;
  // thème : Auto (préférence du système) → Clair → Sombre ; choix mémorisé (localStorage), sans effet si le stockage est bloqué
  const THEMES = [['auto', 'Thème : auto', '◐'], ['light', 'Thème : clair', '☀'], ['dark', 'Thème : sombre', '☾']];
  const themeNow = () => { try { const t = localStorage.getItem('pm_theme'); return t === 'light' || t === 'dark' ? t : 'auto'; } catch (e) { return 'auto'; } };
  const themeApply = t => {
    const r = document.documentElement; if (t === 'auto') r.removeAttribute('data-theme'); else r.setAttribute('data-theme', t);
    const dark = t === 'dark' || (t === 'auto' && matchMedia('(prefers-color-scheme: dark)').matches);
    document.querySelectorAll('meta[name="theme-color"]').forEach(m => m.setAttribute('content', t === 'auto' ? (m.media.includes('dark') ? '#0a110e' : '#f5f7f6') : (dark ? '#0a110e' : '#f5f7f6')));
    const th = THEMES.find(x => x[0] === t);
    document.querySelectorAll('.themebtn').forEach(b => { b.textContent = b.classList.contains('tb-theme') ? th[2] : th[2] + ' ' + th[1]; b.setAttribute('aria-label', th[1] + ' — changer (auto, clair, sombre)'); b.title = th[1]; });
  };
  themeApply(themeNow());
  document.querySelectorAll('.themebtn').forEach(b => b.addEventListener('click', () => { const n = THEMES[(THEMES.findIndex(x => x[0] === themeNow()) + 1) % 3][0]; try { n === 'auto' ? localStorage.removeItem('pm_theme') : localStorage.setItem('pm_theme', n); } catch (e) { } themeApply(n); const l = $('#live'); if (l) l.textContent = THEMES.find(x => x[0] === n)[1]; }));
  const skip = '<a class="skip" href="#/" data-skip>Aller au contenu</a>';  // lien d'évitement : en-tête mobile + barre latérale bureau
  [document.querySelector('header.topbar'), $('#side')].forEach(c => c && !c.querySelector('.skip') && c.insertAdjacentHTML('afterbegin', skip));
  document.querySelectorAll('.skip').forEach(a => a.addEventListener('click', e => { e.preventDefault(); $('#view').focus(); }));
}
/* Pages chargées à la demande : le code des pages lourdes (rapport, classeur, entraînement, grille) n'est téléchargé qu'à la première visite */
const LAZY = { excel: ['extra', 'xl'], rapport: ['extra', 'xl'], note: ['extra', 'xl'], soutenance: ['extra', 'xl'], entrainement: ['extra'], grille: ['extra'] };
const LAZY_SRC = { extra: 'assets/extra.min.js', xl: 'assets/excel.js' }, _lp = {};
const lazyReady = k => k === 'xl' ? !!window.PM_XL : typeof V.grille === 'function';
function lazyLoad(k) {
  if (lazyReady(k)) return Promise.resolve();
  return _lp[k] = _lp[k] || new Promise((ok, ko) => { const el = document.createElement('script'); el.src = LAZY_SRC[k]; el.onload = ok; el.onerror = () => { delete _lp[k]; ko(); }; document.head.appendChild(el); });
}
function loadFonts() { if (document.getElementById('gf')) return; const l = document.createElement('link'); l.id = 'gf'; l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@700&display=swap'; document.head.appendChild(l); }
function render() {
  if (LAZY[cur] && !LAZY[cur].every(lazyReady)) {
    $('#view').innerHTML = '<div class="card"><p class="muted" style="margin:0">Chargement…</p></div>';
    const page = cur; Promise.all(LAZY[cur].map(lazyLoad)).then(() => { if (cur === page) render(); }, () => { $('#view').innerHTML = '<div class="card"><p>Cette page n\'a pas pu être chargée. Rechargez la page.</p></div>'; });
    return;
  }
  const keepMode = S.mode, doc = ['rapport', 'note'].includes(cur);
  if (doc) S.mode = 'now';
  let h;
  if (cur === 'rapport') h = `<div class="pbtn"><button class="btn pri" data-print="report">🖨 Imprimer / PDF</button><a class="btn" href="downloads/Livrable1_Rapport_PayMaroc_G5.docx" download>⬇ Word (.docx)</a><button class="btn" id="pages">Estimer les pages</button><span id="pg" class="small muted" style="align-self:center"></span></div>${REPORT()}`;
  else if (cur === 'note') h = `<div class="pbtn"><button class="btn pri" data-print="note">🖨 Imprimer / PDF (1 page A4)</button><a class="btn" href="downloads/Livrable4_Note_de_decision_PayMaroc_G5.docx" download>⬇ Word (.docx)</a><a class="btn" href="downloads/Livrable4_Note_de_decision_PayMaroc_G5.pdf" download>⬇ PDF</a></div>${NOTE()}`;
  else h = V[cur]();
  if (!doc) h = thread(cur) + h;
  $('#view').innerHTML = h; S.mode = keepMode;
  markWide();
  $$('#nav a').forEach(a => { const on = a.dataset.n === cur; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); }); movePill();
  $('#m-now').setAttribute('aria-pressed', S.mode === 'now'); $('#m-tgt').setAttribute('aria-pressed', S.mode === 'target'); $('#m-plan').setAttribute('aria-pressed', S.mode === 'plan'); $('#tr-toggle').setAttribute('aria-pressed', S.tr);
  $('#ovflag').textContent = hasOv() ? '⚠ Notes modifiées par simulation' : '';
  document.title = `${TITLES[cur]} — PayMaroc · Maîtrise des risques (G5)`;
  if (cur === 'incidents') simUpdate();
  if (cur === 'gouv') { const ok = D.raci.rows.every(r => r.v.filter(x => x.startsWith('A')).length === 1); $('#raci-check').innerHTML = `<b class="${ok ? 'ok' : 'ko'}">${ok ? '✔' : '✘'}</b> Contrôle : un seul « A » par activité (${D.raci.rows.length} lignes).`; }
  $('#side').classList.remove('open'); if (!KEEP) window.scrollTo(0, 0); $('#view').classList.toggle('anim', !KEEP); postRender(!KEEP); KEEP = false;
}
/* Transition entre pages : l'ancienne page sort en fondu (glissement vers l'arrière), la nouvelle entre depuis le sens de navigation */
const NAV_ORDER = NAV.filter(n => n[0] !== 'grp').map(n => n[0]);
let _rt = null, _routed = false;
function route() {
  const h = (location.hash || '#/dash').replace('#/', ''), next = (V[h] || LAZY[h] || ['rapport', 'note'].includes(h)) ? h : 'dash';
  const v = $('#view'), reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  clearTimeout(_rt);
  if (!_routed || next === cur || reduce || !v) { _routed = true; cur = next; render(); return; }
  const dir = NAV_ORDER.indexOf(next) >= NAV_ORDER.indexOf(cur) ? 1 : -1;
  v.style.setProperty('--dx', (-14 * dir) + 'px'); v.classList.add('leaving');
  _rt = setTimeout(() => { cur = next; render(); v.classList.remove('leaving'); v.style.setProperty('--dx', (22 * dir) + 'px'); v.classList.remove('enter'); void v.offsetWidth; v.classList.add('enter'); }, 120);
}
/* Repère de menu : une pastille unique glisse vers la page active */
function movePill(instant) {
  const nav = $('#nav'), a = $('#nav a.on'); if (!nav || !a) return; let pill = $('#nav-pill');
  if (!pill) { pill = document.createElement('div'); pill.id = 'nav-pill'; pill.className = 'nav-pill'; nav.prepend(pill); instant = true; }
  pill.style.transition = instant ? 'none' : ''; pill.style.height = a.offsetHeight + 'px'; pill.style.transform = `translateY(${a.offsetTop}px)`;
  if (instant) { void pill.offsetWidth; pill.style.transition = ''; }
}
function calcBlock(r, c) {
  const rk = ranked(), i = rankOf(r.id) - 1, same = rk.filter(x => x.id !== r.id && sc(x).s === c.s), o = S.ov[r.id], hs = hrefs(r);
  const mode = S.mode === 'target' ? 'cotation cible (hypothèse H12)' : S.mode === 'plan' ? 'cotation avec le plan choisi' : o ? 'note modifiée par simulation' : 'cotation du registre';
  return `<div class="calc"><div class="eq"><span>P</span><b>${c.p}</b><span>×</span><span>G</span><b>${c.g}</b><span>=</span><b class="res-n" style="color:var(--${zone(c.s)})">${c.s}</b></div>${gauge(c.s)}
  <p class="small" style="margin:10px 0 4px">Zone <b>${ZL[zone(c.s)]}</b> (${zone(c.s) === 'hi' ? '15 à 25' : zone(c.s) === 'mid' ? '6 à 12' : '1 à 5'}). Source affichée : ${mode}.</p>
  <p class="small" style="margin:0 0 4px"><b>Rang ${i + 1}/${rk.length}.</b> ${same.length ? `Ex æquo avec ${same.map(x => x.id).join(', ')} : départage par gravité, puis probabilité, puis identifiant.` : 'Score unique, aucun départage nécessaire.'}${rk[i - 1] ? ` Au-dessus : ${rk[i - 1].id} (${sc(rk[i - 1]).s}).` : ''}${rk[i + 1] ? ` En dessous : ${rk[i + 1].id} (${sc(rk[i + 1]).s}).` : ''}</p>
  <p class="small" style="margin:0 0 4px"><b>Sources :</b> ${basisTag(r)} · indices ${r.indices.join(', ')}${hs.length ? ' · ' + hs.map(h => `<a href="#transparence" data-gohyp>${hyp(h)}</a>`).join(' ') : ''}</p>
  ${o ? `<p class="small" style="margin:0 0 4px;color:var(--mid)">Note modifiée : P ${r.p} → ${o.p}, G ${r.g} → ${o.g}. <button class="btn" data-resetrisk="${r.id}">Rétablir</button></p>` : ''}
  <p class="small muted" style="margin:6px 0 0">${D.meta.regleCotation}</p></div>`;
}
function drawer(id) {
  const r = R(id), c = sc(r), b = base(r);
  $('#drawer').innerHTML = `<button class="btn x" data-close>✕</button><div class="row"><span class="chip z-${zone(c.s)}" style="cursor:default">${r.id}</span><h2 style="margin:0">${esc(r.titre)}</h2></div>
  <div class="row" style="margin:8px 0">${tagZ(c.s)} <span class="tag" style="background:var(--surface2)">${D.cats[r.cat]}</span> ${basisTag(r)} <b>P ${c.p} × G ${c.g} = ${c.s}</b> <span class="muted small">rang ${rankOf(r.id)}/${D.risks.length}</span></div>
  <div class="sec">Cause → événement → conséquences</div><div class="cev"><div><h5>Cause</h5>${esc(r.cause)}</div><div><h5>Événement de risque</h5>${esc(r.evenement)}</div><div><h5>Conséquences</h5><b>Financière</b> : ${esc(r.cons.fin)}<br><b>Opérationnelle</b> : ${esc(r.cons.op)}<br><b>Réputationnelle</b> : ${esc(r.cons.rep)}</div></div>
  <div class="sec">Justification de la cotation</div><p><b>P = ${b.p}</b> — ${esc(r.justP)}<br><b>G = ${b.g}</b> — ${esc(r.justG)}</p><p class="small muted">Indices du cas : ${r.indices.map(i => `<b>${i}</b> ${esc(D.indices[i - 1].txt)}`).join(' · ')}</p>
  <div class="sec">Comment ce score est calculé</div>${calcBlock(r, c)}
  <div class="sec">Lacune COSO et contrôle</div><p><span class="tag z-mid">${CK[r.coso]}</span> ${esc(r.lacune)}</p><p><b>Mesure de contrôle :</b> ${esc(r.controle)}</p>
  <div class="sec">Acteurs</div><p><b>Pilote :</b> ${actorChip(r.owner)}<br><b>Contribuent :</b> ${r.sources.map(actorChip).join(' ')}<br><b>Impactés :</b> ${r.impacted.map(actorChip).join(' ')}</p>
  <div class="sec">Recommandations</div>${recosOf(r.id).map(rc => `<div style="margin:8px 0"><b>${rc.id} — ${esc(rc.titre)}</b>${chainFor(rc, r.id)}</div>`).join('')}
  <p class="small muted">Cible après actions ${hyp('H12')} : ${r.target.p} × ${r.target.g} = ${r.target.p * r.target.g}</p>`;
  $('#dbg').classList.add('on'); $('#drawer').scrollTop = 0;
}
const closeDrawer = () => $('#dbg').classList.remove('on');
function simVals() { const v = {}; $$('[data-dim]').forEach(s => v[s.dataset.dim] = +s.value); return v; }
function simCrit() { const m = Math.max(0, ...Object.values(simVals())); return ['C4', 'C3', 'C2', 'C1'][m]; }
function simUpdate() { const c = simCrit(), n = D.grille.niveaux.find(x => x.c === c); const res = $('#sim-res'); if (!res) return; res.innerHTML = `<div class="small muted">Criticité retenue</div><div class="big" style="color:var(--${critZ(c)})">${c} — ${n.nom}</div><p style="margin:4px 0"><b>${n.delai}</b></p><p class="small" style="margin:0">${n.escalade}<br>Informer : ${n.qui.map(x => A(x).nom).join(', ')}</p>`; const nc = $('#n-crit'); if (nc) nc.textContent = c; }
/* Présentation */
let dk = { i: 0, t0: null, iv: null };
function deckShow(i) {
  dk.i = Math.max(0, Math.min(SLIDES.length - 1, i)); const s = SLIDES[dk.i];
  $('#stage').innerHTML = `<div class="slide">${dk.i === 0 ? '' : '<span class="slide-logo">' + LOGO_M.replace('width="26" height="26"', 'width="34" height="34"') + '</span>'}${s.h()}<div class="sn">${dk.i + 1} / ${SLIDES.length} · ${s.who}</div></div>`;
  deckFit();
  $('#dnotes').textContent = `Notes (${s.who}, ~${s.sec} s) : ${s.notes}`; $('#dpos').textContent = `${dk.i + 1}/${SLIDES.length} — ${s.t}`;
}
function deckFit() { const st = $('#stage'); if (!st || !st.clientWidth) return; st.style.setProperty('--k', Math.max(0.1, Math.min(1, (st.clientWidth - 12) / 1180, (st.clientHeight - 12) / 664)).toFixed(4)); }
// balayage tactile : gauche = suivante, droite = précédente (geste horizontal net, un seul doigt)
{ let t0 = null; const inStage = e => e.target.closest && e.target.closest('#stage');
  document.addEventListener('touchstart', e => { t0 = inStage(e) && e.touches.length === 1 ? { x: e.touches[0].clientX, y: e.touches[0].clientY, t: Date.now() } : null; }, { passive: true });
  document.addEventListener('touchcancel', () => { t0 = null; }, { passive: true });
  document.addEventListener('touchend', e => { if (!t0 || !e.changedTouches.length) return; const dx = e.changedTouches[0].clientX - t0.x, dy = e.changedTouches[0].clientY - t0.y, dt = Date.now() - t0.t; t0 = null;
    if (Math.abs(dx) >= 50 && Math.abs(dx) > 1.5 * Math.abs(dy) && dt < 800) deckShow(dk.i + (dx < 0 ? 1 : -1)); }, { passive: true }); }
window.addEventListener('resize', deckFit); window.addEventListener('orientationchange', () => setTimeout(deckFit, 250));
function deckOpen() { const m = S.mode; S.mode = 'now'; $('#deck').classList.add('on'); $('#deck').classList.toggle('nonotes', innerHeight < 520); deckShow(0); dk.m = m; }
function deckClose() { $('#deck').classList.remove('on'); S.mode = dk.m || S.mode; clearInterval(dk.iv); dk.iv = null; dk.t0 = null; $('#dtimer').textContent = '12:00'; }
function deckTimer() { if (dk.iv) { clearInterval(dk.iv); dk.iv = null; $('#dtoggle').textContent = '⏱ Chrono'; return; } dk.t0 = Date.now(); $('#dtoggle').textContent = '⏸ Pause'; dk.iv = setInterval(() => { const left = 720 - Math.floor((Date.now() - dk.t0) / 1000); const a = Math.abs(left); $('#dtimer').textContent = (left < 0 ? '-' : '') + String(Math.floor(a / 60)).padStart(2, '0') + ':' + String(a % 60).padStart(2, '0'); $('#dtimer').style.color = left < 60 ? '#ff8f80' : ''; }, 500); }

document.addEventListener('click', e => {
  const t = e.target;
  const rk = t.closest('[data-risk]'); if (rk && !t.closest('[data-close]')) { if (!t.closest('select')) drawer(rk.dataset.risk); return; }
  if (t.closest('[data-close]') || t.id === 'dbg') return closeDrawer();
  const f = t.closest('[data-f]'); if (f) { const [k, v] = f.dataset.f.split(':'); if (k === 'cat') V._cat = v; else V._z = v; return render(); }
  const gv = t.closest('[data-gv]'); if (gv) { V._gv = gv.dataset.gv; return render(); }
  const am = t.closest('.amap'); if (am) { V._hl = V._hl === am.dataset.hl ? null : am.dataset.hl; return render(); }
  const pr = t.closest('[data-print]'); if (pr) { document.body.classList.toggle('print-note', pr.dataset.print === 'note'); return window.print(); }
  if (t.id === 'm-now' || t.id === 'm-tgt') { S.mode = t.id === 'm-now' ? 'now' : 'target'; return render(); }
  if (t.id === 'theme') { const r = document.documentElement, d = r.dataset.theme || (matchMedia('(prefers-color-scheme:dark)').matches ? 'dark' : 'light'); r.dataset.theme = d === 'dark' ? 'light' : 'dark'; return render(); }
  if (t.id === 'reset-ov') { S.ov = {}; return render(); }
  const rr = t.closest('[data-resetrisk]'); if (rr) { delete S.ov[rr.dataset.resetrisk]; drawer(rr.dataset.resetrisk); return render(); }
  if (t.closest('[data-gohyp]')) { closeDrawer(); return; }
  if (t.id === 'csv-reg') return download('registre_risques_paymaroc.csv', toCSV([['Rang', 'ID', 'Catégorie', 'Risque', 'Cause', 'Événement', 'Conséq. financière', 'Conséq. opérationnelle', 'Conséq. réputationnelle', 'P', 'G', 'P×G', 'Niveau', 'Nature', 'COSO', 'Contrôle', 'Pilote'], ...ranked().map(r => [rankOf(r.id), r.id, D.cats[r.cat], r.titre, r.cause, r.evenement, r.cons.fin, r.cons.op, r.cons.rep, sc(r).p, sc(r).g, sc(r).s, ZL[zone(sc(r).s)], r.basis, CK[r.coso], r.controle, A(r.owner).nom])]));
  if (t.id === 'csv-raci') return download('raci_paymaroc.csv', toCSV([['Activité', ...D.raci.cols.map(c => A(c).nom), 'Constat actuel'], ...D.raci.rows.map(r => [r.act, ...r.v, r.constat])]));
  if (t.id === 'csv-inc') return download('suivi_incidents_paymaroc.csv', toCSV([['ID', 'Date', 'Source', 'Description', 'Service', 'Criticité', 'Risque', 'Responsable', 'Statut', 'PEC (min)', 'Cause racine', 'Action', 'Échéance'], ...INC.map(i => [i.id, i.date, i.source, i.desc, i.service, i.crit, i.risque, A(i.resp).nom, i.statut, i.pec, i.cause, i.action, i.ech])]));
  if (t.id === 'csv-rec') return download('recommandations_paymaroc.csv', toCSV([['Priorité', 'ID', 'Risques', 'Lacune COSO', 'Action', 'Responsable', 'Validation', 'KPI', 'Bénéfice', 'Faisabilité', 'Limites', 'Calendrier'], ...D.recos.map(r => [r.prio, r.id, r.risques.join(', '), CK[r.coso], r.action, A(r.resp).nom, A(r.valide).nom, r.kpi, r.benefice, r.faisabilite, r.limites, r.vague])]));
  if (t.id === 'inc-reset') { INC = JSON.parse(JSON.stringify(D.incidents)); incSave(INC); return render(); }
  if (t.id === 'n-add') { const d = $('#n-desc').value.trim(); if (!d) { $('#n-desc').focus(); return; } const n = INC.length + 1, dt = new Date(), ech = new Date(dt.getTime() + 7 * 864e5); INC.push({ id: 'INC-' + String(n).padStart(3, '0'), date: dt.toISOString().slice(0, 16).replace('T', ' '), source: $('#n-src').value, desc: d, service: $('#n-svc').value || '—', crit: simCrit(), risque: $('#n-risk').value, resp: $('#n-resp').value, statut: 'Ouvert', pec: 0, cause: 'À analyser', action: 'À définir', ech: ech.toISOString().slice(0, 10) }); incSave(INC); return render(); }
  if (t.id === 'pages') { const w = $('#report').offsetWidth, h = $('#report').scrollHeight; $('#pg').textContent = 'Estimation grossière : utiliser « Imprimer / PDF » pour le décompte exact (A4).'; return; }
  if (t.id === 'open-deck') return deckOpen();
  if (t.id === 'dnbtn') { const d = $('#deck'); d.classList.toggle('nonotes'); t.setAttribute('aria-pressed', String(!d.classList.contains('nonotes'))); deckFit(); return; } if (t.id === 'dclose') return deckClose(); if (t.id === 'dprev') return deckShow(dk.i - 1); if (t.id === 'dnext') return deckShow(dk.i + 1); if (t.id === 'dtoggle') return deckTimer();
});
document.addEventListener('input', e => {
  const t = e.target;
  if (t.dataset.sl) { const [id, k] = t.dataset.sl.split(':'), r = R(id); const o = S.ov[id] || { p: r.p, g: r.g }; o[k] = +t.value; if (o.p === r.p && o.g === r.g) delete S.ov[id]; else S.ov[id] = o; const c = sc(r); t.parentNode.firstChild.nodeValue = `${k.toUpperCase()} = ${t.value}`; const row = t.closest('.slrow'); const sp = row.lastElementChild; sp.textContent = c.s; sp.style.color = `var(--${zone(c.s)})`; row.firstElementChild.innerHTML = chip(r); $('#hm-wrap').innerHTML = heatmap(); $('#top4').innerHTML = topN(4).map(x => `${chip(x)} ${esc(x.titre)} (${sc(x).s})`).join('<br>'); $('#ovflag').textContent = hasOv() ? '⚠ Notes modifiées par simulation' : ''; }
});
document.addEventListener('change', e => {
  const t = e.target;
  if (t.dataset.dim) simUpdate();
  if (t.dataset.st) { INC[+t.dataset.st].statut = t.value; incSave(INC); render(); }
});
document.addEventListener('keydown', e => {
  if ($('#deck').classList.contains('on')) { if (['ArrowRight', 'PageDown', ' '].includes(e.key)) { e.preventDefault(); deckShow(dk.i + 1); } if (['ArrowLeft', 'PageUp'].includes(e.key)) deckShow(dk.i - 1); if (e.key === 'Escape') deckClose(); }
  else if (e.key === 'Escape') { closeDrawer(); const sd = $('#side'); if (sd && sd.classList.contains('open')) { sd.classList.remove('open'); const mb = $('#menubtn'); if (mb) mb.focus(); } }
});
// Panneaux (fiche risque, aide, recherche) : le focus entre à l'ouverture, reste piégé dedans, et revient à l'élément d'origine à la fermeture (clavier uniquement)
(() => {
  let kb = false, last = null; const opener = {}, PAN = '#dbg,#help,#pal,#deck';
  document.addEventListener('keydown', () => { kb = true; }, true);
  document.addEventListener('mousedown', () => { kb = false; }, true);
  document.addEventListener('focusin', e => { if (!e.target.closest(PAN)) last = e.target; });
  new MutationObserver(ms => ms.forEach(m => {
    const el = m.target; if (!['dbg', 'help', 'pal'].includes(el.id)) return;
    const on = el.classList.contains('on'), was = el.id in opener;
    if (on && !was) {
      opener[el.id] = kb ? last : null;
      if (el.id === 'dbg') { const d = $('#drawer'); d.tabIndex = -1; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); const h = d.querySelector('h2'); d.setAttribute('aria-label', h ? h.textContent : 'Détail'); const cb = d.querySelector('[data-close]'); if (cb) cb.setAttribute('aria-label', 'Fermer'); (cb || d).focus(); }
      else if (el.id === 'help') { el.tabIndex = -1; el.focus(); }
    } else if (!on && was) {
      const o = opener[el.id]; delete opener[el.id];
      if (o && document.contains(o) && !document.querySelector('#dbg.on,#help.on,#pal.on')) o.focus();
    }
  })).observe(document.body, { attributes: true, attributeFilter: ['class'], subtree: true });
  document.addEventListener('keydown', e => {
    const rb = e.target.closest && e.target.closest('[data-risk][role=button]'); if (rb && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); rb.click(); return; }
    if (e.key !== 'Tab') return;
    const box = document.querySelector('#pal.on') || document.querySelector('#help.on') || document.querySelector('#dbg.on #drawer'); if (!box) return;
    const f = [...box.querySelectorAll('a[href],button:not([disabled]),select,input,textarea,[tabindex]:not([tabindex="-1"])')].filter(x => x.offsetParent !== null), a = document.activeElement;
    if (!f.length) { e.preventDefault(); box.focus(); return; }
    if (!box.contains(a)) { e.preventDefault(); f[0].focus(); }
    else if (e.shiftKey && (a === f[0] || a === box)) { e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && a === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
  }, true);
})();
window.addEventListener('hashchange', route);
window.addEventListener('DOMContentLoaded', () => {
  document.body.insertAdjacentHTML('beforeend', `<div class="drawer-bg" id="dbg"><aside class="drawer" id="drawer" onclick="event.stopPropagation()"></aside></div>
  <div class="deck" id="deck"><div class="bar2"><b id="dpos"></b><span class="sp" style="flex:1"></span><span id="dtimer" style="font-variant-numeric:tabular-nums;font-weight:700">12:00</span><button class="btn" id="dtoggle">⏱ Chrono</button><button class="btn" id="dnbtn" aria-pressed="true">Notes</button><button class="btn" id="dprev">←</button><button class="btn" id="dnext">→</button><button class="btn" id="dclose">✕ Quitter</button></div><div class="rot" role="note">↻ Tournez l'appareil en horizontal pour mieux lire. Balayez pour changer de diapositive.</div><div class="stage" id="stage"></div><div class="notes" id="dnotes"></div></div>`);
  shell(); initTransp();
  $('#view').insertAdjacentHTML('beforebegin', '');
  route(); setTimeout(loadFonts, 700);
});

// tables larges : ombre sur le bord + indication « faire défiler » tant qu'on n'a pas fait défiler
// Accessibilité : niveaux de titres cohérents, noms des listes de statut, zones défilantes atteignables au clavier
function a11y() {
  let lv = $('#live'); if (!lv) { document.body.insertAdjacentHTML('beforeend', '<div id="live" class="sr-only" role="status" aria-live="polite"></div>'); lv = $('#live'); }
  if (lv.dataset.cur !== cur) { lv.dataset.cur = cur; lv.textContent = document.title.split(' — ')[0]; }
  const hs = [...document.querySelectorAll('#view h1,#view h2,#view h3,#view h4')], multi = hs.filter(h => h.tagName === 'H1').length > 1; let prev = 0, seen1 = false;
  hs.forEach(h => {
    let l = +h.tagName[1]; if (multi && seen1) l = Math.min(l + 1, 6); if (h.tagName === 'H1') seen1 = true;
    const want = prev === 0 ? 1 : Math.min(l, prev + 1);
    if (want !== +h.tagName[1]) h.setAttribute('aria-level', want); else h.removeAttribute('aria-level');
    prev = want;
  });
  document.querySelectorAll('#nav a').forEach(a => { if (a.classList.contains('on')) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
  const nv = $('#nav'); if (nv && !nv.hasAttribute('aria-label')) nv.setAttribute('aria-label', 'Navigation principale');
  const dp = $('#dprev'), dn = $('#dnext'); if (dp) dp.setAttribute('aria-label', 'Diapositive précédente'); if (dn) dn.setAttribute('aria-label', 'Diapositive suivante');
  // glyphes décoratifs (◐ ⌕ ▶ ⬇ …) masqués aux lecteurs d'écran
  document.querySelectorAll('#app button,#view button,#view a,#deck button').forEach(b => { const n = b.firstChild; if (n && n.nodeType === 3 && /^[◌◐⌕▶⬇↺✘✔⏱🖨☰✕]\s/u.test(n.textContent)) { const s = document.createElement('span'); s.setAttribute('aria-hidden', 'true'); s.textContent = n.textContent[0]; n.textContent = n.textContent.slice(1); b.insertBefore(s, n); } });
  // tableaux : nom (dernier titre qui précède) et portée des en-têtes
  const heads = [...document.querySelectorAll('#view h1,#view h2,#view h3,#view h4,#view .sec')];
  document.querySelectorAll('#view table').forEach(tb => {
    if (!tb.caption && !tb.hasAttribute('aria-label') && !tb.hasAttribute('aria-labelledby')) {
      let h = null; heads.forEach(x => { if (x.compareDocumentPosition(tb) & 4) h = x; });
      const tx = h && h.textContent.trim().replace(/\s+/g, ' ').slice(0, 90); tb.setAttribute('aria-label', tx || 'Informations générales');
    }
    tb.querySelectorAll('th:not([scope])').forEach(th => th.setAttribute('scope', th.closest('thead') || !th.parentElement.querySelector('td') ? 'col' : 'row'));
  });
  // éléments cliquables sans équivalent clavier : barres du tableau de bord
  document.querySelectorAll('#view [data-risk]').forEach(e => { if (!e.matches('button,a,select,input,[tabindex]') && !e.closest('button,a') && !e.querySelector('button,a,[tabindex],[data-risk]')) { e.tabIndex = 0; e.setAttribute('role', 'button'); if (!e.hasAttribute('aria-label')) e.setAttribute('aria-label', (e.title || e.textContent).trim().replace(/\s+/g, ' ').slice(0, 120)); } });
  document.querySelectorAll('#view select[data-st]').forEach(s => { const r = s.closest('tr'); s.setAttribute('aria-label', 'Statut de l\'incident ' + (r ? r.cells[0].textContent.trim() : '')); });
  const zs = document.querySelectorAll('#view .tw,#view .xlbox,#view pre.raw,#view .paper'); let zn = 0;
  zs.forEach(w => {
    if (w.matches('pre.raw') || w.scrollWidth > w.clientWidth || w.scrollHeight > w.clientHeight + 2) { zn++; w.tabIndex = 0; w.setAttribute('role', 'region'); w.setAttribute('aria-label', 'Zone défilante' + (zs.length > 1 ? ' ' + zn : '')); }
    else { w.removeAttribute('tabindex'); w.removeAttribute('role'); w.removeAttribute('aria-label'); }
  });
}
function markWide() { a11y(); document.querySelectorAll('.tw').forEach(w => { w.dataset.hint = 'Faire défiler →'; w.classList.toggle('more', w.scrollWidth > w.clientWidth + 2); if (w.scrollLeft < 8) w.classList.remove('moved'); }); }
window.addEventListener('resize', markWide);
document.addEventListener('scroll', e => { const w = e.target; if (w && w.classList && w.classList.contains('tw') && w.scrollLeft > 8) w.classList.add('moved'); }, true);
