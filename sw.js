// Caches the app, engine and fonts so the app opens fast and works with weak internet.
// Client details and reports are never cached (they only exist in the page's memory).
const C = "bd-phone-v4";
self.addEventListener("install", e => self.skipWaiting());
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k))))); self.clients.claim(); });
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.protocol === "blob:" || u.hostname.includes("open-meteo") || u.hostname.includes("razorpay") || u.pathname.startsWith("/api/")) return;
  const fresh = u.origin === location.origin;   // own files: network first, cache as fallback
  e.respondWith(fresh
    ? fetch(e.request).then(r => { const c = r.clone(); caches.open(C).then(x => x.put(e.request, c)); return r; }).catch(() => caches.match(e.request))
    : caches.match(e.request).then(m => m || fetch(e.request).then(r => { const c = r.clone(); caches.open(C).then(x => x.put(e.request, c)); return r; })));
});
