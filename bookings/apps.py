"""
Bookings App Configuration

This app handles appointment booking including:
- Create appointments
- View booking history
- Track booking status
- Double booking prevention
"""

from django.apps import AppConfig


class BookingsConfig(AppConfig):
    name = 'bookings'
    verbose_name = 'Appointment Bookings'
