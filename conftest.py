"""
Pytest configuration and shared fixtures for Fur GroomMed tests.
"""

import pytest
from django.contrib.auth.models import User
from pets.models import Pet
from services.models import Service
from bookings.models import Booking
from datetime import date, timedelta


@pytest.fixture
def user(db):
    """Create a test user."""
    return User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='testpass123',
        first_name='Test',
        last_name='User'
    )


@pytest.fixture
def admin_user(db):
    """Create an admin user."""
    return User.objects.create_superuser(
        username='admin',
        email='admin@example.com',
        password='adminpass123'
    )


@pytest.fixture
def pet(db, user):
    """Create a test pet."""
    return Pet.objects.create(
        owner=user,
        name='Buddy',
        species='DOG',
        breed='Golden Retriever',
        age=3,
        weight=30.5
    )


@pytest.fixture
def service(db):
    """Create a test service."""
    return Service.objects.create(
        name='Basic Grooming',
        category='GROOMING',
        description='Basic grooming service',
        price=50.00,
        duration=60,
        is_active=True
    )


@pytest.fixture
def booking(db, user, pet, service):
    """Create a test booking."""
    tomorrow = date.today() + timedelta(days=2)
    return Booking.objects.create(
        user=user,
        pet=pet,
        service=service,
        appointment_date=tomorrow,
        appointment_time='10:00',
        status='PENDING'
    )
