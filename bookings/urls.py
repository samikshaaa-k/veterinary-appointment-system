"""
Bookings URL Configuration

URL patterns for booking management:
- /bookings/create/ - Create new booking
- /bookings/ - User's booking history
- /bookings/<pk>/ - Booking detail
- /bookings/<pk>/cancel/ - Cancel booking
- /bookings/admin/ - Admin booking list
- /bookings/admin/<pk>/ - Admin booking detail
"""

from django.urls import path
from . import views
from . import payment_views

app_name = 'bookings'

urlpatterns = [
    # User views
    path('create/', views.booking_create_view, name='booking_create'),
    path('success/<int:pk>/', views.booking_success_view, name='booking_success'),
    path('', views.booking_list_view, name='booking_list'),
    path('<int:pk>/', views.booking_detail_view, name='booking_detail'),
    path('<int:pk>/cancel/', views.booking_cancel_view, name='booking_cancel'),
    
    # Admin views
    path('admin/', views.admin_booking_list_view, name='admin_booking_list'),
    path('admin/<int:pk>/', views.admin_booking_detail_view, name='admin_booking_detail'),
    path('admin/<int:pk>/approve/', views.admin_booking_approve_view, name='admin_booking_approve'),
    path('admin/<int:pk>/complete/', views.admin_booking_complete_view, name='admin_booking_complete'),
    path('admin/<int:pk>/cancel/', views.admin_booking_cancel_view, name='admin_booking_cancel'),
    
    # AJAX endpoint
    path('check-availability/', views.check_availability, name='check_availability'),
    
    # Payment views
    path('<int:booking_id>/payment/', payment_views.payment_page_view, name='payment_page'),
    path('<int:booking_id>/payment/success/', payment_views.payment_success_view, name='payment_success'),
    path('payments/', payment_views.payment_history_view, name='payment_history'),
]
