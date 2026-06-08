from django.urls import path
from . import views

urlpatterns = [
    path('add/<slug:slug>/', views.add_comment, name='add_comment'),
    path('reply/<int:comment_id>/', views.reply_comment, name='reply_comment'),
]