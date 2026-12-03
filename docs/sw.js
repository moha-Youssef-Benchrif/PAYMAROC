// Généré par tools/build_pages.py — ne pas modifier à la main.
const CACHE = 'paymaroc-7c18c60730', FILES = ["./", "en/", "assets/app.min.js", "assets/apple-touch-icon.png", "assets/banner-en.png", "assets/banner.png", "assets/excel.js", "assets/extra.min.js", "assets/favicon.svg", "assets/logo-192.png", "assets/logo-512.png", "assets/logo-horizontal.png", "assets/logo-mark.svg", "assets/logo-maskable-512.png", "assets/logo.svg", "en/assets/app.min.js", "en/assets/excel.js", "en/assets/extra.min.js", "en/index.html", "en/manifest.webmanifest", "index.html", "manifest.webmanifest"];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('paymaroc-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || u.pathname.includes('/downloads/')) return;   // téléchargements : réseau seulement
  e.respondWith(caches.open(CACHE).then(c => c.match(r, { ignoreSearch: true }).then(hit => hit || fetch(r).catch(() => r.mode === 'navigate' ? c.match(u.pathname.includes('/en/') ? 'en/' : './') : Response.error()))));
});
