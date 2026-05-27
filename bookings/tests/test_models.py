"""
Tests for Booking model.
"""

import pytest
from django.core.exceptions import ValidationError
from datetime import date, timedelta
from bookings.models import Booking


@pytest.mark.django_db
class TestBookingModel:
    """Test cases for the Booking model."""
    
    def test_booking_creation(self, booking):
        """Test that a booking can be created successfully."""
        assert booking.id is not None
        assert booking.status == 'PENDING'
        assert str(booking.pet.name) in str(booking)
    
    def test_booking_str_representation(self, booking):
        """Test the string representation of a booking."""
        expected = f"{booking.user.username} - {booking.pet.name} - {booking.service.name} on {booking.appointment_date}"
        assert str(booking) == expected
    
    def test_appointment_date_in_past_validation(self, user, pet, service):
        """Test that bookings cannot be created for past dates."""
        yesterday = date.today() - timedelta(days=1)
        booking = Booking(
            user=user,
            pet=pet,
            service=service,
            appointment_date=yesterday,
            appointment_time='10:00'
        )
        with pytest.raises(ValidationError):
            booking.full_clean()
    
    def test_booking_status_badge_class(self, booking):
        """Test status badge class method."""
        booking.status = 'PENDING'
        assert booking.get_status_badge_class() == 'badge-warning'
        
        booking.status = 'APPROVED'
        assert booking.get_status_badge_class() == 'badge-success'
        
        booking.status = 'COMPLETED'
        assert booking.get_status_badge_class() == 'badge-info'
        
        booking.status = 'CANCELLED'
        assert booking.get_status_badge_class() == 'badge-danger'
    
    def test_can_be_cancelled(self, booking):
        """Test can_be_cancelled method."""
        booking.status = 'PENDING'
        assert booking.can_be_cancelled() is True
        
        booking.status = 'APPROVED'
        assert booking.can_be_cancelled() is True
        
        booking.status = 'COMPLETED'
        assert booking.can_be_cancelled() is False
        
        booking.status = 'CANCELLED'
        assert booking.can_be_cancelled() is False
    
    def test_formatted_time(self, booking):
        """Test formatted_time method."""
        booking.appointment_time = '09:00'
        assert booking.formatted_time() == '9:00 AM'
        
        booking.appointment_time = '13:00'
        assert booking.formatted_time() == '1:00 PM'
    
    def test_double_booking_prevention(self, user, pet, service):
        """Test that double bookings are prevented."""
        tomorrow = date.today() + timedelta(days=2)
        
        # Create first booking
        Booking.objects.create(
            user=user,
            pet=pet,
            service=service,
            appointment_date=tomorrow,
            appointment_time='10:00',
            status='APPROVED'
        )
        
        # Try to create second booking at same time
        duplicate_booking = Booking(
            user=user,
            pet=pet,
            service=service,
            appointment_date=tomorrow,
            appointment_time='10:00'
        )
        
        with pytest.raises(ValidationError):
            duplicate_booking.full_clean()
    
    def test_minimum_lead_time_validation(self, user, pet, service):
        """Test that bookings require minimum 24-hour lead time."""
        # Try to book for today (less than 24 hours)
        today = date.today()
        booking = Booking(
            user=user,
            pet=pet,
            service=service,
            appointment_date=today,
            appointment_time='23:59'
        )
        
        with pytest.raises(ValidationError):
            booking.full_clean()
