// ACE offline support: pages you have opened, plus the site's styles, scripts, fonts and posters,
// stay available without a connection. Videos are streamed and not cached here.
const VERSION = 'ace-v1';
const CORE = ['./', 'maths/', 'maths/practice/', 'me/', 'maths/board-questions/', 'manifest.webmanifest', 'favicon.svg', 'icon-192.png'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(CORE.map((p) => new URL(p, self.registration.scope)))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== VERSION).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});

self.addEventListener('fetch', (e) => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin || req.headers.has('range') || /\.(mp4|webm)$/.test(url.pathname)) return;
  if (req.mode === 'navigate') {
    // Pages: network first so new lessons show up, cached copy when offline.
    e.respondWith(fetch(req).then((res) => {
      const copy = res.clone();
      if (res.ok) caches.open(VERSION).then((c) => c.put(req, copy));
      return res;
    }).catch(() => caches.match(req).then((r) => r || caches.match(new URL('./', self.registration.scope)))));
    return;
  }
  // Styles, scripts, fonts, posters: cached first, refreshed in the background.
  e.respondWith(caches.match(req).then((hit) => {
    const net = fetch(req).then((res) => {
      if (res.ok) { const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); }
      return res;
    }).catch(() => hit);
    return hit || net;
  }));
});
