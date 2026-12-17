import os

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from blog.models import Article


class HomePageTests(TestCase):
    def test_homepage_renders_and_links_to_blog(self):
        response = self.client.get(reverse('home:index'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Victor A. Berselli')
        self.assertContains(response, reverse('blog:index'))

    def test_service_worker_has_root_scope(self):
        response = self.client.get(reverse('home:service_worker'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Service-Worker-Allowed'], '/')

    def test_offline_page_renders(self):
        response = self.client.get(reverse('home:offline'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Sem conexão')

    def test_homepage_shows_recent_published_article(self):
        article = Article.objects.create(
            title='Notícia na página inicial',
            slug='noticia-na-home',
            excerpt='Resumo.',
            content='Conteúdo.',
            is_published=True,
            published_at=timezone.now(),
        )

        response = self.client.get(reverse('home:index'))

        self.assertContains(response, article.title)


class CareerTimelineTests(TestCase):
    def test_homepage_shows_timeline_in_reverse_order(self):
        response = self.client.get(reverse('home:index'))
        html = response.content.decode()

        self.assertContains(response, 'id="trajetoria"')
        companies = [
            'Prefeitura de Cuiabá',
            'EMAL – Empresa de Mineração Aripuanã LTDA.',
            'Grupo Delta Energia',
            'Hprint Reprografia e Automação',
        ]
        positions = [html.index(company) for company in companies]
        self.assertEqual(positions, sorted(positions))

    def test_current_job_is_marked(self):
        response = self.client.get(reverse('home:index'))

        self.assertContains(response, 'nov/2026 – atual')
        self.assertContains(response, 'out/2024 – nov/2026')
        self.assertContains(response, 'Atual')

    def test_period_and_duration_labels(self):
        from datetime import date

        from . import content

        items = content.timeline(today=date(2026, 12, 17))
        delta = next(i for i in items if i['company'] == 'Grupo Delta Energia')

        self.assertEqual(delta['period'], 'fev/2021 – out/2023')
        self.assertEqual(delta['duration'], '2 anos e 7 meses')
        self.assertEqual(content.career_years(today=date(2026, 12, 17)), 15)


class StaticExportTests(TestCase):
    def test_export_prefixes_links_and_skips_admin_assets(self):
        import tempfile
        from pathlib import Path

        from django.core.management import call_command

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'site'
            call_command('export_static', base='/repo/', saida=str(out), stdout=open(os.devnull, 'w'))

            home = (out / 'index.html').read_text(encoding='utf-8')
            self.assertIn('href="/repo/blog/"', home)
            self.assertIn('/repo/static/css/tailwind.css', home)
            self.assertIn("'/repo/offline/'", (out / 'service-worker.js').read_text(encoding='utf-8'))
            self.assertTrue((out / '.nojekyll').exists())
            self.assertFalse((out / 'static' / 'admin').exists())


class HeroCarouselTests(TestCase):
    def test_hero_shows_photo_carousel_instead_of_stats(self):
        from django.contrib.staticfiles import finders

        from . import content

        response = self.client.get(reverse('home:index'))

        self.assertContains(response, 'data-carousel-track')
        self.assertContains(response, 'aria-roledescription="slide"', count=len(content.PHOTOS))
        self.assertNotContains(response, 'Anos de carreira')
        self.assertNotContains(response, 'Sou Victor Alexandre Berselli.')
        for photo in content.PHOTOS:
            self.assertIsNotNone(finders.find(photo['file']), photo['file'])


class AssetVersionTests(TestCase):
    def test_css_and_service_worker_cache_share_content_version(self):
        from .assets import asset_version

        version = asset_version()
        page = self.client.get(reverse('home:index'))
        worker = self.client.get(reverse('home:service_worker'))

        self.assertContains(page, f'css/tailwind.css?v={version}')
        self.assertContains(page, f'home/carousel.js?v={version}')
        self.assertContains(worker, f"victor-site-{version}")
        self.assertContains(worker, f'css/tailwind.css?v={version}')
