"""
Pets App Configuration

This app handles pet profile management including:
- Add new pets
- Edit pet information
- Delete pets
- View pet list
"""

from django.apps import AppConfig


class PetsConfig(AppConfig):
    name = 'pets'
    verbose_name = 'Pet Management'
