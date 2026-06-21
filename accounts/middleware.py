"""
Accounts middleware for Activity Logging
"""
from django.utils import timezone
from .models import ActivityLog


class ActivityLogMiddleware:
    """Middleware ya kurekodi shughuli za watumiaji"""
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Process request
        response = self.get_response(request)
        
        # Log activity after response
        if request.user.is_authenticated:
            self.log_activity(request)
        
        return response
    
    def log_activity(self, request):
        """Rekodi activity ya user"""
        # Skip for static files, admin, etc.
        path = request.path
        if path.startswith('/static/') or path.startswith('/media/'):
            return
        
        # Map paths to actions
        action_map = {
            '/complaints/create/': 'complaint_submit',
            '/complaints/update/': 'complaint_update',
            '/complaints/delete/': 'complaint_delete',
            '/complaints/status/': 'complaint_status',
            '/cases/create/': 'case_create',
            '/cases/update/': 'case_update',
            '/cases/delete/': 'case_delete',
            '/cases/status/': 'case_status',
            '/cases/assign/': 'case_assign',
            '/officers/create/': 'officer_create',
            '/officers/update/': 'officer_update',
            '/officers/delete/': 'officer_delete',
            '/evidence/upload/': 'evidence_upload',
            '/evidence/delete/': 'evidence_delete',
            '/accounts/profile/edit/': 'profile_update',
            '/accounts/logout/': 'logout',
            '/accounts/login/': 'login',
        }
        
        action = None
        for key, value in action_map.items():
            if key in path:
                action = value
                break
        
        if not action:
            return
        
        # Get description
        description = ""
        if 'complaint' in action:
            description = f"User performed {action.replace('_', ' ')}"
        elif 'case' in action:
            description = f"User performed {action.replace('_', ' ')}"
        elif 'officer' in action:
            description = f"User performed {action.replace('_', ' ')}"
        else:
            description = f"User performed {action.replace('_', ' ')}"
        
        # Create activity log
        ActivityLog.objects.create(
            user=request.user,
            action=action,
            description=description,
            ip_address=self.get_client_ip(request),
            user_agent=request.META.get('HTTP_USER_AGENT', '')[:200]
        )
    
    def get_client_ip(self, request):
        """Get client IP address"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip