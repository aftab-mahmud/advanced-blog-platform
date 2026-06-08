from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
    path('create/', views.create_post, name='create_post'),
    path('search/', views.search, name='search'),
    path('trending/', views.trending_posts, name='trending'),
    path('tags/', views.trending_tags, name='tags'),
    path('top/', views.top_posts, name='top_posts'),
]