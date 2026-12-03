#!/usr/bin/env python3
"""Refonte visuelle créative : icônes de navigation dessinées, tuiles KPI avec anneaux, héros à motif de matrice, heatmap tactile, papier millimétré, mode sombre approfondi. Idempotent."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, s): open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(s)
def patch(path, pairs):
    s = rd(path)
    for a, b in pairs:
        if b in s: continue
        if a not in s: raise SystemExit('INTROUVABLE %s : %s' % (path, a[:80]))
        s = s.replace(a, b, 1)
    wr(path, s)

# ---------- 1. icônes de navigation ----------
ICONS = {
 'dash': '<rect x="3" y="3" width="7" height="9" rx="1.6"/><rect x="14" y="3" width="7" height="5" rx="1.6"/><rect x="14" y="12" width="7" height="9" rx="1.6"/><rect x="3" y="16" width="7" height="5" rx="1.6"/>',
 'cadrage': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.5"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3"/>',
 'registre': '<path d="M9 6h12M9 12h12M9 18h12"/><circle cx="4.5" cy="6" r="1.2"/><circle cx="4.5" cy="12" r="1.2"/><circle cx="4.5" cy="18" r="1.2"/>',
 'carto': '<rect x="3" y="3" width="5.5" height="5.5" rx="1.2"/><rect x="9.25" y="3" width="5.5" height="5.5" rx="1.2"/><rect x="15.5" y="3" width="5.5" height="5.5" rx="1.2"/><rect x="3" y="9.25" width="5.5" height="5.5" rx="1.2"/><rect x="9.25" y="9.25" width="5.5" height="5.5" rx="1.2"/><rect x="15.5" y="9.25" width="5.5" height="5.5" rx="1.2"/><rect x="3" y="15.5" width="5.5" height="5.5" rx="1.2"/><rect x="9.25" y="15.5" width="5.5" height="5.5" rx="1.2"/><rect x="15.5" y="15.5" width="5.5" height="5.5" rx="1.2"/>',
 'acteurs': '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.6 2.7-6 6-6s6 2.4 6 6"/><circle cx="17.5" cy="9" r="2.5"/><path d="M16 14.2c3 .2 5 2 5 5"/>',
 'gouv': '<rect x="9" y="3" width="6" height="5" rx="1.2"/><rect x="3" y="16" width="6" height="5" rx="1.2"/><rect x="15" y="16" width="6" height="5" rx="1.2"/><path d="M12 8v4M6 16v-4h12v4"/>',
 'coso': '<path d="M12 3l8.6 6.2-3.3 10.1H6.7L3.4 9.2z"/><path d="M12 8.5l3.6 2.6-1.4 4.2H9.8l-1.4-4.2z"/>',
 'incidents': '<path d="M5 21V4M5 4h11.5l-2 4 2 4H5"/>',
 'recos': '<circle cx="12" cy="12" r="9"/><path d="M7.8 12.4l2.9 2.9 5.5-5.8"/>',
 'transparence': '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'entrainement': '<path d="M4 20l1-4.2L16.6 4.2a2.1 2.1 0 013 3L8 18.9z"/><path d="M14 6.8l3.2 3.2"/>',
 'excel': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9.5h18M3 14.5h18M9.5 4v16"/>',
 'rapport': '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h6M9 16h6"/>',
 'note': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>',
 'soutenance': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M12 16v4M8 20h8M10.5 8l4 2-4 2z"/>',
 'grille': '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 9l1.4 1.4L12 8M8 15l1.4 1.4L12 14M14.5 9.5H17M14.5 15.5H17"/>',
 'qualite': '<path d="M12 3l8 3v6c0 4.5-3.2 7.8-8 9-4.8-1.2-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 5-5"/>',
}
icons_js = "/* Icônes de navigation (trait, 24 px) */\nconst NAVICON = " + "{\n" + ",\n".join(f"  {k}: '{v}'" for k, v in ICONS.items()) + "\n};\nconst navIcon = k => NAVICON[k] ? `<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\">${NAVICON[k]}</svg>` : '';\n"
patch('assets/main.js', [
 ("const NAV = [", icons_js + "const NAV = ["),
 ('<span class="ic">${n[1]}</span>${n[2]}</a>', '<span class="ic">${navIcon(n[0]) || n[1]}</span>${n[2]}</a>'),
])

# ---------- 2. tuiles KPI avec anneaux ----------
patch('assets/views.js', [
 ("const kpi = (v, l, n, col) => `<div class=\"card kpi\"><div class=\"v\" ${col ? `style=\"color:var(--${col})\"` : ''}>${v}</div><div class=\"l\">${l}</div>${n ? `<div class=\"n\">${n}</div>` : ''}</div>`;",
  "const kpi = (v, l, n, col, viz) => `<div class=\"card kpi\"><div class=\"kpi-t\"><div class=\"v\" ${col ? `style=\"color:var(--${col})\"` : ''}>${v}</div><div class=\"l\">${l}</div>${n ? `<div class=\"n\">${n}</div>` : ''}</div>${viz ? `<div class=\"kpi-viz\">${viz}</div>` : ''}</div>`;"),
 (" + ' inférences')}", " + ' inférences', '', ringZones(rk))}"),
 ("cnt('mid') + ' modérés · ' + cnt('lo') + ' faibles', 'hi')}", "cnt('mid') + ' modérés · ' + cnt('lo') + ' faibles', 'hi', ringPct(cnt('hi') / Math.max(rk.length, 1), 'hi'))}"),
 ("'indicateur de lecture, pas une perte attendue')}", "'indicateur de lecture, pas une perte attendue', '', ringPct(+avg / 25, zone(+avg)))}"),
 ("(D.coso.reduce((a, c) => a + c.cible, 0) / 5).toFixed(1) + ' (hypothèse)', 'mid')}", "(D.coso.reduce((a, c) => a + c.cible, 0) / 5).toFixed(1) + ' (hypothèse)', 'mid', ringPct(+mat / 4, 'mid', D.coso.reduce((a, c) => a + c.cible, 0) / 5 / 4))}"),
])
open(os.path.join(ROOT, 'assets/ui.js'), 'a', encoding='utf-8').write("""
/* ---------- Anneaux des tuiles KPI ---------- */
function ringSvg(segs, tick) {
  const R = 21, C = 2 * Math.PI * R; let off = 0;
  const arcs = segs.filter(s => s.v > 0).map(s => { const len = s.v * C, gap = segs.length > 1 ? 1.6 : 0; const el = `<circle r="${R}" cx="28" cy="28" fill="none" stroke="${s.c}" stroke-width="7" stroke-dasharray="${Math.max(len - gap, 0.01)} ${C}" stroke-dashoffset="${-off}" transform="rotate(-90 28 28)"/>`; off += len; return el; }).join('');
  let t = ''; if (tick != null) { const a = tick * 2 * Math.PI - Math.PI / 2, x1 = 28 + Math.cos(a) * 16.5, y1 = 28 + Math.sin(a) * 16.5, x2 = 28 + Math.cos(a) * 26, y2 = 28 + Math.sin(a) * 26; t = `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="var(--ink)" stroke-width="2" stroke-linecap="round"><title>Cible</title></line>`; }
  return `<svg viewBox="0 0 56 56" width="56" height="56" aria-hidden="true"><circle r="${R}" cx="28" cy="28" fill="none" stroke="var(--surface2)" stroke-width="7"/><g class="ring-g">${arcs}</g>${t}</svg>`;
}
const ringPct = (p, z, tick) => ringSvg([{ v: Math.min(Math.max(p, 0), 1), c: `var(--${z})` }], tick);
const ringZones = rk => ringSvg(['hi', 'mid', 'lo'].map(z => ({ v: rk.filter(r => zone(sc(r).s) === z).length / Math.max(rk.length, 1), c: `var(--${z})` })));
""")

# ---------- 3. styles ----------
css = rd('assets/styles.css')
if 'visual_refresh' not in css:
    css += """
