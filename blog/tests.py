from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Article


class ArticleViewTests(TestCase):
    def setUp(self):
        self.article = Article.objects.create(
            title='Notícia de teste',
            slug='noticia-de-teste',
            category='Notícias',
            excerpt='Resumo da notícia.',
            content='Conteúdo completo.',
            is_published=True,
            published_at=timezone.now(),
        )

    def test_published_article_appears_in_list_and_detail(self):
        response = self.client.get(reverse('blog:index'))

        self.assertContains(response, self.article.title)
        detail = self.client.get(self.article.get_absolute_url())
        self.assertContains(detail, self.article.content)

    def test_draft_and_scheduled_articles_are_not_public(self):
        draft = Article.objects.create(
            title='Rascunho',
            slug='rascunho',
            excerpt='Ainda não publicado.',
            content='Conteúdo de rascunho.',
        )
        scheduled = Article.objects.create(
            title='Publicação futura',
            slug='publicacao-futura',
            excerpt='Será publicado depois.',
            content='Conteúdo futuro.',
            is_published=True,
            published_at=timezone.now() + timedelta(days=1),
        )

        response = self.client.get(reverse('blog:index'))

        self.assertContains(response, self.article.title)
        self.assertNotContains(response, draft.title)
        self.assertNotContains(response, scheduled.title)
        self.assertEqual(
            self.client.get(draft.get_absolute_url()).status_code,
            404,
        )
        self.assertEqual(
            self.client.get(scheduled.get_absolute_url()).status_code,
            404,
        )

    def test_publishing_without_date_sets_publication_time(self):
        article = Article.objects.create(
            title='Publicação sem data',
            slug='publicacao-sem-data',
            excerpt='Resumo.',
            content='Conteúdo.',
            is_published=True,
        )

        self.assertIsNotNone(article.published_at)

    def test_search_filters_public_articles(self):
        response = self.client.get(
            reverse('blog:index'),
            {'q': 'Notícia'},
        )

        self.assertContains(response, self.article.title)
        self.assertEqual(response.context['articles'].paginator.count, 1)
