from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('author/new/', views.author_create, name='author_create'),
    path('category/new/', views.category_create, name='category_create'),
    path('post/new/', views.post_create, name='post_create'),
    path('search/', views.post_search, name='post_search'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
]