/* ---- visual_refresh : navigation, tuiles, héros, heatmap, papier millimétré ---- */
.nav a{position:relative;transition:background .15s,transform .15s,color .15s}
.nav a:hover{transform:translateX(2px)}
.nav a.on{box-shadow:inset 3px 0 0 var(--brand)}
.nav .ic{width:20px;height:20px;display:grid;place-items:center;flex:none}
.nav .ic svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:1.75;stroke-linecap:round;stroke-linejoin:round;opacity:.85}
.nav a.on .ic svg{opacity:1;stroke-width:2}
.nav .grp{display:flex;align-items:center;gap:8px}.nav .grp::after{content:"";flex:1;height:1px;background:var(--line)}
/* tuiles KPI */
.kpi{display:flex;justify-content:space-between;align-items:center;gap:10px;position:relative;overflow:hidden;transition:transform .2s,box-shadow .2s}
.kpi:hover{transform:translateY(-2px);box-shadow:0 2px 4px rgba(20,40,30,.06),0 10px 24px rgba(20,40,30,.1)}
.kpi::after{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,var(--brand),color-mix(in srgb,var(--brand) 20%,transparent))}
.kpi-t{min-width:0}.kpi-viz{flex:none}.kpi-viz svg{display:block}
.ring-g{transform-origin:28px 28px}
#view.anim .ring-g{animation:ringIn .9s cubic-bezier(.2,.7,.2,1) both .15s}
@keyframes ringIn{from{opacity:0;transform:rotate(-80deg) scale(.88)}to{opacity:1;transform:none}}
/* héros : maillage de lumière et filigrane de matrice */
.hero{position:relative;isolation:isolate;overflow:hidden;
  background:radial-gradient(520px 240px at 0% 0%,color-mix(in srgb,var(--brand) 16%,transparent),transparent 70%),radial-gradient(460px 260px at 100% 100%,color-mix(in srgb,var(--mid) 15%,transparent),transparent 70%),linear-gradient(135deg,color-mix(in srgb,var(--brand-tint) 70%,var(--surface)),var(--surface) 62%)}
