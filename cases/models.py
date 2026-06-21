"""
Cases models for Cybercrime Management System
"""
from django.db import models
from django.contrib.auth.models import User
from complaints.models import Complaint
import uuid


class Case(models.Model):
    """Model ya kesi za uchunguzi"""
    
    STATUS_CHOICES = (
        ('open', 'Open'),
        ('investigating', 'Investigating'),
        ('pending', 'Pending'),
        ('closed', 'Closed'),
        ('dismissed', 'Dismissed'),
    )
    
    PRIORITY_CHOICES = (
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    )
    
    # Basic fields
    case_number = models.CharField(max_length=20, unique=True, editable=False)
    title = models.CharField(max_length=200)
    description = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    
    # Relationships
    complaints = models.ManyToManyField(Complaint, related_name='cases', blank=True)
    assigned_officer = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='assigned_cases'
    )
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_cases'
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    closed_at = models.DateTimeField(blank=True, null=True)
    
    def save(self, *args, **kwargs):
        if not self.case_number:
            from django.utils import timezone
            year = timezone.now().year
            unique_id = uuid.uuid4().hex[:8].upper()
            self.case_number = f"CS-{year}-{unique_id}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.case_number} - {self.title}"
    
    def get_complaint_count(self):
        return self.complaints.count()
    
    def get_status_color(self):
        colors = {
            'open': 'primary',
            'investigating': 'warning',
            'pending': 'info',
            'closed': 'success',
            'dismissed': 'danger'
        }
        return colors.get(self.status, 'secondary')
    
    class Meta:
        ordering = ['-created_at']
        db_table = 'cases_case'