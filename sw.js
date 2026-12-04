// Esquiva Hoyos: caché para abrir rápido y jugar sin señal (2026-12-03).
// Estrategia: responde desde el caché si existe y en paralelo baja la versión nueva (la próxima visita ya la usa).
const CACHE = 'eh-v1';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(c => c.addAll(['./', './index.html', './comunas.js', './data.js', './manifest.json', './icon.svg']))); });
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;   // contador de visitas y otros sitios: sin caché
  e.respondWith(caches.open(CACHE).then(async c => {
    const hit = await c.match(e.request, { ignoreSearch:u.pathname.endsWith('/') || u.pathname.endsWith('index.html') });
    const net = fetch(e.request).then(r => { if (r.ok) c.put(e.request, r.clone()); return r; }).catch(() => hit);
    return hit || net;
  }));
});
