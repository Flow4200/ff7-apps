// Réseau d'abord (pour recevoir les mises à jour), copie locale si hors ligne.
const CACHE = "ff7-apps-2";
const FILES = ["./", "index.html", "agenda.html", "bloc-notes.html", "agenda.webmanifest", "bloc-notes.webmanifest",
  "apps.webmanifest", "icons/ff7-apps-192.png", "icons/agenda.svg", "icons/bloc-notes.svg", "icons/agenda-192.png", "icons/bloc-notes-192.png"];
self.addEventListener("install", e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(self.clients.claim()));
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request, { cache: "no-cache" }).then(r => {
    if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }
    return r;
  }).catch(() => caches.match(e.request, { ignoreSearch: true })));
});
