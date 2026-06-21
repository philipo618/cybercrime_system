"""
Dashboard views for Cybercrime Management System
"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.utils import timezone
from complaints.models import Complaint
from cases.models import Case
from officers.models import Officer
from evidence.models import Evidence
from accounts.models import ActivityLog
from datetime import datetime, timedelta
import json


@login_required
def home(request):
    """Dashboard home - with stats and charts"""
    
    # ==========================================
    # GET USER ROLE
    # ==========================================
    user_role = 'citizen'
    if hasattr(request.user, 'profile'):
        user_role = request.user.profile.role
    
    # ==========================================
    # BASE STATS - COUNTERS
    # ==========================================
    total_complaints = Complaint.objects.count()
    pending_complaints = Complaint.objects.filter(status='pending').count()
    reviewing_complaints = Complaint.objects.filter(status='reviewing').count()
    investigating_complaints = Complaint.objects.filter(status='investigating').count()
    resolved_complaints = Complaint.objects.filter(status='resolved').count()
    rejected_complaints = Complaint.objects.filter(status='rejected').count()
    
    total_cases = Case.objects.count()
    open_cases = Case.objects.filter(status='open').count()
    investigating_cases = Case.objects.filter(status='investigating').count()
    closed_cases = Case.objects.filter(status='closed').count()
    
    total_officers = Officer.objects.count()
    active_officers = Officer.objects.filter(is_active=True).count()
    
    total_evidence = Evidence.objects.count()
    
    # ==========================================
    # COMPLAINTS BY CATEGORY
    # ==========================================
    category_stats = Complaint.objects.values('category').annotate(
        count=Count('id')
    ).order_by('-count')
    
    categories = [item['category'] for item in category_stats]
    category_counts = [item['count'] for item in category_stats]
    
    # ==========================================
    # COMPLAINTS BY STATUS
    # ==========================================
    status_stats = Complaint.objects.values('status').annotate(
        count=Count('id')
    )
    
    status_labels = [item['status'] for item in status_stats]
    status_data = [item['count'] for item in status_stats]
    
    # ==========================================
    # MONTHLY STATS - WITH ALL STATUSES!
    # ==========================================
    months = []
    monthly_complaints = []      # Total complaints per month
    monthly_pending = []         # Pending per month
    monthly_investigating = []   # Investigating per month
    monthly_resolved = []        # Resolved per month
    monthly_rejected = []        # Rejected per month
    
    # Get current date
    now = timezone.now().date()
    
    # Loop through last 6 months
    for i in range(5, -1, -1):
        # Calculate month
        month_date = now.replace(day=1) - timedelta(days=30 * i)
        month_date = month_date.replace(day=1)
        month_name = month_date.strftime('%b')
        months.append(month_name)
        
        # Get first and last day of month
        start_date = month_date
        if month_date.month == 12:
            end_date = month_date.replace(year=month_date.year + 1, month=1, day=1)
        else:
            end_date = month_date.replace(month=month_date.month + 1, day=1)
        
        # Count Total Complaints
        total = Complaint.objects.filter(
            created_at__date__gte=start_date,
            created_at__date__lt=end_date
        ).count()
        monthly_complaints.append(total)
        
        # Count Pending
        pending = Complaint.objects.filter(
            status='pending',
            created_at__date__gte=start_date,
            created_at__date__lt=end_date
        ).count()
        monthly_pending.append(pending)
        
        # Count Investigating
        investigating = Complaint.objects.filter(
            status='investigating',
            created_at__date__gte=start_date,
            created_at__date__lt=end_date
        ).count()
        monthly_investigating.append(investigating)
        
        # Count Resolved
        resolved = Complaint.objects.filter(
            status='resolved',
            resolved_at__date__gte=start_date,
            resolved_at__date__lt=end_date
        ).count()
        monthly_resolved.append(resolved)
        
        # Count Rejected
        rejected = Complaint.objects.filter(
            status='rejected',
            created_at__date__gte=start_date,
            created_at__date__lt=end_date
        ).count()
        monthly_rejected.append(rejected)
    
    # ==========================================
    # WEEKLY STATS
    # ==========================================
    weekdays = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    weekly_data = []
    today = timezone.now().date()
    # Get Monday of current week
    monday = today - timedelta(days=today.weekday())
    
    for i in range(7):
        day = monday + timedelta(days=i)
        count = Complaint.objects.filter(
            created_at__date=day
        ).count()
        weekly_data.append(count)
    
    # ==========================================
    # RECENT COMPLAINTS
    # ==========================================
    recent_complaints = Complaint.objects.all().order_by('-created_at')[:8]
    
    # ==========================================
    # RECENT ACTIVITIES - REAL DATA!
    # ==========================================
    activities = []
    activity_logs = ActivityLog.objects.all().order_by('-created_at')[:6]
    
    # Map actions to icons and colors
    action_icon_map = {
        'login': ('fa-sign-in-alt', 'info'),
        'logout': ('fa-sign-out-alt', 'secondary'),
        'complaint_submit': ('fa-file-alt', 'primary'),
        'complaint_update': ('fa-edit', 'warning'),
        'complaint_status': ('fa-sync-alt', 'success'),
        'complaint_delete': ('fa-trash', 'danger'),
        'case_create': ('fa-folder-open', 'primary'),
        'case_update': ('fa-edit', 'warning'),
        'case_status': ('fa-sync-alt', 'success'),
        'case_assign': ('fa-user-check', 'success'),
        'case_delete': ('fa-trash', 'danger'),
        'officer_create': ('fa-user-plus', 'success'),
        'officer_update': ('fa-edit', 'warning'),
        'officer_delete': ('fa-trash', 'danger'),
        'evidence_upload': ('fa-upload', 'info'),
        'evidence_delete': ('fa-trash', 'danger'),
        'profile_update': ('fa-user-edit', 'info'),
        'password_change': ('fa-key', 'warning'),
    }
    
    action_display_map = {
        'login': 'Logged in',
        'logout': 'Logged out',
        'complaint_submit': 'Submitted a complaint',
        'complaint_update': 'Updated a complaint',
        'complaint_status': 'Changed complaint status',
        'complaint_delete': 'Deleted a complaint',
        'case_create': 'Created a case',
        'case_update': 'Updated a case',
        'case_status': 'Changed case status',
        'case_assign': 'Assigned officer to case',
        'case_delete': 'Deleted a case',
        'officer_create': 'Added a new officer',
        'officer_update': 'Updated officer details',
        'officer_delete': 'Deleted an officer',
        'evidence_upload': 'Uploaded evidence',
        'evidence_delete': 'Deleted evidence',
        'profile_update': 'Updated profile',
        'password_change': 'Changed password',
    }
    
    for log in activity_logs:
        icon, color = action_icon_map.get(log.action, ('fa-info-circle', 'secondary'))
        display_action = action_display_map.get(log.action, log.action.replace('_', ' ').title())
        
        time_diff = timezone.now() - log.created_at
        if time_diff.days > 0:
            time_ago = f"{time_diff.days} day{'s' if time_diff.days > 1 else ''} ago"
        elif time_diff.seconds < 60:
            time_ago = f"{time_diff.seconds} seconds ago"
        elif time_diff.seconds < 3600:
            minutes = time_diff.seconds // 60
            time_ago = f"{minutes} minute{'s' if minutes > 1 else ''} ago"
        else:
            hours = time_diff.seconds // 3600
            time_ago = f"{hours} hour{'s' if hours > 1 else ''} ago"
        
        activities.append({
            'user': log.user.username,
            'action': display_action,
            'time': time_ago,
            'icon': icon,
            'color': color,
        })
    
    if not activities:
        activities = [
            {'user': 'System', 'action': 'No recent activities', 'time': 'Just now', 'icon': 'fa-info-circle', 'color': 'secondary'},
        ]
    
    # ==========================================
    # USER-SPECIFIC STATS
    # ==========================================
    user_complaints = Complaint.objects.filter(user=request.user).count()
    user_pending = Complaint.objects.filter(user=request.user, status='pending').count()
    user_resolved = Complaint.objects.filter(user=request.user, status='resolved').count()
    
    # ==========================================
    # OFFICER-SPECIFIC STATS
    # ==========================================
    assigned_cases = 0
    officer_cases_resolved = 0
    officer_stats = None
    
    if user_role in ['officer', 'admin'] and hasattr(request.user, 'officer'):
        assigned_cases = Case.objects.filter(assigned_officer=request.user).count()
        officer_cases_resolved = Case.objects.filter(
            assigned_officer=request.user,
            status='closed'
        ).count()
        officer_stats = Officer.objects.filter(user=request.user).first()
    
    # ==========================================
    # COMPLAINT RATE
    # ==========================================
    last_month = timezone.now() - timedelta(days=30)
    this_month_complaints = Complaint.objects.filter(
        created_at__gte=last_month
    ).count()
    
    prev_month = timezone.now() - timedelta(days=60)
    prev_month_complaints = Complaint.objects.filter(
        created_at__gte=prev_month,
        created_at__lt=last_month
    ).count()
    
    if prev_month_complaints > 0:
        complaint_rate = int(((this_month_complaints - prev_month_complaints) / prev_month_complaints) * 100)
    else:
        complaint_rate = 0
    
    # ==========================================
    # CONTEXT - SAFE DATA
    # ==========================================
    context = {
        # Stats - COUNTERS
        'total_complaints': total_complaints,
        'pending_complaints': pending_complaints,
        'reviewing_complaints': reviewing_complaints,
        'investigating_complaints': investigating_complaints,
        'resolved_complaints': resolved_complaints,
        'rejected_complaints': rejected_complaints,
        'total_cases': total_cases,
        'open_cases': open_cases,
        'investigating_cases': investigating_cases,
        'closed_cases': closed_cases,
        'total_officers': total_officers,
        'active_officers': active_officers,
        'total_evidence': total_evidence,
        
        # Chart data - WITH ALL STATUSES!
        'categories': json.dumps(categories),
        'category_counts': json.dumps(category_counts),
        'status_labels': json.dumps(status_labels),
        'status_data': json.dumps(status_data),
        'months': json.dumps(months),
        'monthly_complaints': json.dumps(monthly_complaints),
        'monthly_pending': json.dumps(monthly_pending),
        'monthly_investigating': json.dumps(monthly_investigating),
        'monthly_resolved': json.dumps(monthly_resolved),
        'monthly_rejected': json.dumps(monthly_rejected),
        'weekdays': json.dumps(weekdays),
        'weekly_data': json.dumps(weekly_data),
        
        # User data
        'user_complaints': user_complaints,
        'user_pending': user_pending,
        'user_resolved': user_resolved,
        'user_role': user_role,
        'assigned_cases': assigned_cases,
        'officer_cases_resolved': officer_cases_resolved,
        'officer_stats': officer_stats,
        
        # Recent
        'recent_complaints': recent_complaints,
        'activities': activities,
        
        # Rate
        'complaint_rate': complaint_rate,
    }
    
    return render(request, 'dashboard/dashboard_main.html', context)


@login_required
def stats(request):
    """Detailed stats page"""
    return render(request, 'dashboard/stats.html')