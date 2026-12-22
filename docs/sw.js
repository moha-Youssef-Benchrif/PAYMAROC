// Généré par tools/build_pages.py — ne pas modifier à la main.
const CACHE = 'paymaroc-4ac0629f6d', FILES = ["./", "assets/app.min.js", "assets/apple-touch-icon.png", "assets/banner.png", "assets/excel.js", "assets/extra.min.js", "assets/favicon.svg", "assets/logo-192.png", "assets/logo-512.png", "assets/logo-horizontal.png", "assets/logo-mark.svg", "assets/logo-maskable-512.png", "assets/logo.svg", "index.html", "manifest.webmanifest", "downloads/Diaporama_PayMaroc_G5.pptx", "downloads/Diaporama_PayMaroc_G5_Court.pptx", "downloads/Livrable1_Rapport_PayMaroc_G5.docx", "downloads/Livrable2_Registre_Risques_PayMaroc_G5.xlsx", "downloads/Livrable4_Note_de_decision_PayMaroc_G5.docx", "downloads/Livrable4_Note_de_decision_PayMaroc_G5.pdf", "downloads/Livrable5_Presentation_PayMaroc_G5.pptx", "downloads/Processus_Conception_Site_PayMaroc_G5.pptx"];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('paymaroc-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || (u.pathname.includes('/downloads/') && !FILES.some(f => u.pathname.endsWith('/' + f)))) return;   // gros téléchargements : réseau seulement
  e.respondWith(caches.open(CACHE).then(c => c.match(r, { ignoreSearch: true }).then(hit => hit || fetch(r).catch(() => r.mode === 'navigate' ? c.match('./') : Response.error()))));
});
