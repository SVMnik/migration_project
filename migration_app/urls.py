from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('authors/', views.authors_list, name='authors_list'),
    path('create-author/', views.create_author_async_view, name='create_author'),
]