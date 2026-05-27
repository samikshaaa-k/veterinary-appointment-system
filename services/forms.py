"""
Services Forms

Forms for service management (admin use).
"""

from django import forms
from .models import Service


class ServiceForm(forms.ModelForm):
    """
    Form for creating and editing services.
    Used by admin for service management.
    """
    
    class Meta:
        model = Service
        fields = ['name', 'category', 'description', 'price', 'duration', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter service name'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter detailed description',
                'rows': 4
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter price',
                'step': '0.01',
                'min': '0'
            }),
            'duration': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Duration in minutes',
                'min': '15'
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

    def clean_price(self):
        """Validate price is positive."""
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise forms.ValidationError('Price cannot be negative.')
        return price

    def clean_duration(self):
        """Validate duration is reasonable."""
        duration = self.cleaned_data.get('duration')
        if duration is not None:
            if duration < 15:
                raise forms.ValidationError('Duration must be at least 15 minutes.')
            if duration > 480:  # 8 hours
                raise forms.ValidationError('Duration cannot exceed 8 hours.')
        return duration
