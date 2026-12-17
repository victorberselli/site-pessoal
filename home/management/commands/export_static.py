"""Gera uma cópia estática do site para hospedagem no GitHub Pages.

Uso:
    python manage.py export_static --base /site-pessoal/ --saida dist

As páginas são renderizadas pelas próprias views do Django, com todos os
links prefixados por --base (o caminho em que o site será servido).
Recursos que dependem do servidor (painel /admin/, busca e paginação do blog)
não existem na versão estática.
"""

import shutil
from pathlib import Path

from django.contrib.staticfiles import finders
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.test import Client, override_settings
from django.urls import get_script_prefix, set_script_prefix
from django.utils import timezone

from blog.models import Article


class Command(BaseCommand):
    help = 'Exporta o site como arquivos estáticos (GitHub Pages).'

    def add_arguments(self, parser):
        parser.add_argument(
            '--base', default='/site-pessoal/',
            help='Caminho onde o site será publicado (padrão: /site-pessoal/).',
        )
        parser.add_argument(
            '--saida', default='dist',
            help='Pasta de destino; é recriada a cada execução (padrão: dist).',
        )
        parser.add_argument(
            '--sem-artigos', action='store_true',
            help='Exporta sem os artigos do blog cadastrados no banco.',
        )

    def handle(self, *args, **options):
        base = '/' + options['base'].strip('/') + '/'
        base = '/' if base == '//' else base
        output = Path(options['saida']).resolve()
        if output == Path.cwd().resolve() or output in Path.cwd().resolve().parents:
            raise CommandError('Escolha uma pasta de saída dedicada.')

        if output.exists():
            shutil.rmtree(output)
        output.mkdir(parents=True)

        with override_settings(
            FORCE_SCRIPT_NAME=base.rstrip('/') or None,
            STATIC_URL=f'{base}static/',
            ALLOWED_HOSTS=['testserver'],
        ), transaction.atomic():
            if options['sem_artigos']:
                Article.objects.all().delete()
            previous_prefix = get_script_prefix()
            try:
                self._export_pages(output, base)
            finally:
                set_script_prefix(previous_prefix)
            transaction.set_rollback(True)

        self._copy_static(output / 'static')
        (output / '.nojekyll').write_text('', encoding='utf-8')
        self.stdout.write(self.style.SUCCESS(f'Site exportado em {output} (base {base}).'))

    def _export_pages(self, output, base):
        articles = Article.objects.filter(
            is_published=True, published_at__lte=timezone.now(),
        )
        if articles.count() > 6:
            self.stderr.write(
                'Aviso: há mais de 6 artigos; a paginação do blog não funciona '
                'no site estático e só a primeira página será exportada.'
            )

        paths = ['/', '/offline/', '/blog/', '/blog/exemplo/', '/service-worker.js']
        paths += [f'/blog/{slug}/' for slug in articles.values_list('slug', flat=True)]

        client = Client()
        for path in paths:
            set_script_prefix(base)
            response = client.get(path)
            if response.status_code != 200:
                raise CommandError(f'{path} respondeu {response.status_code}.')
            target = output / path.lstrip('/')
            if path.endswith('/'):
                target = target / 'index.html'
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(response.content)
            self.stdout.write(f'  {path}')

    def _copy_static(self, destination):
        for finder in finders.get_finders():
            for relative, storage in finder.list(['admin', 'src']):
                target = destination / relative
                if target.exists():
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                with storage.open(relative) as source, open(target, 'wb') as dest:
                    shutil.copyfileobj(source, dest)
