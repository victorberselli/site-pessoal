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
