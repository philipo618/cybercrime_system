"""
Complaints admin for Cybercrime Management System
"""
from django.contrib import admin
from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    """Admin configuration for Complaint model"""
    
    list_display = ['tracking_id', 'title', 'category', 'status', 'user', 'created_at']
    list_filter = ['status', 'category', 'is_anonymous', 'is_verified']
    search_fields = ['tracking_id', 'title', 'description', 'user__username']
    readonly_fields = ['tracking_id', 'created_at', 'updated_at']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('tracking_id', 'title', 'description', 'category', 'status')
        }),
        ('User Information', {
            'fields': ('user', 'is_anonymous', 'is_verified')
        }),
        ('Location & Date', {
            'fields': ('location', 'date_occurred')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'resolved_at')
        }),
    )