{% load static %}const CACHE_NAME = 'victor-site-{{ asset_version }}';
const OFFLINE_URL = '{% url "home:offline" %}';
const ADMIN_PREFIX = '{% url "home:index" %}admin/';
const APP_SHELL = [
    '{% url "home:index" %}',
    '{% url "blog:index" %}',
    OFFLINE_URL,
    '{% static "css/tailwind.css" %}?v={{ asset_version }}',
    '{% static "home/manifest.webmanifest" %}',
    '{% static "home/icon.svg" %}',
    '{% static "home/logo.png" %}',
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
