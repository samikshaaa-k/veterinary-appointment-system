"""
Pets Models

Pet model representing a pet profile.
Each pet belongs to a user (owner).
"""

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator
from django.utils import timezone


class Pet(models.Model):
    """
    Pet Model
    
    Attributes:
        owner: ForeignKey to User - the pet's owner
        name: Pet's name
        breed: Pet's breed (e.g., Golden Retriever, Persian Cat)
        species: Type of pet (Dog, Cat, Bird, etc.)
        age: Pet's age in years
        weight: Pet's weight in kg (optional)
        notes: Additional notes about the pet (optional)
        created_at: When the pet profile was created
        updated_at: When the pet profile was last updated
    """
    
    SPECIES_CHOICES = [
        ('DOG', 'Dog'),
        ('CAT', 'Cat'),
        ('BIRD', 'Bird'),
        ('RABBIT', 'Rabbit'),
        ('HAMSTER', 'Hamster'),
        ('FISH', 'Fish'),
        ('OTHER', 'Other'),
    ]
    
    owner = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='pets',
        help_text='The owner of this pet'
    )
    name = models.CharField(
        max_length=100,
        help_text='Pet name'
    )
    species = models.CharField(
        max_length=20,
        choices=SPECIES_CHOICES,
        default='DOG',
        help_text='Type of pet'
    )
    breed = models.CharField(
        max_length=100,
        help_text='Pet breed'
    )
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(30)],
        help_text='Pet age in years (0-30)'
    )
    weight = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text='Pet weight in kg (optional)'
    )
    notes = models.TextField(
        blank=True,
        help_text='Additional notes about the pet'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Pet'
        verbose_name_plural = 'Pets'
        indexes = [
            models.Index(fields=['owner', '-created_at']),
            models.Index(fields=['species']),
        ]

    def __str__(self):
        return f"{self.name} ({self.get_species_display()}) - {self.owner.username}"


class MedicalRecord(models.Model):
    """
    Medical/Grooming history record for a pet.
    Automatically created when a booking is completed, or manually by admin.
    Provides a care timeline per pet.
    """

    RECORD_TYPE_CHOICES = [
        ('CHECKUP', 'General Checkup'),
        ('VACCINATION', 'Vaccination'),
        ('GROOMING', 'Grooming Session'),
        ('SURGERY', 'Surgery'),
        ('DENTAL', 'Dental Care'),
        ('MEDICATION', 'Medication'),
        ('OTHER', 'Other'),
    ]

    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='medical_records',
        help_text='Pet this record belongs to'
    )
    booking = models.ForeignKey(
        'bookings.Booking',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='medical_records',
        help_text='Related booking (if auto-generated)'
    )
    record_type = models.CharField(
        max_length=20,
        choices=RECORD_TYPE_CHOICES,
        help_text='Type of medical/grooming record'
    )
    title = models.CharField(
        max_length=200,
        help_text='Brief title of the record'
    )
    description = models.TextField(
        blank=True,
        help_text='Detailed description of the visit/procedure'
    )
    vet_notes = models.TextField(
        blank=True,
        help_text='Notes from the veterinarian or groomer (staff only)'
    )
    date = models.DateField(
        default=timezone.now,
        help_text='Date of the visit/procedure'
    )
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_records',
        help_text='Staff member who created this record'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date', '-created_at']
        verbose_name = 'Medical Record'
        verbose_name_plural = 'Medical Records'
        indexes = [
            models.Index(fields=['pet', '-date']),
            models.Index(fields=['record_type']),
        ]

    def __str__(self):
        return f"{self.pet.name} - {self.get_record_type_display()} - {self.date}"

    def get_icon_class(self):
        """Return Font Awesome icon class based on record type."""
        icons = {
            'CHECKUP': 'fa-stethoscope',
            'VACCINATION': 'fa-syringe',
            'GROOMING': 'fa-cut',
            'SURGERY': 'fa-procedures',
            'DENTAL': 'fa-tooth',
            'MEDICATION': 'fa-pills',
            'OTHER': 'fa-notes-medical',
        }
        return icons.get(self.record_type, 'fa-notes-medical')

    def get_badge_class(self):
        """Return Bootstrap badge class based on record type."""
        badges = {
            'CHECKUP': 'badge-info',
            'VACCINATION': 'badge-success',
            'GROOMING': 'badge-primary',
            'SURGERY': 'badge-danger',
            'DENTAL': 'badge-warning',
            'MEDICATION': 'badge-secondary',
            'OTHER': 'badge-dark',
        }
        return badges.get(self.record_type, 'badge-secondary')
