"""
Staff Models for Fur GroomMed

Models for managing veterinarians, groomers, and other staff members.
"""

from django.db import models


class Staff(models.Model):
    """
    Staff Model for veterinarians, groomers, and other team members.
    """
    
    ROLE_CHOICES = [
        ('VETERINARIAN', 'Veterinarian'),
        ('GROOMER', 'Professional Groomer'),
        ('ASSISTANT', 'Veterinary Assistant'),
        ('RECEPTIONIST', 'Receptionist'),
    ]
    
    SPECIALIZATION_CHOICES = [
        ('GENERAL', 'General Care'),
        ('SURGERY', 'Surgery'),
        ('DENTAL', 'Dental Care'),
        ('EXOTIC', 'Exotic Pets'),
        ('GROOMING_BASIC', 'Basic Grooming'),
        ('GROOMING_ADVANCED', 'Advanced Grooming & Styling'),
        ('GROOMING_BREED', 'Breed-Specific Grooming'),
    ]
    
    # Basic Information
    first_name = models.CharField(
        max_length=100,
        help_text='First name'
    )
    last_name = models.CharField(
        max_length=100,
        help_text='Last name'
    )
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        help_text='Staff role/position'
    )
    specialization = models.CharField(
        max_length=30,
        choices=SPECIALIZATION_CHOICES,
        default='GENERAL',
        help_text='Area of specialization'
    )
    
    # Professional Details
    qualification = models.CharField(
        max_length=200,
        help_text='Educational qualification (e.g., DVM, Certified Groomer)'
    )
    experience_years = models.PositiveIntegerField(
        default=0,
        help_text='Years of experience'
    )
    license_number = models.CharField(
        max_length=100,
        blank=True,
        help_text='Professional license number (if applicable)'
    )
    
    # Contact & Bio
    email = models.EmailField(
        blank=True,
        help_text='Professional email address'
    )
    phone = models.CharField(
        max_length=20,
        blank=True,
        help_text='Contact phone number'
    )
    bio = models.TextField(
        help_text='Professional biography'
    )
    
    # Profile Image
    photo = models.ImageField(
        upload_to='staff_photos/',
        blank=True,
        null=True,
        help_text='Staff member photo'
    )
    
    # Availability
    is_active = models.BooleanField(
        default=True,
        help_text='Currently working/available'
    )
    services = models.ManyToManyField(
        'Service',
        related_name='staff_members',
        blank=True,
        help_text='Services this staff member can provide'
    )
    
    # Metadata
    joined_date = models.DateField(
        help_text='Date joined the team'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['role', 'last_name', 'first_name']
        verbose_name = 'Staff Member'
        verbose_name_plural = 'Staff Members'
        indexes = [
            models.Index(fields=['role', 'is_active']),
            models.Index(fields=['specialization']),
        ]
    
    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}" if self.role == 'VETERINARIAN' else f"{self.first_name} {self.last_name}"
    
    def get_full_name(self):
        """Return full name with title."""
        if self.role == 'VETERINARIAN':
            return f"Dr. {self.first_name} {self.last_name}"
        return f"{self.first_name} {self.last_name}"
    
    def get_display_role(self):
        """Return formatted role."""
        return self.get_role_display()
