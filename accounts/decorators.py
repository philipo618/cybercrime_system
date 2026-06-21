"""
Accounts decorators for role-based access control
"""
from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps


def role_required(roles=[]):
    """
    Decorator ya kuangalia kama user ana role inayoruhusiwa
    
    Usage:
    @role_required(['admin', 'officer'])
    def my_view(request):
        ...
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                messages.warning(request, 'Please login to access this page.')
                return redirect('accounts:login')
            
            # Get user role
            user_role = 'citizen'
            if hasattr(request.user, 'profile'):
                user_role = request.user.profile.role
            
            # Superuser bypass (can do everything)
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)
            
            # Check if user role is allowed
            if user_role not in roles:
                messages.error(request, f'❌ Access denied. This page requires role: {", ".join(roles)}. Your role: {user_role}.')
                return redirect('dashboard:home')
            
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def citizen_required(view_func):
    """
    Decorator ya kuangalia kama user ni Citizen
    Citizen can only view and submit complaints
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, 'Please login to access this page.')
            return redirect('accounts:login')
        
        user_role = 'citizen'
        if hasattr(request.user, 'profile'):
            user_role = request.user.profile.role
        
        if request.user.is_superuser:
            return view_func(request, *args, **kwargs)
        
        if user_role != 'citizen':
            messages.error(request, '❌ This page is for Citizens only.')
            return redirect('dashboard:home')
        
        return view_func(request, *args, **kwargs)
    return wrapper


def officer_required(view_func):
    """
    Decorator ya kuangalia kama user ni Officer au Admin
    Officer can: Update complaint status, create cases, upload evidence
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, 'Please login to access this page.')
            return redirect('accounts:login')
        
        user_role = 'citizen'
        if hasattr(request.user, 'profile'):
            user_role = request.user.profile.role
        
        if request.user.is_superuser:
            return view_func(request, *args, **kwargs)
        
        if user_role not in ['officer', 'admin']:
            messages.error(request, '❌ This page is for Officers and Administrators only.')
            return redirect('dashboard:home')
        
        return view_func(request, *args, **kwargs)
    return wrapper


def admin_required(view_func):
    """
    Decorator ya kuangalia kama user ni Admin
    Admin can: Manage everything (users, officers, cases, complaints, evidence)
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, 'Please login to access this page.')
            return redirect('accounts:login')
        
        user_role = 'citizen'
        if hasattr(request.user, 'profile'):
            user_role = request.user.profile.role
        
        if request.user.is_superuser:
            return view_func(request, *args, **kwargs)
        
        if user_role != 'admin':
            messages.error(request, '❌ This page is for Administrators only.')
            return redirect('dashboard:home')
        
        return view_func(request, *args, **kwargs)
    return wrapper


def auditor_required(view_func):
    """
    Decorator ya kuangalia kama user ni Auditor
    Auditor can: View everything but cannot modify anything
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, 'Please login to access this page.')
            return redirect('accounts:login')
        
        user_role = 'citizen'
        if hasattr(request.user, 'profile'):
            user_role = request.user.profile.role
        
        if request.user.is_superuser:
            return view_func(request, *args, **kwargs)
        
        if user_role != 'auditor':
            messages.error(request, '❌ This page is for Auditors only.')
            return redirect('dashboard:home')
        
        return view_func(request, *args, **kwargs)
    return wrapper


def officer_or_auditor_required(view_func):
    """
    Decorator ya kuangalia kama user ni Officer, Admin, au Auditor
    Used for pages that require access to case/evidence management
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, 'Please login to access this page.')
            return redirect('accounts:login')
        
        user_role = 'citizen'
        if hasattr(request.user, 'profile'):
            user_role = request.user.profile.role
        
        if request.user.is_superuser:
            return view_func(request, *args, **kwargs)
        
        if user_role not in ['officer', 'admin', 'auditor']:
            messages.error(request, '❌ This page is for Officers, Administrators, and Auditors only.')
            return redirect('dashboard:home')
        
        return view_func(request, *args, **kwargs)
    return wrapper


def multiple_roles_required(allowed_roles):
    """
    Decorator ya kuangalia kama user ana role katika list iliyotolewa
    
    Usage:
    @multiple_roles_required(['admin', 'officer'])
    def my_view(request):
        ...
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                messages.warning(request, 'Please login to access this page.')
                return redirect('accounts:login')
            
            user_role = 'citizen'
            if hasattr(request.user, 'profile'):
                user_role = request.user.profile.role
            
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)
            
            if user_role not in allowed_roles:
                role_names = {
                    'citizen': 'Citizen',
                    'officer': 'Police Officer',
                    'admin': 'Administrator',
                    'auditor': 'Auditor'
                }
                allowed_names = [role_names.get(r, r) for r in allowed_roles]
                messages.error(request, f'❌ Access denied. Required roles: {", ".join(allowed_names)}.')
                return redirect('dashboard:home')
            
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def not_authenticated(view_func):
    """
    Decorator ya kuzuia authenticated users from accessing login/register pages
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.info(request, 'You are already logged in.')
            return redirect('dashboard:home')
        return view_func(request, *args, **kwargs)
    return wrapper