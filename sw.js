// Abre o site mesmo sem internet. Com internet, usa sempre a versão mais nova.
var C = 'volta-aos-estudos';
self.addEventListener('install', function (e) { e.waitUntil(caches.open(C).then(function (c) { return c.addAll(['./', 'manifest.webmanifest', 'icones/icone-192.png']); }).then(function () { return self.skipWaiting(); })); });
self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });
self.addEventListener('fetch', function (e) {
  var u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin || u.pathname.indexOf(new URL('./', self.location).pathname) !== 0) return;
  var chave = e.request.mode === 'navigate' ? './' : e.request;
  e.respondWith(fetch(e.request).then(function (r) {
    if (r.ok) { var k = r.clone(); caches.open(C).then(function (c) { c.put(chave, k); }); }
    return r;
  }).catch(function () { return caches.match(chave); }));
});
