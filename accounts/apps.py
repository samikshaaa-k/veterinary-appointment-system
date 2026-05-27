"""
Accounts App Configuration

This app handles user authentication including:
- User registration
- Login/Logout
- User profile management
"""

from django.apps import AppConfig


class AccountsConfig(AppConfig):
    name = 'accounts'
    verbose_name = 'User Accounts'
