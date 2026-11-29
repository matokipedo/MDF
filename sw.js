/* MDF offline-first service worker: precache the kit, cache media on first play */
const CACHE = 'mdf-v1.4.0+trc40089e';
const CORE = ['./', 'index.html', 'content.js', 'translations.js', 'manifest.webmanifest', 'icon.svg', 'mk-brand.js', 'matokipedo.jpg'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return; // never cache Supabase calls
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request).then(r => {
    if (r.ok && (u.pathname.includes('/media/') || CORE.some(p => u.pathname.endsWith(p.replace('./', ''))))) {
      const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy));
    }
    return r;
  }).catch(() => caches.match('index.html'))));
});
