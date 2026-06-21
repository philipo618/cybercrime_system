"""
Officers admin for Cybercrime Management System
"""
from django.contrib import admin
from .models import Officer


@admin.register(Officer)
class OfficerAdmin(admin.ModelAdmin):
    """Admin configuration for Officer model"""
    
    list_display = ['badge_number', 'user', 'rank', 'department', 'is_active', 'cases_handled', 'cases_resolved']
    list_filter = ['rank', 'is_active', 'department', 'joined_at']
    search_fields = ['badge_number', 'user__username', 'department']
    readonly_fields = ['joined_at', 'updated_at']
    
    fieldsets = (
        ('Officer Information', {
            'fields': ('user', 'badge_number', 'rank', 'department', 'division')
        }),
        ('Contact & Experience', {
            'fields': ('phone_number', 'experience_years')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Statistics', {
            'fields': ('cases_handled', 'cases_resolved')
        }),
        ('Timestamps', {
            'fields': ('joined_at', 'updated_at')
        }),
    )