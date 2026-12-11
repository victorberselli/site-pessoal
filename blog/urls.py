from . import views
from django.urls import path

app_name = 'blog'

urlpatterns = [
    path('', views.blog, name='index'),
    path('exemplo/', views.exemplo, name='exemplo'),
    path('<slug:slug>/', views.article_detail, name='detail'),
]