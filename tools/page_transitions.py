#!/usr/bin/env python3
"""Animation de transition entre les pages : sortie en fondu et glissement dans le sens de navigation, entrée symétrique, repère de menu qui glisse. Idempotent."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()

s = rd('assets/main.js')
if '_routed' not in s:
    old = "function route() { const h = (location.hash || '#/dash').replace('#/', ''); cur = (V[h] || LAZY[h] || ['rapport', 'note'].includes(h)) ? h : 'dash'; render(); }"
    assert old in s, 'route() introuvable'
    new = """/* Transition entre pages : l'ancienne page sort en fondu (glissement vers l'arrière), la nouvelle entre depuis le sens de navigation */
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
}"""
    s = s.replace(old, new, 1)
    marker = "$$('#nav a').forEach(a => a.classList.toggle('on', a.dataset.n === cur));"
    assert marker in s, 'marqueur nav introuvable'
    s = s.replace(marker, marker + " movePill();", 1)
    open(os.path.join(ROOT, 'assets/main.js'), 'w', encoding='utf-8').write(s)

css = rd('assets/styles.css')
if 'viewIn' not in css:
    css += """
/* ---- transitions entre pages ---- */
#view{transition:opacity .12s ease,transform .12s ease}
#view.leaving{opacity:0;transform:translateX(var(--dx,-14px))}
#view.enter{animation:viewIn .4s cubic-bezier(.2,.75,.2,1) both}
@keyframes viewIn{from{opacity:0;transform:translateX(var(--dx,22px))}to{opacity:1;transform:none}}
.nav{position:relative}
.nav-pill{position:absolute;left:0;right:0;top:0;border-radius:8px;background:var(--brand-tint);box-shadow:inset 3px 0 0 var(--brand);transition:transform .34s cubic-bezier(.2,.85,.25,1),height .25s;z-index:0;pointer-events:none}
.nav a{z-index:1}.nav a.on{background:transparent;box-shadow:none}
@media (prefers-reduced-motion:reduce){#view,.nav-pill{transition:none!important}#view.enter{animation:none}}
"""
    open(os.path.join(ROOT, 'assets/styles.css'), 'w', encoding='utf-8').write(css)
print('ok')
