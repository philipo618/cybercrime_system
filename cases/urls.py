"""
Cases URLs for Cybercrime Management System
"""
from django.urls import path
from . import views

app_name = 'cases'

urlpatterns = [
    # List all cases
    path('', views.case_list, name='list'),
    
    # Create case
    path('create/', views.case_create, name='create'),
    
    # Detail, Update, Delete
    path('<int:pk>/', views.case_detail, name='detail'),
    path('<int:pk>/update/', views.case_update, name='update'),
    path('<int:pk>/delete/', views.case_delete, name='delete'),
    
    # Status update
    path('<int:pk>/status/', views.case_status_update, name='status_update'),
    
    # Assign officer
    path('<int:pk>/assign/', views.case_assign, name='assign'),
]