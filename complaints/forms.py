"""
Complaints forms for Cybercrime Management System
"""
from django import forms
from .models import Complaint


class ComplaintForm(forms.ModelForm):
    """Form ya kuwasilisha malalamiko"""
    
    class Meta:
        model = Complaint
        fields = ['title', 'description', 'category', 'location', 'date_occurred', 'is_anonymous']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter complaint title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Describe your complaint...', 'rows': 5}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Location'}),
            'date_occurred': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'is_anonymous': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ComplaintStatusForm(forms.ModelForm):
    """Form ya kubadilisha status"""
    
    class Meta:
        model = Complaint
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
        }