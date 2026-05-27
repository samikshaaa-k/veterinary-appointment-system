"""
Services URL Configuration

URL patterns for service management:
- /services/ - Public service listing
- /services/<pk>/ - Service detail
- /services/admin/ - Admin service list
- /services/admin/add/ - Add service
- /services/admin/<pk>/edit/ - Edit service
- /services/admin/<pk>/delete/ - Delete service
"""

from django.urls import path
from . import views

app_name = 'services'

urlpatterns = [
    # Public views
    path('', views.service_list_view, name='service_list'),
    path('<int:pk>/', views.service_detail_view, name='service_detail'),
    path('team/', views.staff_list_view, name='staff_list'),
    path('team/<int:pk>/', views.staff_detail_view, name='staff_detail'),
    
    # AJAX API
    path('api/staff-by-service/', views.staff_by_service_api, name='staff_by_service_api'),

    # Admin views
    path('admin/', views.admin_service_list_view, name='admin_service_list'),
    path('admin/add/', views.admin_service_add_view, name='admin_service_add'),
    path('admin/<int:pk>/edit/', views.admin_service_edit_view, name='admin_service_edit'),
    path('admin/<int:pk>/delete/', views.admin_service_delete_view, name='admin_service_delete'),
    path('admin/<int:pk>/toggle/', views.admin_service_toggle_view, name='admin_service_toggle'),
]
