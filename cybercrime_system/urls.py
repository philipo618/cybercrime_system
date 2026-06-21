"""
URL Configuration for cybercrime_system project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Admin Panel
    path('admin/', admin.site.urls),
    
    # Core App (Homepage, About, Contact)
    path('', include('core.urls')),
    
    # Accounts App (Login, Register, Profile)
    path('accounts/', include('accounts.urls')),
    
    # Complaints App
    path('complaints/', include('complaints.urls')),
    
    # Cases App
    path('cases/', include('cases.urls')),
    
    # Officers App
    path('officers/', include('officers.urls')),
    
    # Evidence App
    path('evidence/', include('evidence.urls')),
    
    # Dashboard App
    path('dashboard/', include('dashboard.urls')),
    
    # API App
    path('api/', include('api.urls')),
]

# Serve static and media files in development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)