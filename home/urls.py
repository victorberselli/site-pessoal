from . import views
from django.urls import path

app_name = 'home'

urlpatterns = [
    path('', views.home, name='index'),
    path('offline/', views.offline, name='offline'),
    path('service-worker.js', views.service_worker, name='service_worker'),
]   