from django.urls import path
from . import views

urlpatterns = [
    # This is the only path you need for real-time news
    path('', views.news_home, name='news_feed'),
]