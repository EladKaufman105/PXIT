/* PXIT service worker.
   - app shell: cache-first (updates arrive as a new cache version; the page offers "refresh")
   - libraries / models / font from other origins: cache-first at runtime, so PXIT works offline after the first use
   - share target: images shared from Android are parked in a cache, then the app imports them
   Photos are never sent anywhere. */
const SHELL_CACHE = 'pxit-shell-v13';
const RUNTIME_CACHE = 'pxit-runtime-v1';   // models are large: keep this name stable across app updates
const SHARE_CACHE = 'pxit-share';
const ON_DOMAIN = /(^|\.)eladkaufman\.com$/.test(self.location.hostname);
const FONT_URL = ON_DOMAIN ? self.location.origin + '/face-blur/home/fonts/allo-hebrew.woff2' : 'https://eladkaufman105.github.io/face-blur/home/fonts/allo-hebrew.woff2';
const SHELL = ['./', './index.html', './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png', './icons/icon-maskable-512.png', './icons/apple-touch-icon.png', './icons/favicon-32.png'];
const RUNTIME_HOSTS = [
  { host: 'cdn.jsdelivr.net', prefix: '/npm/onnxruntime-web@' },
  { host: 'eladkaufman105.github.io', prefix: '/face-blur/models/' },
  { host: 'eladkaufman105.github.io', prefix: '/face-blur/beta/models/' },
  { host: 'eladkaufman105.github.io', prefix: '/face-blur/home/fonts/' },
  { host: self.location.hostname, prefix: '/face-blur/models/' },
  { host: self.location.hostname, prefix: '/face-blur/beta/models/' },
  { host: self.location.hostname, prefix: '/face-blur/home/fonts/' },
  { host: 'huggingface.co', prefix: '/morsetechlab/yolov11-license-plate-detection/' },
];

self.addEventListener('install', e => {
  e.waitUntil((async () => {
    await (await caches.open(SHELL_CACHE)).addAll(SHELL.map(u => new Request(u, { cache: 'reload' })));
    // the font is requested before the worker controls the page on the very first visit: fetch it now (best effort)
    try { const f = FONT_URL, r = await fetch(f, { mode: 'cors' }); if (cacheable(r)) await (await caches.open(RUNTIME_CACHE)).put(f, r); } catch (err){ /* offline font falls back to the system one */ }
  })());
});
self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k !== SHELL_CACHE && k !== RUNTIME_CACHE && k !== SHARE_CACHE) await caches.delete(k);
    await self.clients.claim();
  })());
});
self.addEventListener('message', e => { if (e.data && e.data.type === 'SKIP_WAITING') self.skipWaiting(); });

const isRuntime = url => RUNTIME_HOSTS.some(r => url.hostname === r.host && url.pathname.startsWith(r.prefix));
// only complete, readable (CORS or same-origin) responses are kept: no opaque or partial ones
const cacheable = res => res && res.ok && res.status === 200 && (res.type === 'cors' || res.type === 'basic');

self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method === 'POST' && url.origin === location.origin && new URL('./', self.registration.scope).pathname === url.pathname){
    e.respondWith(handleShare(req, url)); return;
  }
  if (req.method !== 'GET') return;
  if (isRuntime(url)) { e.respondWith(runtimeFetch(req)); return; }   // checked first: the models live on the same origin as the app
  if (url.origin === location.origin){
    e.respondWith((async () => {
      const hit = await caches.match(req, { ignoreSearch: req.mode === 'navigate', cacheName: SHELL_CACHE });
      if (hit) return hit;
      try {
        const res = await fetch(req);
        if (cacheable(res) && SHELL.some(s => new URL(s, self.registration.scope).href === url.href.split('?')[0])) (await caches.open(SHELL_CACHE)).put(req, res.clone());
        return res;
      } catch (err){
        if (req.mode === 'navigate'){ const fb = await caches.match('./index.html', { cacheName: SHELL_CACHE }); if (fb) return fb; }
        throw err;
      }
    })());
    return;
  }
});

async function runtimeFetch(req){
  const cache = await caches.open(RUNTIME_CACHE);
  const hit = await cache.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (cacheable(res) && !req.headers.get('range')) { try { await cache.put(req, res.clone()); } catch (err){ /* quota */ } }
  return res;
}

async function handleShare(req, url){
  try {
    const form = await req.formData();
    const files = form.getAll('media').filter(f => f && f.type && f.type.startsWith('image/'));
    await caches.delete(SHARE_CACHE);
    const c = await caches.open(SHARE_CACHE);
    let i = 0;
    for (const f of files) await c.put(`/__share/${i++}`, new Response(f, { headers: { 'content-type': f.type, 'x-name': encodeURIComponent(f.name || 'image') } }));
  } catch (err){ /* fall through: open the app anyway */ }
  const dest = new URL('./', self.registration.scope); url.searchParams.forEach((v, k) => dest.searchParams.set(k, v)); dest.searchParams.set('share', '1');
  return Response.redirect(dest.href, 303);
}
