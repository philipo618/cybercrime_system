"""
Officers URLs for Cybercrime Management System
"""
from django.urls import path
from . import views

app_name = 'officers'

urlpatterns = [
    path('', views.officer_list, name='list'),
    path('create/', views.officer_create, name='create'),
    path('<int:pk>/', views.officer_detail, name='detail'),
    path('<int:pk>/update/', views.officer_update, name='update'),
    path('<int:pk>/delete/', views.officer_delete, name='delete'),
]