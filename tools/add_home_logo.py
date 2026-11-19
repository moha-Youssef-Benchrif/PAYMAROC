#!/usr/bin/env python3
"""Ajoute le logo PayMaroc en tête de la page d'accueil (bloc d'ouverture du tableau de bord). Idempotent."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def patch(path, pairs):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        if b in s:
            continue
        if a not in s:
            raise SystemExit('INTROUVABLE %s : %s' % (path, a[:70]))
        s = s.replace(a, b, 1)
    open(p, 'w', encoding='utf-8').write(s)

patch('assets/ui.js', [
    ("function heroBlock() {",
     """/* Pictogramme du logo (couleurs du thème) ; animated : les cases se construisent l'une après l'autre */
function logoMark(size, animated) {
  const cells = [[7.5, 31.5], [19.5, 31.5], [19.5, 19.5], [31.5, 31.5], [31.5, 19.5]];
  return `<svg class="logo-mark${animated ? ' lm-anim' : ''}" viewBox="0 0 48 48" width="${size}" height="${size}" role="img" aria-label="Logo PayMaroc"><rect width="48" height="48" rx="12" fill="var(--brand)"/><g fill="none" stroke="var(--surface)" stroke-opacity=".4"><rect x="8" y="8" width="8" height="8" rx="2"/><rect x="8" y="20" width="8" height="8" rx="2"/><rect x="20" y="8" width="8" height="8" rx="2"/></g><g fill="var(--surface)">${cells.map(([x, y], i) => `<rect x="${x}" y="${y}" width="9" height="9" rx="2.2" style="--k:${i}"/>`).join('')}</g><rect x="31.5" y="7.5" width="9" height="9" rx="2.2" fill="#F0B656" style="--k:5"/></svg>`;
}
function heroBlock() {"""),
    ("""return `<div class="hero card"><div class="hero-l"><div class="kick">La question</div>""",
     """return `<div class="hero card"><div class="hero-l"><div class="hero-brand">${logoMark(64, true)}<div><b class="wm xl">Pay<span>Maroc</span></b><small>Maîtrise des risques · cas fictif · ${esc(D.meta.filiere)} · ${esc(D.meta.ecole)} · Groupe ${esc(D.meta.groupe)}</small></div></div><div class="kick">La question</div>"""),
])

css = os.path.join(ROOT, 'assets/styles.css')
s = open(css, encoding='utf-8').read()
if '.hero-brand' not in s:
    open(css, 'a', encoding='utf-8').write("""
/* ---- logo sur la page d'accueil ---- */
.hero-brand{display:flex;align-items:center;gap:16px;margin:0 0 18px;padding-bottom:16px;border-bottom:1px solid var(--line)}
.hero-brand .logo-mark{width:64px;height:64px;border-radius:16px;filter:drop-shadow(0 6px 14px color-mix(in srgb,var(--brand) 38%,transparent))}
.wm.xl{display:block;font-size:2.1rem;letter-spacing:-.03em}
.hero-brand small{display:block;margin-top:4px;font-size:.72rem;letter-spacing:.09em;text-transform:uppercase;color:var(--muted);font-weight:600}
.lm-anim rect{transform-box:fill-box;transform-origin:center}
#view.anim .lm-anim g:last-of-type rect,#view.anim .lm-anim>rect:last-child{animation:pop .5s cubic-bezier(.2,.8,.3,1.3) both;animation-delay:calc(var(--k,0)*90ms + 150ms)}
@media (max-width:980px){.hero-brand .logo-mark{width:48px;height:48px;border-radius:12px}.wm.xl{font-size:1.6rem}.hero-brand{gap:12px}}
""")
print('ok')
