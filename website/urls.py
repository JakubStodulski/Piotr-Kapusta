from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('o-mnie/', views.about, name='about'),
    path('uslugi/', views.services, name='services'),
    path('galeria/', views.gallery, name='gallery'),
    path('blog/', views.blog, name='blog'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('kontakt/', views.contact, name='contact'),
]
