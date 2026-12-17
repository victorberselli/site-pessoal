"""Versão dos arquivos estáticos, para invalidar caches quando eles mudam.

A versão é um hash do conteúdo dos arquivos principais (CSS, JS, ícones).
Ela entra como ?v=<versão> nas URLs e no nome do cache do service worker,
assim navegadores e o service worker nunca servem um CSS/JS desatualizado.
"""

import hashlib
from functools import lru_cache

from django.conf import settings
from django.contrib.staticfiles import finders

VERSIONED_FILES = (
    'css/tailwind.css',
    'home/carousel.js',
    'home/register-service-worker.js',
    'home/manifest.webmanifest',
    'home/icon.svg',
    'home/logo.png',
)


def _compute():
    digest = hashlib.sha256()
    for name in VERSIONED_FILES:
        path = finders.find(name)
        digest.update(name.encode())
        if path:
            with open(path, 'rb') as file:
                digest.update(file.read())
    return digest.hexdigest()[:10]


_cached = lru_cache(maxsize=1)(_compute)


def asset_version():
    # Em desenvolvimento os arquivos mudam o tempo todo: recalcula sempre.
    return _compute() if settings.DEBUG else _cached()
