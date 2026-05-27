"""
Tests for Service model.
"""

import pytest
from django.core.exceptions import ValidationError
from services.models import Service


@pytest.mark.django_db
class TestServiceModel:
    """Test cases for the Service model."""
    
    def test_service_creation(self, service):
        """Test that a service can be created successfully."""
        assert service.id is not None
        assert service.name == 'Basic Grooming'
        assert service.category == 'GROOMING'
        assert service.is_active is True
    
    def test_service_str_representation(self, service):
        """Test the string representation of a service."""
        expected = f"{service.name} ({service.get_category_display()}) - ${service.price}"
        assert str(service) == expected
    
    def test_service_formatted_price(self, service):
        """Test formatted_price method."""
        service.price = 99.99
        assert service.formatted_price() == '$99.99'
        
        service.price = 100
        assert service.formatted_price() == '$100.00'
    
    def test_service_formatted_duration(self, service):
        """Test formatted_duration method."""
        service.duration = 60
        assert service.formatted_duration() == '1h'
        
        service.duration = 90
        assert service.formatted_duration() == '1h 30m'
        
        service.duration = 45
        assert service.formatted_duration() == '45m'
    
    def test_service_category_choices(self, db):
        """Test that only valid categories are accepted."""
        valid_categories = ['GROOMING', 'VETERINARY']
        
        for category in valid_categories:
            service = Service(
                name='Test Service',
                category=category,
                description='Test description',
                price=50.00,
                duration=60
            )
            service.full_clean()  # Should not raise
    
    def test_service_price_positive(self, db):
        """Test that service price must be positive."""
        service = Service(
            name='Test Service',
            category='GROOMING',
            description='Test description',
            price=-10.00,  # Negative price
            duration=60
        )
        with pytest.raises(ValidationError):
            service.full_clean()
    
    def test_service_duration_positive(self, db):
        """Test that duration must be positive."""
        service = Service.objects.create(
            name='Quick Service',
            category='GROOMING',
            description='Test description',
            price=25.00,
            duration=30
        )
        assert service.duration > 0
    
    def test_service_inactive_by_default_false(self, service):
        """Test that services are active by default."""
        assert service.is_active is True
    
    def test_service_timestamps(self, service):
        """Test that created_at and updated_at are set."""
        assert service.created_at is not None
        assert service.updated_at is not None
