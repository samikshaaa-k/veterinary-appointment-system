"""
Accounts Models

Using Django's built-in User model for authentication.
Extended with a UserProfile for additional fields (phone number).
"""

from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.validators import RegexValidator


class UserProfile(models.Model):
    """
    Extended user profile storing additional contact info.
    Auto-created when a new User is registered.
    """
    phone_regex = RegexValidator(
        regex=r'^\+?\d{10,15}$',
        message='Enter a valid phone number (10-15 digits, optional + prefix).'
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile',
    )
    phone = models.CharField(
        max_length=16,
        validators=[phone_regex],
        blank=True,
        help_text='Phone number for SMS notifications (e.g. +919876543210)',
    )

    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'

    def __str__(self):
        return f"{self.user.username}'s Profile"


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """Auto-create a UserProfile when a new User is saved."""
    if created:
        UserProfile.objects.get_or_create(user=instance)
