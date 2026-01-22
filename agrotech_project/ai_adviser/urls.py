from django.urls import path
from . import views

urlpatterns = [
    path('', views.advise, name='ai_adviser'),
]