.hero::before{content:"";position:absolute;right:-18px;bottom:-22px;width:300px;height:300px;z-index:-1;opacity:.9;pointer-events:none;
  background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cg%3E%3Crect x='2' y='2' width='17' height='17' rx='3' fill='%232d7d4f' fill-opacity='.10'/%3E%3Crect x='21' y='2' width='17' height='17' rx='3' fill='%232d7d4f' fill-opacity='.08'/%3E%3Crect x='40' y='2' width='17' height='17' rx='3' fill='%23b9770e' fill-opacity='.10'/%3E%3Crect x='59' y='2' width='17' height='17' rx='3' fill='%23b9770e' fill-opacity='.12'/%3E%3Crect x='78' y='2' width='17' height='17' rx='3' fill='%23c2392b' fill-opacity='.12'/%3E%3Crect x='2' y='21' width='17' height='17' rx='3' fill='%232d7d4f' fill-opacity='.08'/%3E%3Crect x='21' y='21' width='17' height='17' rx='3' fill='%23b9770e' fill-opacity='.08'/%3E%3Crect x='40' y='21' width='17' height='17' rx='3' fill='%23b9770e' fill-opacity='.10'/%3E%3Crect x='59' y='21' width='17' height='17' rx='3' fill='%23c2392b' fill-opacity='.10'/%3E%3Crect x='78' y='21' width='17' height='17' rx='3' fill='%23c2392b' fill-opacity='.14'/%3E%3Crect x='2' y='40' width='17' height='17' rx='3' fill='%232d7d4f' fill-opacity='.06'/%3E%3Crect x='21' y='40' width='17' height='17' rx='3' fill='%23b9770e' fill-opacity='.08'/%3E%3Crect x='40' y='40' width='17' height='17' rx='3' fill='%23b9770e' fill-opacity='.12'/%3E%3Crect x='59' y='40' width='17' height='17' rx='3' fill='%23c2392b' fill-opacity='.12'/%3E%3Crect x='78' y='40' width='17' height='17' rx='3' fill='%23c2392b' fill-opacity='.10'/%3E%3C/g%3E%3C/svg%3E") no-repeat center/contain}
.hero-r{position:relative}
/* heatmap tactile */
.hm .cell{transition:transform .15s,box-shadow .15s}
.hm .cell:hover{transform:scale(1.04);z-index:2;box-shadow:0 6px 16px rgba(20,40,30,.18)}
.hm .cell.z-hi{background:linear-gradient(150deg,var(--hi-bg),color-mix(in srgb,var(--hi-bg) 82%,var(--hi)))}
.hm .cell.z-mid{background:linear-gradient(150deg,var(--mid-bg),color-mix(in srgb,var(--mid-bg) 84%,var(--mid)))}
.hm .cell.z-lo{background:linear-gradient(150deg,var(--lo-bg),color-mix(in srgb,var(--lo-bg) 86%,var(--lo)))}
.hm .chip{box-shadow:0 1px 2px rgba(0,0,0,.14),inset 0 0 0 1px color-mix(in srgb,currentColor 25%,transparent);background:color-mix(in srgb,var(--surface) 78%,transparent)}
.bar{border-radius:8px;padding:2px 6px;margin:0 -6px;transition:background .15s}.bar:hover{background:var(--surface2)}
.bar .tr{box-shadow:inset 0 1px 2px rgba(0,0,0,.06)}.bar .fl{background-image:linear-gradient(180deg,rgba(255,255,255,.28),transparent)}
/* papier millimétré discret en tête de page */
.main{position:relative}
.main::before{content:"";position:absolute;left:0;right:0;top:0;height:380px;pointer-events:none;z-index:0;background-image:radial-gradient(color-mix(in srgb,var(--ink) 11%,transparent) 1px,transparent 1.3px);background-size:22px 22px;-webkit-mask-image:linear-gradient(to bottom,#000 0,transparent 100%);mask-image:linear-gradient(to bottom,#000 0,transparent 100%)}
.main>*{position:relative;z-index:1}
/* titres de page */
.top h1{letter-spacing:-.03em}
.top h1::after{content:"";display:block;width:44px;height:4px;border-radius:2px;margin-top:8px;background:linear-gradient(90deg,var(--brand),#F0B656)}
/* cartes : arêtes plus nettes */
.card{border-color:color-mix(in srgb,var(--line) 85%,var(--brand) 6%)}
/* mode sombre approfondi */
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0a110e;--surface:#131d18;--surface2:#1a2820;--line:#25362c;--shadow:0 1px 2px rgba(0,0,0,.5),0 8px 24px rgba(0,0,0,.25)}}
:root[data-theme="dark"]{--bg:#0a110e;--surface:#131d18;--surface2:#1a2820;--line:#25362c;--shadow:0 1px 2px rgba(0,0,0,.5),0 8px 24px rgba(0,0,0,.25)}
@media (max-width:980px){.kpi-viz svg{width:44px;height:44px}.hero::before{width:210px;height:210px}.top h1::after{width:36px}}
@media (prefers-reduced-motion:reduce){.nav a:hover,.kpi:hover,.hm .cell:hover{transform:none}}
@media print{.main::before,.hero::before{display:none}}
"""
    wr('assets/styles.css', css)
print('ok')
