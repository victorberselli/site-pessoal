from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Article


def blog(request):
    articles = Article.objects.filter(
        is_published=True,
        published_at__lte=timezone.now(),
    )
    query = request.GET.get('q', '').strip()
    if query:
        articles = articles.filter(
            Q(title__icontains=query)
            | Q(excerpt__icontains=query)
            | Q(content__icontains=query)
            | Q(category__icontains=query)
        )

    page = Paginator(articles, 6).get_page(request.GET.get('page'))
    return render(
        request,
        'blog/index.html',
        {
            'articles': page,
            'query': query,
        },
    )


def exemplo(request):
    return render(request, 'blog/conteudo.html')


def article_detail(request, slug):
    article = get_object_or_404(
        Article.objects.filter(
            is_published=True,
            published_at__lte=timezone.now(),
        ),
        slug=slug,
    )
    return render(request, 'blog/detail.html', {'article': article})