"""
Complaints models for Cybercrime Management System
"""
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import uuid


class Complaint(models.Model):
    """Model ya malalamiko ya cybercrime"""
    
    STATUS_CHOICES = (
        ('pending', 'Pending Review'),
        ('reviewing', 'Under Review'),
        ('investigating', 'Investigating'),
        ('resolved', 'Resolved'),
        ('rejected', 'Rejected'),
    )
    
    CATEGORY_CHOICES = (
        ('fraud', 'Online Fraud'),
        ('hacking', 'Hacking'),
        ('cyberbullying', 'Cyberbullying'),
        ('identity_theft', 'Identity Theft'),
        ('scam', 'Scam'),
        ('phishing', 'Phishing'),
        ('malware', 'Malware Attack'),
        ('cyberstalking', 'Cyberstalking'),
        ('other', 'Other'),
    )
    
    # Basic fields
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='complaints')
    tracking_id = models.CharField(max_length=20, unique=True, editable=False)
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Location details
    location = models.CharField(max_length=200, blank=True, null=True)
    date_occurred = models.DateField(blank=True, null=True)
    
    # Additional info
    evidence_files = models.IntegerField(default=0)
    is_anonymous = models.BooleanField(default=False)
    is_verified = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    resolved_at = models.DateTimeField(blank=True, null=True)
    
    def save(self, *args, **kwargs):
        if not self.tracking_id:
            # Generate unique tracking ID: CC-YYYY-XXXXX
            year = timezone.now().year
            unique_id = uuid.uuid4().hex[:8].upper()
            self.tracking_id = f"CC-{year}-{unique_id}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.tracking_id} - {self.title}"
    
    class Meta:
        ordering = ['-created_at']
        db_table = 'complaints_complaint'