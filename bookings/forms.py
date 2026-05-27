"""
Bookings Forms

Forms for booking management with double-booking prevention.
"""

from django import forms
from django.core.exceptions import ValidationError
from datetime import date

from .models import Booking
from pets.models import Pet
from services.models import Service
from services.staff_models import Staff


class BookingForm(forms.ModelForm):
    """
    Form for creating new bookings.
    Filters pets to show only user's pets.
    Filters services to show only active services.
    """
    
    class Meta:
        model = Booking
        fields = ['pet', 'service', 'preferred_staff', 'appointment_date', 'appointment_time', 'recurring_frequency', 'notes']
        widgets = {
            'pet': forms.Select(attrs={
                'class': 'form-control'
            }),
            'service': forms.Select(attrs={
                'class': 'form-control'
            }),
            'preferred_staff': forms.Select(attrs={
                'class': 'form-control'
            }),
            'appointment_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'appointment_time': forms.Select(attrs={
                'class': 'form-control'
            }),
            'recurring_frequency': forms.Select(attrs={
                'class': 'form-control'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Any special requests or notes for your appointment',
                'rows': 3
            }),
        }

    def __init__(self, *args, **kwargs):
        """
        Initialize the form.
        Filter pets to show only user's pets.
        Filter services to show only active services.
        """
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        if self.user:
            # Filter pets to show only user's pets
            self.fields['pet'].queryset = Pet.objects.filter(owner=self.user)
        
        # Filter services to show only active services
        self.fields['service'].queryset = Service.objects.filter(is_active=True)
        
        # Show all active staff (vets + groomers) by default
        self.fields['preferred_staff'].queryset = Staff.objects.filter(
            is_active=True,
            role__in=['VETERINARIAN', 'GROOMER']
        )
        self.fields['preferred_staff'].required = False
        self.fields['preferred_staff'].empty_label = '-- No preference --'
        self.fields['preferred_staff'].label = 'Preferred Doctor / Groomer'
        
        # Set minimum date to today
        self.fields['appointment_date'].widget.attrs['min'] = date.today().isoformat()

    def clean_appointment_date(self):
        """Validate appointment date is not in the past."""
        appointment_date = self.cleaned_data.get('appointment_date')
        if appointment_date and appointment_date < date.today():
            raise ValidationError('Appointment date cannot be in the past.')
        return appointment_date

    def clean(self):
        """
        Validate the form.
        Check for double booking.
        """
        cleaned_data = super().clean()
        appointment_date = cleaned_data.get('appointment_date')
        appointment_time = cleaned_data.get('appointment_time')
        service = cleaned_data.get('service')
        
        if appointment_date and appointment_time and service:
            # Check for existing booking at the same date/time/service
            existing = Booking.objects.filter(
                appointment_date=appointment_date,
                appointment_time=appointment_time,
                service=service
            ).exclude(status='CANCELLED')
            
            if self.instance.pk:
                existing = existing.exclude(pk=self.instance.pk)
            
            if existing.exists():
                raise ValidationError(
                    'This time slot is already booked for this service. '
                    'Please select a different date or time.'
                )
        
        return cleaned_data


class AdminBookingStatusForm(forms.ModelForm):
    """
    Form for admin to update booking status.
    """
    
    class Meta:
        model = Booking
        fields = ['status', 'admin_notes']
        widgets = {
            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
            'admin_notes': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Internal notes (not visible to customer)',
                'rows': 3
            }),
        }
