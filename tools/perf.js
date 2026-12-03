// Mesure le chargement d'une URL avec un réseau et un processeur bridés (type mobile 4G lente).
// Usage : node tools/perf.js <url> [runs]
const { chromium } = require('playwright');
(async () => {
  const url = process.argv[2], runs = +(process.argv[3] || 3), out = [];
  const b = await chromium.launch();
  for (let i = 0; i < runs; i++) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, serviceWorkers: 'block' }), p = await ctx.newPage(), cdp = await ctx.newCDPSession(p);
    await cdp.send('Network.enable'); await cdp.send('Network.clearBrowserCache'); await cdp.send('Network.setCacheDisabled', { cacheDisabled: true });
    await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6 * 1024 * 1024 / 8, uploadThroughput: 750 * 1024 / 8 });
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
    let bytes = 0, reqs = 0; const files = {};
    cdp.on('Network.loadingFinished', e => { bytes += e.encodedDataLength; }); cdp.on('Network.responseReceived', e => { reqs++; files[e.response.url.split('/').slice(-2).join('/')] = e.response.encodedDataLength; });
    const t0 = Date.now(); await p.goto(url, { waitUntil: 'commit' });
    await p.waitForSelector('#view .hero, #view h1', { timeout: 60000 }); const tReady = Date.now() - t0;
    await p.waitForLoadState('load'); const tLoad = Date.now() - t0;
    const m = await p.evaluate(() => { const fcp = performance.getEntriesByName('first-contentful-paint')[0]; const nav = performance.getEntriesByType('navigation')[0]; return { fcp: fcp ? Math.round(fcp.startTime) : null, dcl: Math.round(nav.domContentLoadedEventEnd) }; });
    out.push({ ...m, ready: tReady, load: tLoad, kb: Math.round(bytes / 1024), reqs }); await ctx.close();
  }
  const med = k => out.map(o => o[k]).sort((a, c) => a - c)[Math.floor(out.length / 2)];
  console.log(JSON.stringify({ url, runs, 'FCP ms': med('fcp'), 'DOMContentLoaded ms': med('dcl'), 'Page interactive (contenu affiché) ms': med('ready'), 'load ms': med('load'), 'Ko transférés': med('kb'), requêtes: med('reqs') }, null, 1));
  await b.close();
})();
