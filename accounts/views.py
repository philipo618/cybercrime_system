"""
Accounts views for Cybercrime Management System
"""
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import RegisterForm, LoginForm, UserUpdateForm, ProfileUpdateForm
from .models import Profile, ActivityLog
from accounts.decorators import not_authenticated


# ==========================================
# HELPER FUNCTION: GET CLIENT IP
# ==========================================

def get_client_ip(request):
    """Get client IP address"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


# ==========================================
# REGISTER VIEW
# ==========================================

@not_authenticated
def register(request):
    """View ya kusajili mtumiaji mpya"""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            
            # Log activity
            ActivityLog.objects.create(
                user=user,
                action='login',
                description=f'User registered and logged in: {user.username}',
                ip_address=get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')[:200]
            )
            
            messages.success(request, f'✅ Account created successfully! Welcome {user.username}!')
            return redirect('dashboard:home')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'❌ {field}: {error}')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


# ==========================================
# LOGIN VIEW
# ==========================================

@not_authenticated
def login_view(request):
    """View ya kuingia kwenye mfumo"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            
            # Log activity
            ActivityLog.objects.create(
                user=user,
                action='login',
                description=f'User logged in: {user.username}',
                ip_address=get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')[:200]
            )
            
            messages.success(request, f'👋 Welcome back, {user.username}!')
            return redirect('dashboard:home')
        else:
            messages.error(request, '❌ Invalid username or password. Please try again.')

    return render(request, 'accounts/login.html')


# ==========================================
# LOGOUT VIEW
# ==========================================

@login_required
def logout_view(request):
    """View ya kutoka kwenye mfumo"""
    username = request.user.username
    
    # Log activity
    ActivityLog.objects.create(
        user=request.user,
        action='logout',
        description=f'User logged out: {username}',
        ip_address=get_client_ip(request),
        user_agent=request.META.get('HTTP_USER_AGENT', '')[:200]
    )
    
    logout(request)
    messages.info(request, '👋 You have been logged out successfully.')
    return redirect('core:home')


# ==========================================
# PROFILE VIEW
# ==========================================

@login_required
def profile(request):
    """View ya kuona profile ya mtumiaji"""
    user = request.user
    profile = user.profile

    context = {
        'user': user,
        'profile': profile,
    }
    return render(request, 'accounts/profile.html', context)


# ==========================================
# EDIT PROFILE VIEW
# ==========================================

@login_required
def edit_profile(request):
    """View ya kubadilisha profile"""
    user = request.user
    profile = user.profile

    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            
            # Log activity
            ActivityLog.objects.create(
                user=user,
                action='profile_update',
                description=f'User updated profile: {user.username}',
                ip_address=get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')[:200]
            )
            
            messages.success(request, '✅ Your profile has been updated successfully!')
            return redirect('accounts:profile')
        else:
            for field, errors in user_form.errors.items():
                for error in errors:
                    messages.error(request, f'❌ {field}: {error}')
            for field, errors in profile_form.errors.items():
                for error in errors:
                    messages.error(request, f'❌ {field}: {error}')
    else:
        user_form = UserUpdateForm(instance=user)
        profile_form = ProfileUpdateForm(instance=profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }
    return render(request, 'accounts/edit_profile.html', context)


# ==========================================
# DELETE ACCOUNT VIEW
# ==========================================

@login_required
def delete_account(request):
    """View ya kufuta account"""
    if request.method == 'POST':
        user = request.user
        username = user.username
        
        # Log activity before deletion
        ActivityLog.objects.create(
            user=user,
            action='logout',
            description=f'Account deleted: {username}',
            ip_address=get_client_ip(request),
            user_agent=request.META.get('HTTP_USER_AGENT', '')[:200]
        )
        
        user.delete()
        messages.success(request, f'✅ Account "{username}" has been deleted successfully.')
        return redirect('core:home')

    return render(request, 'accounts/delete_account.html')