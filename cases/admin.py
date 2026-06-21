"""
Cases admin for Cybercrime Management System
"""
from django.contrib import admin
from .models import Case


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    """Admin configuration for Case model"""
    
    list_display = ['case_number', 'title', 'priority', 'status', 'assigned_officer', 'created_at']
    list_filter = ['status', 'priority', 'created_at']
    search_fields = ['case_number', 'title', 'description']
    readonly_fields = ['case_number', 'created_at', 'updated_at']
    filter_horizontal = ['complaints']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('case_number', 'title', 'description', 'priority', 'status')
        }),
        ('Relationships', {
            'fields': ('complaints', 'assigned_officer', 'created_by')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'closed_at')
        }),
    )