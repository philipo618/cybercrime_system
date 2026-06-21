"""
Officers models for Cybercrime Management System
"""
from django.db import models
from django.contrib.auth.models import User


class Officer(models.Model):
    """Model ya maafisa wa polisi"""
    
    RANK_CHOICES = (
        ('inspector', 'Inspector'),
        ('sergeant', 'Sergeant'),
        ('constable', 'Constable'),
        ('corporal', 'Corporal'),
        ('senior', 'Senior Officer'),
        ('director', 'Director'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='officer')
    badge_number = models.CharField(max_length=20, unique=True)
    rank = models.CharField(max_length=20, choices=RANK_CHOICES, default='constable')
    department = models.CharField(max_length=100)
    division = models.CharField(max_length=100, blank=True, null=True)
    experience_years = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    cases_handled = models.IntegerField(default=0)
    cases_resolved = models.IntegerField(default=0)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    
    # ===== NEW FIELD =====
    profile_picture = models.ImageField(
        upload_to='officers/%Y/%m/%d/',
        blank=True,
        null=True,
        help_text="Upload officer's profile picture"
    )
    # =====================
    
    # Timestamps
    joined_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.rank}"
    
    def get_rank_display(self):
        return dict(self.RANK_CHOICES).get(self.rank, self.rank)
    
    def get_success_rate(self):
        if self.cases_handled > 0:
            return int((self.cases_resolved / self.cases_handled) * 100)
        return 0
    
    def get_profile_picture_url(self):
        """Returns the profile picture URL or None"""
        if self.profile_picture and hasattr(self.profile_picture, 'url'):
            return self.profile_picture.url
        return None
    
    class Meta:
        db_table = 'officers_officer'