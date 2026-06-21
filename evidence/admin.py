"""
Evidence admin for Cybercrime Management System
"""
from django.contrib import admin
from .models import Evidence


@admin.register(Evidence)
class EvidenceAdmin(admin.ModelAdmin):
    """Admin configuration for Evidence model"""
    
    list_display = ['title', 'file_type', 'uploaded_by', 'complaint', 'case', 'uploaded_at']
    list_filter = ['file_type', 'is_verified', 'uploaded_at']
    search_fields = ['title', 'description']
    readonly_fields = ['uploaded_at', 'updated_at', 'file_size']
    
    fieldsets = (
        ('Evidence Information', {
            'fields': ('title', 'description', 'file_type', 'file')
        }),
        ('Relationships', {
            'fields': ('complaint', 'case', 'uploaded_by')
        }),
        ('Verification', {
            'fields': ('is_verified', 'verified_by')
        }),
        ('Metadata', {
            'fields': ('file_size', 'uploaded_at', 'updated_at')
        }),
    )