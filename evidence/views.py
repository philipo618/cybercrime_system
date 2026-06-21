"""
Evidence views for Cybercrime Management System
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.http import FileResponse, Http404
from .models import Evidence
from .forms import EvidenceForm
import os


# ==========================================
# EVIDENCE LIST
# ==========================================

@login_required
def evidence_list(request):
    """View ya kuona ushahidi wote"""
    
    evidence = Evidence.objects.all().order_by('-uploaded_at')
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        evidence = evidence.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Type filter
    type_filter = request.GET.get('type', '')
    if type_filter:
        evidence = evidence.filter(file_type=type_filter)
    
    # Pagination
    paginator = Paginator(evidence, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'evidence': page_obj,
        'search_query': search_query,
        'type_filter': type_filter,
        'total_evidence': Evidence.objects.count(),
        'image_count': Evidence.objects.filter(file_type='image').count(),
        'video_count': Evidence.objects.filter(file_type='video').count(),
        'document_count': Evidence.objects.filter(file_type='document').count(),
    }
    
    return render(request, 'evidence/evidence_list.html', context)


# ==========================================
# EVIDENCE UPLOAD
# ==========================================

@login_required
def evidence_upload(request):
    """View ya kupakia ushahidi mpya"""
    
    if request.method == 'POST':
        form = EvidenceForm(request.POST, request.FILES)
        if form.is_valid():
            evidence = form.save(commit=False)
            evidence.uploaded_by = request.user
            
            # Calculate file size
            if evidence.file:
                evidence.file_size = evidence.file.size
            
            evidence.save()
            messages.success(request, f'✅ Evidence "{evidence.title}" uploaded successfully!')
            return redirect('evidence:detail', pk=evidence.pk)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'❌ {field}: {error}')
    else:
        form = EvidenceForm()
    
    context = {
        'form': form,
        'title': 'Upload Evidence',
    }
    
    return render(request, 'evidence/evidence_upload.html', context)


# ==========================================
# EVIDENCE DETAIL
# ==========================================

@login_required
def evidence_detail(request, pk):
    """View ya kuona ushahidi mmoja"""
    
    evidence = get_object_or_404(Evidence, pk=pk)
    
    context = {
        'evidence': evidence,
        'can_edit': request.user == evidence.uploaded_by or request.user.is_superuser,
    }
    
    return render(request, 'evidence/evidence_detail.html', context)


# ==========================================
# EVIDENCE DELETE
# ==========================================

@login_required
def evidence_delete(request, pk):
    """View ya kufuta ushahidi"""
    
    evidence = get_object_or_404(Evidence, pk=pk)
    
    if request.user != evidence.uploaded_by and not request.user.is_superuser:
        messages.error(request, '❌ You do not have permission to delete this evidence.')
        return redirect('evidence:detail', pk=evidence.pk)
    
    if request.method == 'POST':
        title = evidence.title
        # Delete the file from storage
        if evidence.file:
            try:
                os.remove(evidence.file.path)
            except:
                pass
        evidence.delete()
        messages.success(request, f'✅ Evidence "{title}" deleted successfully!')
        return redirect('evidence:list')
    
    context = {
        'evidence': evidence,
    }
    
    return render(request, 'evidence/evidence_delete.html', context)


# ==========================================
# EVIDENCE DOWNLOAD
# ==========================================

@login_required
def evidence_download(request, pk):
    """View ya kupakua ushahidi"""
    
    evidence = get_object_or_404(Evidence, pk=pk)
    
    if not evidence.file:
        raise Http404("File not found")
    
    try:
        return FileResponse(evidence.file.open('rb'), as_attachment=True, filename=evidence.file.name)
    except:
        messages.error(request, '❌ File not found on server.')
        return redirect('evidence:detail', pk=evidence.pk)