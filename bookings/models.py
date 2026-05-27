"""
Bookings Models

Booking model representing appointment bookings.
Includes relationships to User, Pet, and Service.
"""

from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import date, datetime, timedelta

from pets.models import Pet
from services.models import Service
from services.staff_models import Staff


class Booking(models.Model):
    """
    Booking Model
    
    Attributes:
        user: ForeignKey to User - who made the booking
        pet: ForeignKey to Pet - which pet the booking is for
        service: ForeignKey to Service - which service is booked
        appointment_date: Date of the appointment
        appointment_time: Time of the appointment
        status: Booking status (Pending, Approved, Completed, Cancelled)
        notes: Additional notes from the user
        admin_notes: Notes from admin (visible to admin only)
        created_at: When the booking was made
        updated_at: When the booking was last modified
    """
    
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]

    FREQUENCY_CHOICES = [
        ('NONE', 'One-time'),
        ('WEEKLY', 'Weekly'),
        ('BIWEEKLY', 'Every 2 Weeks'),
        ('MONTHLY', 'Monthly'),
    ]
    
    TIME_CHOICES = [
        ('09:00', '9:00 AM'),
        ('09:30', '9:30 AM'),
        ('10:00', '10:00 AM'),
        ('10:30', '10:30 AM'),
        ('11:00', '11:00 AM'),
        ('11:30', '11:30 AM'),
        ('12:00', '12:00 PM'),
        ('12:30', '12:30 PM'),
        ('13:00', '1:00 PM'),
        ('13:30', '1:30 PM'),
        ('14:00', '2:00 PM'),
        ('14:30', '2:30 PM'),
        ('15:00', '3:00 PM'),
        ('15:30', '3:30 PM'),
        ('16:00', '4:00 PM'),
        ('16:30', '4:30 PM'),
        ('17:00', '5:00 PM'),
    ]
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='bookings',
        help_text='User who made the booking'
    )
    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='bookings',
        help_text='Pet for this appointment'
    )
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='bookings',
        help_text='Service booked'
    )
    preferred_staff = models.ForeignKey(
        Staff,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='bookings',
        help_text='Preferred doctor or groomer'
    )
    appointment_date = models.DateField(
        help_text='Date of appointment'
    )
    appointment_time = models.CharField(
        max_length=5,
        choices=TIME_CHOICES,
        help_text='Time of appointment'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING',
        help_text='Booking status'
    )
    notes = models.TextField(
        blank=True,
        help_text='Additional notes from the customer'
    )
    admin_notes = models.TextField(
        blank=True,
        help_text='Internal notes from admin'
    )
    recurring_frequency = models.CharField(
        max_length=10,
        choices=FREQUENCY_CHOICES,
        default='NONE',
        help_text='How often to repeat this appointment'
    )
    parent_booking = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='recurring_children',
        help_text='Original booking in a recurring series'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-appointment_date', '-appointment_time']
        verbose_name = 'Booking'
        verbose_name_plural = 'Bookings'
        constraints = [
            models.UniqueConstraint(
                fields=['appointment_date', 'appointment_time', 'service'],
                name='unique_booking_slot',
                violation_error_message='This time slot is already booked for this service.'
            ),
        ]
        indexes = [
            models.Index(fields=['user', '-appointment_date']),
            models.Index(fields=['status', 'appointment_date']),
            models.Index(fields=['appointment_date', 'appointment_time']),
        ]

    def __str__(self):
        return f"{self.user.username} - {self.pet.name} - {self.service.name} on {self.appointment_date}"

    def clean(self):
        """
        Validate the booking.
        - Appointment date must be in the future with minimum lead time
        - Pet must belong to the user
        - No double booking for same date/time/service
        """
        # Check if appointment date is in the past
        if self.appointment_date and self.appointment_date < date.today():
            raise ValidationError({'appointment_date': 'Appointment date cannot be in the past.'})
        
        # Check minimum lead time (24 hours advance booking)
        if self.appointment_date and self.appointment_time:
            appointment_datetime_str = f"{self.appointment_date} {self.appointment_time}"
            try:
                appointment_datetime = datetime.strptime(appointment_datetime_str, '%Y-%m-%d %H:%M')
                # Make timezone-aware for proper comparison
                if timezone.is_aware(timezone.now()):
                    appointment_datetime = timezone.make_aware(appointment_datetime)
                min_booking_time = timezone.now() + timedelta(hours=24)
                if appointment_datetime < min_booking_time:
                    raise ValidationError(
                        'Appointments must be booked at least 24 hours in advance.'
                    )
            except ValueError:
                pass  # Let other validation handle invalid datetime formats
        
        # Check if pet belongs to the user (only if both are set)
        try:
            if self.pet and self.user and self.pet.owner != self.user:
                raise ValidationError({'pet': 'This pet does not belong to you.'})
        except (AttributeError, ValueError):
            # User might not be assigned yet (happens during form validation)
            pass
        
        # Check for double booking (excluding current booking if editing)
        if self.appointment_date and self.appointment_time and self.service_id:
            existing = Booking.objects.filter(
                appointment_date=self.appointment_date,
                appointment_time=self.appointment_time,
                service_id=self.service_id
            ).exclude(status='CANCELLED')
            
            if self.pk:
                existing = existing.exclude(pk=self.pk)
            
            if existing.exists():
                raise ValidationError(
                    'This time slot is already booked. Please select a different date or time.'
                )

    def save(self, *args, **kwargs):
        """Run validation before saving."""
        self.full_clean()
        super().save(*args, **kwargs)

    def get_status_badge_class(self):
        """Return Bootstrap badge class based on status."""
        badge_classes = {
            'PENDING': 'badge-warning',
            'APPROVED': 'badge-success',
            'COMPLETED': 'badge-info',
            'CANCELLED': 'badge-danger',
        }
        return badge_classes.get(self.status, 'badge-secondary')

    def can_be_cancelled(self):
        """Check if booking can be cancelled."""
        return self.status in ['PENDING', 'APPROVED']

    def is_recurring(self):
        """Check if this booking is part of a recurring series."""
        return self.recurring_frequency != 'NONE'

    def get_next_date(self):
        """Calculate the next appointment date based on recurring frequency."""
        if self.recurring_frequency == 'WEEKLY':
            return self.appointment_date + timedelta(weeks=1)
        elif self.recurring_frequency == 'BIWEEKLY':
            return self.appointment_date + timedelta(weeks=2)
        elif self.recurring_frequency == 'MONTHLY':
            # Roughly 4 weeks
            return self.appointment_date + timedelta(weeks=4)
        return None

    def formatted_time(self):
        """Return formatted time."""
        for time_value, time_display in self.TIME_CHOICES:
            if time_value == self.appointment_time:
                return time_display
        return self.appointment_time
