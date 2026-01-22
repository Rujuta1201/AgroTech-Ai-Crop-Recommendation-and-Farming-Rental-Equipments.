from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Dashboard (The landing page after login)
    # This is the root URL ''
    path('', include('dashboard.urls')),

    # Main Modules
    path('soil-cam/', include('soil_cam.urls')),
    path('ai-adviser/', include('ai_adviser.urls')),
    path('store/', include('store.urls')),
    path('news/', include('news.urls')),
    path('saved/', include('saved.urls')),
    path('services/', include('services.urls')),

    # Authentication App
    # This includes the 'login/', 'register/', and 'logout/' paths
    path('auth/', include('login_app.urls')),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)