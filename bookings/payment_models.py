"""
Payment Models for Fur GroomMed

Demo payment system for tracking transactions.
"""

from django.db import models
from django.contrib.auth.models import User
from .models import Booking


class Payment(models.Model):
    """
    Payment Model for tracking booking payments.
    
    This is a demo payment system that simulates payment processing.
    """
    
    PAYMENT_METHOD_CHOICES = [
        ('CARD', 'Credit/Debit Card'),
        ('UPI', 'UPI'),
        ('NETBANKING', 'Net Banking'),
        ('WALLET', 'Digital Wallet'),
        ('CASH', 'Cash on Arrival'),
    ]
    
    PAYMENT_STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('PROCESSING', 'Processing'),
        ('COMPLETED', 'Completed'),
        ('FAILED', 'Failed'),
        ('REFUNDED', 'Refunded'),
    ]
    
    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name='payment',
        help_text='Associated booking'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='payments',
        help_text='User who made the payment'
    )
    transaction_id = models.CharField(
        max_length=100,
        unique=True,
        help_text='Unique transaction ID'
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text='Payment amount'
    )
    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES,
        default='CARD',
        help_text='Payment method used'
    )
    status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS_CHOICES,
        default='PENDING',
        help_text='Payment status'
    )
    card_last_four = models.CharField(
        max_length=4,
        blank=True,
        help_text='Last 4 digits of card (for demo)'
    )
    cardholder_name = models.CharField(
        max_length=100,
        blank=True,
        help_text='Cardholder name'
    )
    payment_date = models.DateTimeField(
        auto_now_add=True,
        help_text='When payment was initiated'
    )
    completed_date = models.DateTimeField(
        null=True,
        blank=True,
        help_text='When payment was completed'
    )
    notes = models.TextField(
        blank=True,
        help_text='Additional payment notes'
    )
    
    class Meta:
        ordering = ['-payment_date']
        verbose_name = 'Payment'
        verbose_name_plural = 'Payments'
        indexes = [
            models.Index(fields=['user', '-payment_date']),
            models.Index(fields=['status', 'payment_date']),
            models.Index(fields=['transaction_id']),
        ]
    
    def __str__(self):
        return f"Payment {self.transaction_id} - {self.booking} - ₹{self.amount}"
    
    def get_status_badge_class(self):
        """Return Bootstrap badge class based on status."""
        badge_classes = {
            'PENDING': 'badge-warning',
            'PROCESSING': 'badge-info',
            'COMPLETED': 'badge-success',
            'FAILED': 'badge-danger',
            'REFUNDED': 'badge-secondary',
        }
        return badge_classes.get(self.status, 'badge-secondary')
    
    def is_successful(self):
        """Check if payment was successful."""
        return self.status == 'COMPLETED'
    
    def masked_card_number(self):
        """Return masked card number for display."""
        if self.card_last_four:
            return f"**** **** **** {self.card_last_four}"
        return "N/A"
