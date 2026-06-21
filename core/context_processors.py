"""
Context processors for Cybercrime Management System
"""
from django.contrib.auth.models import User
from complaints.models import Complaint
from cases.models import Case

def site_settings(request):
    """Site settings zote"""
    return {
        'SITE_NAME': 'Tanzania Police - Cybercrime Desk',
        'APP_NAME': 'Cybercrime Management System',
        'APP_VERSION': '1.0.0',
    }

def notifications_count(request):
    """Idadi ya notifications kwa mtumiaji"""
    if request.user.is_authenticated:
        # Hapa utahesabu notifications
        return {'notifications_count': 0}
    return {'notifications_count': 0}

def stats_processor(request):
    """Statistics za mfumo"""
    if request.user.is_authenticated:
        context = {
            'total_complaints': Complaint.objects.count(),
            'total_cases': Case.objects.count(),
            'pending_complaints': Complaint.objects.filter(status='pending').count(),
        }
        return context
    return {
        'total_complaints': 0,
        'total_cases': 0,
        'pending_complaints': 0,
    }