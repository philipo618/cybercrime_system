"""
Evidence models for Cybercrime Management System
"""
from django.db import models
from django.contrib.auth.models import User
from complaints.models import Complaint
from cases.models import Case
import os


class Evidence(models.Model):
    """Model ya ushahidi wa digital"""
    
    TYPE_CHOICES = (
        ('image', 'Image'),
        ('video', 'Video'),
        ('audio', 'Audio'),
        ('document', 'Document'),
        ('screenshot', 'Screenshot'),
        ('link', 'Link'),
        ('other', 'Other'),
    )
    
    # Relationships
    complaint = models.ForeignKey(
        Complaint, 
        on_delete=models.CASCADE, 
        related_name='evidence_items',
        null=True,
        blank=True
    )
    case = models.ForeignKey(
        Case, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='evidence_items'
    )
    uploaded_by = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='uploaded_evidence'
    )
    
    # Basic fields
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    file = models.FileField(upload_to='evidence/%Y/%m/%d/')
    file_size = models.IntegerField(default=0)  # Size in bytes
    
    # Metadata
    is_verified = models.BooleanField(default=False)
    verified_by = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='verified_evidence'
    )
    
    # Timestamps
    uploaded_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.title} - {self.file_type}"
    
    def get_file_extension(self):
        name, ext = os.path.splitext(self.file.name)
        return ext.lower()
    
    def get_file_size_display(self):
        if self.file_size < 1024:
            return f"{self.file_size} B"
        elif self.file_size < 1024 * 1024:
            return f"{self.file_size / 1024:.1f} KB"
        elif self.file_size < 1024 * 1024 * 1024:
            return f"{self.file_size / (1024 * 1024):.1f} MB"
        else:
            return f"{self.file_size / (1024 * 1024 * 1024):.1f} GB"
    
    def get_file_icon(self):
        icons = {
            'image': 'fa-image',
            'video': 'fa-video',
            'audio': 'fa-music',
            'document': 'fa-file-pdf',
            'screenshot': 'fa-camera',
            'link': 'fa-link',
            'other': 'fa-file'
        }
        return icons.get(self.file_type, 'fa-file')
    
    def get_file_color(self):
        colors = {
            'image': '#6c5ce7',
            'video': '#0984e3',
            'audio': '#00b894',
            'document': '#e17055',
            'screenshot': '#fdcb6e',
            'link': '#00cec9',
            'other': '#636e72'
        }
        return colors.get(self.file_type, '#636e72')
    
    class Meta:
        ordering = ['-uploaded_at']
        db_table = 'evidence_evidence'