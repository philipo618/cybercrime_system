"""
Middleware for Cybercrime Management System
"""
from django.utils import timezone
from django.contrib.auth.models import User
from django.http import JsonResponse
import json

class AuditLogMiddleware:
    """Middleware ya kurekodi shughuli zote za mtumiaji"""
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Kabla ya response
        response = self.get_response(request)
        
        # Baada ya response
        if request.user.is_authenticated:
            # Rekodi shughuli
            pass
            
        return response


class ActivityMiddleware:
    """Middleware ya kufuatilia activity ya mtumiaji"""
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response