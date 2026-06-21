"""
Cases views for Cybercrime Management System
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Case
from .forms import CaseForm, CaseStatusForm
from complaints.models import Complaint
from django.utils import timezone
from accounts.decorators import officer_required, admin_required


# ==========================================
# CASE LIST - All authenticated users
# ==========================================

@login_required
def case_list(request):
    """View ya kuona cases zote"""
    cases = Case.objects.all().order_by('-created_at')

    context = {
        'cases': cases,
        'total_cases': cases.count(),
        'open_cases': Case.objects.filter(status='open').count(),
        'investigating_cases': Case.objects.filter(status='investigating').count(),
        'closed_cases': Case.objects.filter(status='closed').count(),
    }
    return render(request, 'cases/case_list.html', context)


# ==========================================
# CASE CREATE - OFFICERS AND ADMIN ONLY!
# ==========================================

@officer_required
def case_create(request):
    """View ya kuunda kesi mpya - OFFICERS AND ADMIN ONLY!"""
    if request.method == 'POST':
        form = CaseForm(request.POST)
        if form.is_valid():
            case = form.save(commit=False)
            case.created_by = request.user
            case.save()
            form.save_m2m()
            messages.success(request, f'✅ Case "{case.title}" created successfully! Case Number: {case.case_number}')
            return redirect('cases:detail', pk=case.pk)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'❌ {field}: {error}')
    else:
        form = CaseForm()

    context = {'form': form, 'title': 'Create New Case'}
    return render(request, 'cases/case_create.html', context)


# ==========================================
# CASE DETAIL - All authenticated users
# ==========================================

@login_required
def case_detail(request, pk):
    """View ya kuona kesi moja"""
    case = get_object_or_404(Case, pk=pk)
    context = {
        'case': case,
        'complaints': case.complaints.all(),
        'can_edit': request.user == case.created_by or request.user.is_superuser,
    }
    return render(request, 'cases/case_detail.html', context)


# ==========================================
# CASE UPDATE - Only Owner or Admin
# ==========================================

@login_required
def case_update(request, pk):
    """View ya kubadilisha kesi"""
    case = get_object_or_404(Case, pk=pk)

    if request.user != case.created_by and not request.user.is_superuser:
        messages.error(request, '❌ You do not have permission to edit this case.')
        return redirect('cases:detail', pk=case.pk)

    if request.method == 'POST':
        form = CaseForm(request.POST, instance=case)
        if form.is_valid():
            form.save()
            messages.success(request, f'✅ Case "{case.title}" updated successfully!')
            return redirect('cases:detail', pk=case.pk)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'❌ {field}: {error}')
    else:
        form = CaseForm(instance=case)

    context = {'form': form, 'case': case, 'title': 'Edit Case'}
    return render(request, 'cases/case_update.html', context)


# ==========================================
# CASE DELETE - Only Owner or Admin
# ==========================================

@login_required
def case_delete(request, pk):
    """View ya kufuta kesi"""
    case = get_object_or_404(Case, pk=pk)

    if request.user != case.created_by and not request.user.is_superuser:
        messages.error(request, '❌ You do not have permission to delete this case.')
        return redirect('cases:detail', pk=case.pk)

    if request.method == 'POST':
        case_number = case.case_number
        case.delete()
        messages.success(request, f'✅ Case "{case_number}" deleted successfully!')
        return redirect('cases:list')

    context = {'case': case}
    return render(request, 'cases/case_delete.html', context)


# ==========================================
# CASE STATUS UPDATE - OFFICERS AND ADMIN ONLY!
# ==========================================

@officer_required
def case_status_update(request, pk):
    """View ya kubadilisha status ya kesi - OFFICERS AND ADMIN ONLY!"""
    case = get_object_or_404(Case, pk=pk)

    if request.method == 'POST':
        form = CaseStatusForm(request.POST, instance=case)
        if form.is_valid():
            case = form.save(commit=False)
            if case.status == 'closed':
                case.closed_at = timezone.now()
            else:
                case.closed_at = None
            case.save()
            messages.success(request, f'✅ Case status updated to "{case.get_status_display()}"!')
            return redirect('cases:detail', pk=case.pk)
    else:
        form = CaseStatusForm(instance=case)

    context = {'form': form, 'case': case}
    return render(request, 'cases/case_status_update.html', context)


# ==========================================
# CASE ASSIGN OFFICER - ADMIN ONLY!
# ==========================================

@admin_required
def case_assign(request, pk):
    """View ya kumgawia afisa kesi - ADMIN ONLY!"""
    case = get_object_or_404(Case, pk=pk)

    if request.method == 'POST':
        officer_id = request.POST.get('assigned_officer')
        from django.contrib.auth.models import User
        officer = User.objects.get(id=officer_id) if officer_id else None
        case.assigned_officer = officer
        case.save()
        messages.success(request, f'✅ Officer "{officer.username if officer else 'None'}" assigned to case!')
        return redirect('cases:detail', pk=case.pk)

    from django.contrib.auth.models import User
    from accounts.models import Profile
    officer_users = Profile.objects.filter(role__in=['officer', 'admin']).values_list('user_id', flat=True)
    officers = User.objects.filter(id__in=officer_users)

    context = {'case': case, 'officers': officers}
    return render(request, 'cases/case_assign.html', context)