#!/usr/bin/env python3
"""Prépare docs/ : le site statique optimisé (minifié), servi par GitHub Pages depuis /docs.

Optimisations : scripts regroupés et minifiés (assets/app.min.js), styles minifiés et intégrés au HTML,
classeur (excel.js) chargé seulement par les pages qui l'utilisent, polices non bloquantes, écran de démarrage immédiat."""
import hashlib, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle import CORE, EXTRA, minify_js, minify_css

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = f'{root}/docs'
rd = lambda p: open(p, encoding='utf-8').read()
shutil.rmtree(out, ignore_errors=True); os.makedirs(f'{out}/assets'); os.makedirs(f'{out}/downloads')

js = minify_js([rd(f'{root}/assets/{f}') for f in CORE]); extra = minify_js([rd(f'{root}/assets/{f}') for f in EXTRA]); css = minify_css(rd(f'{root}/assets/styles.css'))
open(f'{out}/assets/app.min.js', 'w', encoding='utf-8').write(js); open(f'{out}/assets/extra.min.js', 'w', encoding='utf-8').write(extra)
shutil.copy(f'{root}/assets/excel.js', f'{out}/assets/excel.js')
for f in ('favicon.svg', 'logo.svg', 'logo-mark.svg', 'logo-192.png', 'logo-512.png', 'logo-maskable-512.png', 'apple-touch-icon.png', 'logo-horizontal.png', 'banner.png', 'banner-en.png'): shutil.copy(f'{root}/assets/{f}', f'{out}/assets/{f}')
for f in sorted(os.listdir(f'{root}/downloads')):  # tout est publié
    shutil.copy(f'{root}/downloads/{f}', f'{out}/downloads/{f}')

def page(src, dst, boot_label, sw='sw.js', pre=''):
    html = rd(src)
    html = re.sub(r'<script src="assets/[^"]+"></script>\n?', '', html)
    boot = ('.boot{position:fixed;inset:0;display:grid;place-items:center;align-content:center;gap:14px;background:var(--bg);color:var(--ink2);font:600 .9rem Inter,system-ui,sans-serif}'
            '.boot i{display:block;width:44px;height:44px;border-radius:12px;background:var(--brand);animation:bt 1s ease-in-out infinite alternate}@keyframes bt{to{transform:scale(.82);opacity:.6}}')
    html = re.sub(r'<link rel="stylesheet" href="[^"]*assets/styles.css">', lambda m: f'<style>{css}{boot}</style>\n<script defer src="assets/app.min.js"></script>', html)
    html = html.replace('<div class="app" id="app"></div>', f'<div class="app" id="app"><div class="boot" role="status"><i></i><span>{boot_label}</span></div></div>')
    html = html.replace('<link rel="icon"', f'<link rel="manifest" href="manifest.webmanifest">\n<meta name="theme-color" content="#f5f7f6" media="(prefers-color-scheme: light)">\n<meta name="theme-color" content="#0a110e" media="(prefers-color-scheme: dark)">\n<link rel="apple-touch-icon" href="{pre}assets/apple-touch-icon.png">\n<link rel="icon"', 1)
    html = html.replace('</body>', f"<script>if('serviceWorker'in navigator&&/^https?:/.test(location.protocol))addEventListener('load',function(){{navigator.serviceWorker.register('{sw}').catch(function(){{}})}})</script></body>")
    assert 'styles.css' not in html and 'app.min.js' in html and 'class="boot"' in html
    open(dst, 'w', encoding='utf-8').write(html)
page(f'{root}/index.html', f'{out}/index.html', 'Chargement…'); open(f'{out}/.nojekyll', 'w').close()
# version anglaise : scripts traduits (tools/i18n/build_en.js → en/assets), mêmes styles et images
if os.path.isdir(f'{root}/en/assets'):
    os.makedirs(f'{out}/en/assets')
    open(f'{out}/en/assets/app.min.js', 'w', encoding='utf-8').write(minify_js([rd(f'{root}/en/assets/{f}') for f in CORE]))
    open(f'{out}/en/assets/extra.min.js', 'w', encoding='utf-8').write(minify_js([rd(f'{root}/en/assets/{f}') for f in EXTRA]))
    shutil.copy(f'{root}/en/assets/excel.js', f'{out}/en/assets/excel.js')
    page(f'{root}/en/index.html', f'{out}/en/index.html', 'Loading…', '../sw.js', '../')
print('OK', out, '| app.min.js', len(js) // 1024, 'Ko | extra.min.js', len(extra) // 1024, 'Ko | CSS', len(css) // 1024, 'Ko')

# manifeste d'application (installation « Ajouter à l'écran d'accueil ») : un par langue
def manifest(lang, base, name, desc):
    icons = [{'src': f'{base}assets/logo-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
             {'src': f'{base}assets/logo-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
             {'src': f'{base}assets/logo-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]
    return json.dumps({'name': name, 'short_name': 'PayMaroc', 'description': desc, 'lang': lang, 'dir': 'ltr',
                       'start_url': './', 'scope': './' if lang == 'fr' else '../', 'display': 'standalone', 'orientation': 'any',
                       'theme_color': '#1f6b45', 'background_color': '#f5f7f6', 'categories': ['education', 'finance'], 'icons': icons}, ensure_ascii=False, indent=2)
open(f'{out}/manifest.webmanifest', 'w', encoding='utf-8').write(manifest('fr', '', 'PayMaroc — Maîtrise des risques', "Site interactif : maîtrise des risques d'une fintech en phase de croissance (cas fictif)."))
if os.path.isdir(f'{out}/en'): open(f'{out}/en/manifest.webmanifest', 'w', encoding='utf-8').write(manifest('en', '../', 'PayMaroc — Risk management', 'Interactive site: risk management for a fintech in its growth phase (fictional case).'))

# service worker : met le site en cache (HTML, scripts, styles, images) pour l'usage hors connexion ; pas les téléchargements
files = sorted(os.path.relpath(os.path.join(d, f), out).replace(os.sep, '/') for d, _, fs in os.walk(out) for f in fs if not os.path.relpath(os.path.join(d, f), out).startswith('downloads/') and f not in ('sw.js', '.nojekyll'))
version = hashlib.sha1(b''.join(rd(f'{out}/{f}').encode() if f.endswith(('.js', '.html', '.css', '.svg')) else open(f'{out}/{f}', 'rb').read() for f in files)).hexdigest()[:10]
precache = ['./', 'en/'] + files
open(f'{out}/sw.js', 'w', encoding='utf-8').write(f"""// Généré par tools/build_pages.py — ne pas modifier à la main.
const CACHE = 'paymaroc-{version}', FILES = {json.dumps(precache)};
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, {{ cache: 'reload' }})))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('paymaroc-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {{
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || u.pathname.includes('/downloads/')) return;   // téléchargements : réseau seulement
  e.respondWith(caches.open(CACHE).then(c => c.match(r, {{ ignoreSearch: true }}).then(hit => hit || fetch(r).catch(() => r.mode === 'navigate' ? c.match(u.pathname.includes('/en/') ? 'en/' : './') : Response.error()))));
}});
""")
print('service worker : version', version, '|', len(precache), 'fichiers en cache')
