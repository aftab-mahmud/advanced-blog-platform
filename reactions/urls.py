from django.urls import path
from . import views

urlpatterns = [
    path('<slug:slug>/<str:type>/', views.react_post, name='react_post'),
]