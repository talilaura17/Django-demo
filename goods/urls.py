from django.urls import path
from . import views

urlpatterns = [
    path("index/", views.index, name='index'),
    path("goods/", views.index, name='index'),
]