"""
Services Models

Service model representing grooming and veterinary services.
"""

from django.db import models


class Service(models.Model):
    """
    Service Model
    
    Attributes:
        name: Service name (e.g., "Full Grooming", "Vaccination")
        category: Type of service (Grooming or Veterinary)
        description: Detailed description of the service
        price: Service cost
        duration: Estimated duration in minutes
        is_active: Whether the service is currently available
        created_at: When the service was added
        updated_at: When the service was last modified
    """
    
    CATEGORY_CHOICES = [
        ('GROOMING', 'Grooming'),
        ('VETERINARY', 'Veterinary'),
    ]
    
    name = models.CharField(
        max_length=200,
        help_text='Service name'
    )
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='GROOMING',
        help_text='Type of service'
    )
    description = models.TextField(
        help_text='Detailed description of the service'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text='Service cost'
    )
    duration = models.PositiveIntegerField(
        default=60,
        help_text='Estimated duration in minutes'
    )
    image = models.ImageField(
        upload_to='service_images/',
        blank=True,
        null=True,
        help_text='Service image'
    )
    is_active = models.BooleanField(
        default=True,
        help_text='Whether the service is currently available'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['category', 'name']
        verbose_name = 'Service'
        verbose_name_plural = 'Services'

    def __str__(self):
        return f"{self.name} ({self.get_category_display()}) - ₹{self.price}"
    
    def formatted_price(self):
        """Return formatted price with currency symbol."""
        return f"₹{self.price:.2f}"
    
    def formatted_duration(self):
        """Return formatted duration."""
        hours = self.duration // 60
        minutes = self.duration % 60
        if hours > 0:
            return f"{hours}h {minutes}m" if minutes > 0 else f"{hours}h"
        return f"{minutes}m"
