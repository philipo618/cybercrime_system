"""
Officers views for Cybercrime Management System
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Officer
from .forms import OfficerForm
from accounts.decorators import admin_required


# ==========================================
# OFFICER LIST - All authenticated users
# ==========================================

@login_required
def officer_list(request):
    """View ya kuona maafisa wote"""
    officers = Officer.objects.all().order_by('-joined_at')

    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        officers = officers.filter(
            Q(user__username__icontains=search_query) |
            Q(badge_number__icontains=search_query) |
            Q(department__icontains=search_query) |
            Q(rank__icontains=search_query)
        )

    # Status filter
    status_filter = request.GET.get('status', '')
    if status_filter == 'active':
        officers = officers.filter(is_active=True)
    elif status_filter == 'inactive':
        officers = officers.filter(is_active=False)

    # Rank filter
    rank_filter = request.GET.get('rank', '')
    if rank_filter:
        officers = officers.filter(rank=rank_filter)

    # Pagination
    paginator = Paginator(officers, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'officers': page_obj,
        'search_query': search_query,
        'status_filter': status_filter,
        'rank_filter': rank_filter,
        'total_officers': Officer.objects.count(),
        'active_officers': Officer.objects.filter(is_active=True).count(),
        'inactive_officers': Officer.objects.filter(is_active=False).count(),
    }

    return render(request, 'officers/officer_list.html', context)


# ==========================================
# OFFICER CREATE - ADMIN ONLY!
# ==========================================

@admin_required
def officer_create(request):
    """View ya kuongeza afisa mpya - ADMIN ONLY!"""
    if request.method == 'POST':
        form = OfficerForm(request.POST, request.FILES)
        if form.is_valid():
            officer = form.save()
            messages.success(request, f'✅ Officer "{officer.user.username}" added successfully! Badge: {officer.badge_number}')
            return redirect('officers:detail', pk=officer.pk)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'❌ {field}: {error}')
    else:
        form = OfficerForm()

    context = {
        'form': form,
        'title': 'Add New Officer',
    }

    return render(request, 'officers/officer_create.html', context)


# ==========================================
# OFFICER DETAIL - All authenticated users
# ==========================================

@login_required
def officer_detail(request, pk):
    """View ya kuona afisa mmoja"""
    officer = get_object_or_404(Officer, pk=pk)

    context = {
        'officer': officer,
        'success_rate': officer.get_success_rate(),
    }

    return render(request, 'officers/officer_detail.html', context)


# ==========================================
# OFFICER UPDATE - ADMIN ONLY!
# ==========================================

@admin_required
def officer_update(request, pk):
    """View ya kubadilisha afisa - ADMIN ONLY!"""
    officer = get_object_or_404(Officer, pk=pk)

    if request.method == 'POST':
        form = OfficerForm(request.POST, request.FILES, instance=officer)
        if form.is_valid():
            form.save()
            messages.success(request, f'✅ Officer "{officer.user.username}" updated successfully!')
            return redirect('officers:detail', pk=officer.pk)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'❌ {field}: {error}')
    else:
        form = OfficerForm(instance=officer)

    context = {
        'form': form,
        'officer': officer,
        'title': 'Edit Officer',
    }

    return render(request, 'officers/officer_update.html', context)


# ==========================================
# OFFICER DELETE - ADMIN ONLY!
# ==========================================

@admin_required
def officer_delete(request, pk):
    """View ya kufuta afisa - ADMIN ONLY!"""
    officer = get_object_or_404(Officer, pk=pk)

    if request.method == 'POST':
        username = officer.user.username
        officer.user.delete()
        messages.success(request, f'✅ Officer "{username}" deleted successfully!')
        return redirect('officers:list')

    context = {
        'officer': officer,
    }

    return render(request, 'officers/officer_delete.html', context)