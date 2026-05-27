"""
Services App Configuration

This app handles service management including:
- Grooming services
- Veterinary services
- Service pricing
"""

from django.apps import AppConfig


class ServicesConfig(AppConfig):
    name = 'services'
    verbose_name = 'Services Management'
