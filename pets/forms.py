"""
Pets Forms

Forms for pet profile management.
"""

from django import forms
from .models import Pet, MedicalRecord


class PetForm(forms.ModelForm):
    """
    Form for creating and editing pet profiles.
    Uses Bootstrap styling for form fields.
    """
    
    class Meta:
        model = Pet
        fields = ['name', 'species', 'breed', 'age', 'weight', 'notes']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter pet name'
            }),
            'species': forms.Select(attrs={
                'class': 'form-control'
            }),
            'breed': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter breed (e.g., Golden Retriever)'
            }),
            'age': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter age in years',
                'min': '0'
            }),
            'weight': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter weight in kg (optional)',
                'step': '0.01'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Any special notes about your pet (allergies, preferences, etc.)',
                'rows': 3
            }),
        }

    def clean_age(self):
        """Validate pet age."""
        age = self.cleaned_data.get('age')
        if age is not None and age > 30:
            raise forms.ValidationError('Please enter a valid age (0-30 years).')
        return age

    def clean_name(self):
        """Validate pet name."""
        name = self.cleaned_data.get('name')
        if len(name) < 2:
            raise forms.ValidationError('Pet name must be at least 2 characters.')
        return name


class MedicalRecordForm(forms.ModelForm):
    """
    Form for adding medical/grooming history records to a pet.
    Used by admin/staff to manually add records.
    """

    class Meta:
        model = MedicalRecord
        fields = ['record_type', 'title', 'description', 'vet_notes', 'date']
        widgets = {
            'record_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Annual vaccination, Full grooming session'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Details of the visit or procedure',
                'rows': 3
            }),
            'vet_notes': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Internal staff notes (not visible to pet owner)',
                'rows': 3
            }),
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
