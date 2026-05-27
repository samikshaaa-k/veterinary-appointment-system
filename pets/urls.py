"""
Pets URL Configuration

URL patterns for pet management:
- /pets/
- /pets/add/
- /pets/<pk>/
- /pets/<pk>/edit/
- /pets/<pk>/delete/
"""

from django.urls import path
from . import views

app_name = 'pets'

urlpatterns = [
    path('', views.pet_list_view, name='pet_list'),
    path('add/', views.pet_add_view, name='pet_add'),
    path('<int:pk>/', views.pet_detail_view, name='pet_detail'),
    path('<int:pk>/edit/', views.pet_edit_view, name='pet_edit'),
    path('<int:pk>/delete/', views.pet_delete_view, name='pet_delete'),
    path('<int:pk>/add-record/', views.add_medical_record_view, name='add_medical_record'),
]
