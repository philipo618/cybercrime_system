"""
API URL Configuration
"""
from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    # Complaints API
    path('complaints/', views.complaints_api, name='complaints_api'),
    
    # Cases API
    path('cases/', views.cases_api, name='cases_api'),
    
    # Officers API
    path('officers/', views.officers_api, name='officers_api'),
    
    # Evidence API
    path('evidence/', views.evidence_api, name='evidence_api'),
]