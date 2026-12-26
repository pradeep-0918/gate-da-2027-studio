/* ==========================================================================
   GATE DA 2027 Studio v11.1 — Offline-Ready Service Worker (PWA)
   Strategy: Network-First for same-origin HTML/JS/CSS (fresh deploys win!)
             with automatic cache fallback for offline commutes.
   ========================================================================== */
const CACHE_NAME = "gate-da-2027-v12-1";
const CORE_SHELL = [
  "./",
  "./index.html",
  "./manifest.json",
  "./assets/styles.css?v=12.1",
  "./assets/monitor.js?v=12.1",
  "./data/bundles/atlas_all.js?v=12.1",
  "./data/bundles/atlas_deep_all.js?v=12.1",
  "./data/bundles/atlas_v5_all.js?v=12.1",
  "./data/bundles/atlas_v6_all.js?v=12.1",
  "./data/v11_tools.js?v=12.1",
  "./data/v12_coverage.js?v=12.1",
  "./assets/visuals.js?v=12.1",
  "./assets/sim_v8.js?v=12.1",
  "./assets/sim_v9.js?v=12.1",
  "./assets/flowcharts.js?v=12.1",
  "./assets/solvers.js?v=12.1",
  "./assets/app.js?v=12.1",
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => cache.addAll(CORE_SHELL).catch(() => {}))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  event.respondWith(
    fetch(req)
      .then((resp) => {
        if (resp && resp.status === 200 && resp.type === "basic") {
          const clone = resp.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(req, clone)).catch(() => {});
        }
        return resp;
      })
      .catch(() => caches.match(req).then((hit) => hit || caches.match("./index.html")))
  );
});
