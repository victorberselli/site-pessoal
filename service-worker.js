const CACHE_NAME = 'victor-site-282be629b5';
const OFFLINE_URL = '/site-pessoal/offline/';
const ADMIN_PREFIX = '/site-pessoal/admin/';
const APP_SHELL = [
    '/site-pessoal/',
    '/site-pessoal/blog/',
    OFFLINE_URL,
    '/site-pessoal/static/css/tailwind.css?v=282be629b5',
    '/site-pessoal/static/home/manifest.webmanifest',
    '/site-pessoal/static/home/icon.svg',
    '/site-pessoal/static/home/logo.png',
];

self.addEventListener('install', (event) => {
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then((cache) => cache.addAll(APP_SHELL))
            .then(() => self.skipWaiting())
    );
});

self.addEventListener('activate', (event) => {
    event.waitUntil(
        caches.keys()
            .then((keys) => Promise.all(
                keys
                    .filter((key) => key !== CACHE_NAME)
                    .map((key) => caches.delete(key))
            ))
            .then(() => self.clients.claim())
    );
});

self.addEventListener('fetch', (event) => {
    const request = event.request;
    const url = new URL(request.url);

    if (
        request.method !== 'GET'
        || url.origin !== self.location.origin
        || url.pathname.startsWith(ADMIN_PREFIX)
    ) {
        return;
    }

    if (request.mode === 'navigate') {
        event.respondWith((async () => {
            try {
                const response = await fetch(request);
                if (response.ok) {
                    const cache = await caches.open(CACHE_NAME);
                    await cache.put(request, response.clone());
                }
                return response;
            } catch {
                return await caches.match(request)
                    || await caches.match(OFFLINE_URL);
            }
        })());
        return;
    }

    event.respondWith(
        caches.match(request).then((cached) => cached || fetch(request))
    );
});
