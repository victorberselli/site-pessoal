from django.http import HttpResponse
from django.shortcuts import render
from django.template.loader import render_to_string
from django.utils import timezone

from blog.models import Article


def home(request):
    return render(
        request,
        'home/index.html',
        {
            'articles': Article.objects.filter(
                is_published=True,
                published_at__lte=timezone.now(),
            )[:3],
        },
    )


def offline(request):
    return render(request, 'home/offline.html')


def service_worker(request):
    return HttpResponse(
        render_to_string('home/service-worker.js'),
        content_type='application/javascript',
        headers={
            'Cache-Control': 'no-cache',
            'Service-Worker-Allowed': '/',
        },
    )