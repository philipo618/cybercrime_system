"""
API Views for Cybercrime Management System
"""

from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
import json

# ==========================================
# COMPLAINTS API
# ==========================================

@csrf_exempt
def complaints_api(request):
    """API ya complaints"""
    if request.method == 'GET':
        return JsonResponse({
            'status': 'success',
            'message': 'Complaints API is working',
            'data': []
        })
    
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            return JsonResponse({
                'status': 'success',
                'message': 'Complaint created successfully',
                'data': data
            })
        except:
            return JsonResponse({
                'status': 'error',
                'message': 'Invalid data'
            }, status=400)

# ==========================================
# CASES API
# ==========================================

@csrf_exempt
def cases_api(request):
    """API ya cases"""
    if request.method == 'GET':
        return JsonResponse({
            'status': 'success',
            'message': 'Cases API is working',
            'data': []
        })
    
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            return JsonResponse({
                'status': 'success',
                'message': 'Case created successfully',
                'data': data
            })
        except:
            return JsonResponse({
                'status': 'error',
                'message': 'Invalid data'
            }, status=400)

# ==========================================
# OFFICERS API
# ==========================================

@csrf_exempt
def officers_api(request):
    """API ya officers"""
    if request.method == 'GET':
        return JsonResponse({
            'status': 'success',
            'message': 'Officers API is working',
            'data': []
        })

# ==========================================
# EVIDENCE API
# ==========================================

@csrf_exempt
def evidence_api(request):
    """API ya evidence"""
    if request.method == 'GET':
        return JsonResponse({
            'status': 'success',
            'message': 'Evidence API is working',
            'data': []
        })