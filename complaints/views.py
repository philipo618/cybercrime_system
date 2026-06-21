"""
Complaints views for Cybercrime Management System
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Complaint
from .forms import ComplaintForm, ComplaintStatusForm
from accounts.decorators import officer_required


# ==========================================
# COMPLAINT LIST - Everyone can view
# ==========================================

def complaint_list(request):
    """View ya kuona complaints zote - Public"""
    complaints = Complaint.objects.all().order_by('-created_at')

    context = {
        'complaints': complaints,
        'total_complaints': complaints.count(),
        'pending_count': Complaint.objects.filter(status='pending').count(),
        'investigating_count': Complaint.objects.filter(status='investigating').count(),
        'resolved_count': Complaint.objects.filter(status='resolved').count(),
    }
    return render(request, 'complaints/complaint_list.html', context)


# ==========================================
# COMPLAINT CREATE - Citizens, Officers, Admin
# ==========================================

@login_required
def complaint_create(request):
    """View ya kuwasilisha malalamiko mpya"""
    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.user = request.user
            complaint.save()
            messages.success(request, f'✅ Complaint submitted successfully! Tracking ID: {complaint.tracking_id}')
            return redirect('complaints:detail', pk=complaint.pk)
    else:
        form = ComplaintForm()

    return render(request, 'complaints/complaint_create.html', {'form': form})


# ==========================================
# COMPLAINT DETAIL - Everyone can view
# ==========================================

def complaint_detail(request, pk):
    """View ya kuona malalamiko moja"""
    complaint = get_object_or_404(Complaint, pk=pk)
    return render(request, 'complaints/complaint_detail.html', {'complaint': complaint})


# ==========================================
# COMPLAINT UPDATE - Only Owner or Admin
# ==========================================

@login_required
def complaint_update(request, pk):
    """View ya kubadilisha malalamiko"""
    complaint = get_object_or_404(Complaint, pk=pk)

    if request.user != complaint.user and not request.user.is_superuser:
        messages.error(request, '❌ You do not have permission to edit this complaint.')
        return redirect('complaints:detail', pk=complaint.pk)

    if request.method == 'POST':
        form = ComplaintForm(request.POST, instance=complaint)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Complaint updated successfully!')
            return redirect('complaints:detail', pk=complaint.pk)
    else:
        form = ComplaintForm(instance=complaint)

    return render(request, 'complaints/complaint_update.html', {'form': form, 'complaint': complaint})


# ==========================================
# COMPLAINT DELETE - Only Owner or Admin
# ==========================================

@login_required
def complaint_delete(request, pk):
    """View ya kufuta malalamiko"""
    complaint = get_object_or_404(Complaint, pk=pk)

    if request.user != complaint.user and not request.user.is_superuser:
        messages.error(request, '❌ You do not have permission to delete this complaint.')
        return redirect('complaints:detail', pk=complaint.pk)

    if request.method == 'POST':
        complaint.delete()
        messages.success(request, '✅ Complaint deleted successfully!')
        return redirect('complaints:list')

    return render(request, 'complaints/complaint_delete.html', {'complaint': complaint})


# ==========================================
# COMPLAINT TRACK - Public
# ==========================================

def complaint_track(request, tracking_id):
    """View ya kufuatilia malalamiko kwa tracking ID"""
    complaint = get_object_or_404(Complaint, tracking_id=tracking_id)
    return render(request, 'complaints/complaint_track.html', {'complaint': complaint})


# ==========================================
# COMPLAINT STATUS UPDATE - OFFICERS AND ADMIN ONLY!
# ==========================================

@officer_required
def complaint_status_update(request, pk):
    """View ya kubadilisha status - OFFICERS AND ADMIN ONLY!"""
    complaint = get_object_or_404(Complaint, pk=pk)

    if request.method == 'POST':
        form = ComplaintStatusForm(request.POST, instance=complaint)
        if form.is_valid():
            form.save()
            messages.success(request, f'✅ Status updated to "{complaint.get_status_display()}"!')
            return redirect('complaints:detail', pk=complaint.pk)
    else:
        form = ComplaintStatusForm(instance=complaint)

    return render(request, 'complaints/complaint_status_update.html', {'form': form, 'complaint': complaint})