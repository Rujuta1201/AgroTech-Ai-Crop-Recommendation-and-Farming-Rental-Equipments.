from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='dashboard_home'),
    path('update-farm/', views.update_farm_size, name='update_farm_size'),
    path('get-weather/', views.get_weather_analysis, name='get_weather'),
]