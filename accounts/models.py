"""
Accounts models for Cybercrime Management System
"""
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# ==========================================
# PROFILE MODEL
# ==========================================

class Profile(models.Model):
    """Profile ya mtumiaji - Ina extend User model"""
    
    ROLE_CHOICES = (
        ('citizen', 'Citizen'),
        ('officer', 'Police Officer'),
        ('admin', 'Administrator'),
        ('auditor', 'Auditor'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='citizen')
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    badge_number = models.CharField(max_length=20, blank=True, null=True)
    department = models.CharField(max_length=100, blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.role}"
    
    class Meta:
        db_table = 'accounts_profile'


# ==========================================
# SIGNAL: UNDA PROFILE AUTOMATICALLY
# ==========================================

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Unda profile automatically when user is created"""
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Save profile automatically when user is saved"""
    instance.profile.save()

    """
Accounts models for Cybercrime Management System
"""
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    ROLE_CHOICES = (
        ('citizen', 'Citizen'),
        ('officer', 'Police Officer'),
        ('admin', 'Administrator'),
        ('auditor', 'Auditor'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='citizen')
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    badge_number = models.CharField(max_length=20, blank=True, null=True)
    department = models.CharField(max_length=100, blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.role}"

    class Meta:
        db_table = 'accounts_profile'


# ==========================================
# ACTIVITY LOG MODEL - FOR RECENT ACTIVITIES
# ==========================================

class ActivityLog(models.Model):
    """Model ya kurekodi shughuli zote za watumiaji"""
    
    ACTION_CHOICES = (
        ('login', 'User Login'),
        ('logout', 'User Logout'),
        ('complaint_submit', 'Submitted Complaint'),
        ('complaint_update', 'Updated Complaint'),
        ('complaint_status', 'Changed Complaint Status'),
        ('complaint_delete', 'Deleted Complaint'),
        ('case_create', 'Created Case'),
        ('case_update', 'Updated Case'),
        ('case_status', 'Changed Case Status'),
        ('case_assign', 'Assigned Officer to Case'),
        ('case_delete', 'Deleted Case'),
        ('officer_create', 'Added Officer'),
        ('officer_update', 'Updated Officer'),
        ('officer_delete', 'Deleted Officer'),
        ('evidence_upload', 'Uploaded Evidence'),
        ('evidence_delete', 'Deleted Evidence'),
        ('profile_update', 'Updated Profile'),
        ('password_change', 'Changed Password'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    action = models.CharField(max_length=50, choices=ACTION_CHOICES)
    description = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.get_action_display()} - {self.created_at}"
    
    class Meta:
        ordering = ['-created_at']
        db_table = 'accounts_activity_log'


"""
Accounts models for Cybercrime Management System
"""
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# ==========================================
# PROFILE MODEL
# ==========================================

class Profile(models.Model):
    """Profile ya mtumiaji - Ina extend User model"""

    ROLE_CHOICES = (
        ('citizen', 'Citizen'),
        ('officer', 'Police Officer'),
        ('admin', 'Administrator'),
        ('auditor', 'Auditor'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='citizen')
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    badge_number = models.CharField(max_length=20, blank=True, null=True)
    department = models.CharField(max_length=100, blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.role}"

    class Meta:
        db_table = 'accounts_profile'


# ==========================================
# ACTIVITY LOG MODEL
# ==========================================

class ActivityLog(models.Model):
    """Model ya kurekodi shughuli zote za watumiaji"""
    
    ACTION_CHOICES = (
        ('login', 'User Login'),
        ('logout', 'User Logout'),
        ('complaint_submit', 'Submitted Complaint'),
        ('complaint_update', 'Updated Complaint'),
        ('complaint_status', 'Changed Complaint Status'),
        ('complaint_delete', 'Deleted Complaint'),
        ('case_create', 'Created Case'),
        ('case_update', 'Updated Case'),
        ('case_status', 'Changed Case Status'),
        ('case_assign', 'Assigned Officer to Case'),
        ('case_delete', 'Deleted Case'),
        ('officer_create', 'Added Officer'),
        ('officer_update', 'Updated Officer'),
        ('officer_delete', 'Deleted Officer'),
        ('evidence_upload', 'Uploaded Evidence'),
        ('evidence_delete', 'Deleted Evidence'),
        ('profile_update', 'Updated Profile'),
        ('password_change', 'Changed Password'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    action = models.CharField(max_length=50, choices=ACTION_CHOICES)
    description = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.get_action_display()} - {self.created_at}"
    
    class Meta:
        ordering = ['-created_at']
        db_table = 'accounts_activity_log'


# ==========================================
# SIGNAL: UNDA PROFILE - FIXED!
# ==========================================

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Unda profile automatically when user is created"""
    if created:
        # Use get_or_create to avoid duplicate profile errors
        Profile.objects.get_or_create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Save profile automatically when user is saved"""
    if hasattr(instance, 'profile'):
        instance.profile.save()