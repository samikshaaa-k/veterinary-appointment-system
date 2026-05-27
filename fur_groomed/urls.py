"""
Fur GroomMed URL Configuration

Main URL routing for the project.
Includes URLs from all apps: accounts, pets, services, bookings
"""

from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

# Custom admin site configuration
admin.site.site_header = "Fur GroomMed Administration"
admin.site.site_title = "Fur GroomMed Admin Portal"
admin.site.index_title = "Welcome to Fur GroomMed Admin Panel"

urlpatterns = [
    # Django admin
    path('admin/', admin.site.urls),
    
    # Home and static pages
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('about/', TemplateView.as_view(template_name='about.html'), name='about'),
    
    # App URLs
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('pets/', include('pets.urls', namespace='pets')),
    path('services/', include('services.urls', namespace='services')),
    path('bookings/', include('bookings.urls', namespace='bookings')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
