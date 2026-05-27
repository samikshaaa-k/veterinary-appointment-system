"""
Pets Admin Configuration

Admin interface for managing pet profiles.
"""

from django.contrib import admin
from .models import Pet, MedicalRecord


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    """
    Admin configuration for Pet model.
    """
    list_display = ['name', 'species', 'breed', 'age', 'owner', 'created_at']
    list_filter = ['species', 'created_at']
    search_fields = ['name', 'breed', 'owner__username', 'owner__email']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Pet Information', {
            'fields': ('name', 'species', 'breed', 'age', 'weight')
        }),
        ('Owner', {
            'fields': ('owner',)
        }),
        ('Additional Details', {
            'fields': ('notes',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    """
    Admin configuration for MedicalRecord model.
    """
    list_display = ['pet', 'record_type', 'title', 'date', 'created_by', 'created_at']
    list_filter = ['record_type', 'date', 'created_at']
    search_fields = ['pet__name', 'title', 'description', 'vet_notes']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-date', '-created_at']
    date_hierarchy = 'date'
    autocomplete_fields = ['pet', 'booking']

    fieldsets = (
        ('Record Information', {
            'fields': ('pet', 'booking', 'record_type', 'title', 'date')
        }),
        ('Details', {
            'fields': ('description', 'vet_notes')
        }),
        ('Metadata', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('pet', 'booking', 'created_by')
