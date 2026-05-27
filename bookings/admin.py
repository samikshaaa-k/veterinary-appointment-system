"""
Bookings Admin Configuration

Admin interface for managing bookings.
"""

from django.contrib import admin
from .models import Booking
from .payment_models import Payment


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    """
    Admin configuration for Booking model.
    """
    list_display = [
        'id', 'user', 'pet', 'service', 'appointment_date', 
        'appointment_time', 'status', 'created_at'
    ]
    list_filter = ['status', 'appointment_date', 'service__category', 'created_at']
    search_fields = [
        'user__username', 'user__email', 'user__first_name', 'user__last_name',
        'pet__name', 'service__name'
    ]
    list_editable = ['status']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-appointment_date', '-appointment_time']
    date_hierarchy = 'appointment_date'
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('user', 'pet', 'service', 'preferred_staff')
        }),
        ('Appointment Details', {
            'fields': ('appointment_date', 'appointment_time', 'status')
        }),
        ('Recurring Schedule', {
            'fields': ('recurring_frequency', 'parent_booking'),
            'classes': ('collapse',)
        }),
        ('Notes', {
            'fields': ('notes', 'admin_notes'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        """Optimize queryset with select_related."""
        return super().get_queryset(request).select_related('user', 'pet', 'service')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    """
    Admin configuration for Payment model.
    """
    list_display = [
        'transaction_id', 'user', 'booking', 'amount', 
        'payment_method', 'status', 'payment_date'
    ]
    list_filter = ['status', 'payment_method', 'payment_date']
    search_fields = [
        'transaction_id', 'user__username', 'user__email',
        'cardholder_name', 'booking__id'
    ]
    readonly_fields = ['payment_date', 'completed_date', 'transaction_id']
    ordering = ['-payment_date']
    date_hierarchy = 'payment_date'
    
    fieldsets = (
        ('Payment Information', {
            'fields': ('transaction_id', 'user', 'booking', 'amount')
        }),
        ('Payment Details', {
            'fields': ('payment_method', 'status', 'cardholder_name', 'card_last_four')
        }),
        ('Timestamps', {
            'fields': ('payment_date', 'completed_date')
        }),
        ('Notes', {
            'fields': ('notes',),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        """Optimize queryset with select_related."""
        return super().get_queryset(request).select_related('user', 'booking', 'booking__service')
