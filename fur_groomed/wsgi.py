"""
WSGI config for Fur GroomMed project.

It exposes the WSGI callable as a module-level variable named ``application``.
Used for deployment on platforms like PythonAnywhere and Render.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fur_groomed.settings')

application = get_wsgi_application()
