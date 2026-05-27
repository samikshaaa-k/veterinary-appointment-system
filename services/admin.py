"""
Services Admin Configuration

Admin interface for managing services.
"""

from django.contrib import admin
from .models import Service
from .staff_models import Staff


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    """
    Admin configuration for Service model.
    """
    list_display = ['name', 'category', 'price', 'duration', 'is_active', 'created_at']
    list_filter = ['category', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    list_editable = ['is_active']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['category', 'name']
    
    fieldsets = (
        ('Service Information', {
            'fields': ('name', 'category', 'description', 'image')
        }),
        ('Pricing & Duration', {
            'fields': ('price', 'duration')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    """
    Admin configuration for Staff model.
    """
    list_display = [
        'get_full_name', 'role', 'specialization', 
        'experience_years', 'is_active', 'joined_date'
    ]
    list_filter = ['role', 'specialization', 'is_active']
    search_fields = ['first_name', 'last_name', 'email', 'qualification']
    filter_horizontal = ['services']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['role', 'last_name']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'photo')
        }),
        ('Professional Details', {
            'fields': ('role', 'specialization', 'qualification', 'experience_years', 'license_number')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone')
        }),
        ('Biography', {
            'fields': ('bio',)
        }),
        ('Services & Availability', {
            'fields': ('services', 'is_active', 'joined_date')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
