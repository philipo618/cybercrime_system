"""
Cases forms for Cybercrime Management System
"""
from django import forms
from django.contrib.auth.models import User  # ← HII NDIO ILIKOSA!
from .models import Case
from complaints.models import Complaint


class CaseForm(forms.ModelForm):
    """Form ya kuunda kesi"""
    
    complaints = forms.ModelMultipleChoiceField(
        queryset=Complaint.objects.all(),
        widget=forms.SelectMultiple(attrs={
            'class': 'form-control',
            'style': 'border-radius:12px;padding:12px 16px;'
        }),
        required=False,
        label='Select Complaints'
    )
    
    class Meta:
        model = Case
        fields = ['title', 'description', 'priority', 'status', 'assigned_officer', 'complaints']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter case title',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Describe the case...',
                'rows': 5,
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'priority': forms.Select(attrs={
                'class': 'form-control',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'status': forms.Select(attrs={
                'class': 'form-control',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'assigned_officer': forms.Select(attrs={
                'class': 'form-control',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filter users with officer role
        from accounts.models import Profile
        officer_users = Profile.objects.filter(role__in=['officer', 'admin']).values_list('user_id', flat=True)
        self.fields['assigned_officer'].queryset = User.objects.filter(id__in=officer_users)
        self.fields['assigned_officer'].label = 'Assign Officer'
        self.fields['assigned_officer'].required = False
        self.fields['status'].label = 'Case Status'
        self.fields['priority'].label = 'Priority Level'


class CaseStatusForm(forms.ModelForm):
    """Form ya kubadilisha status ya kesi"""
    
    class Meta:
        model = Case
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={
                'class': 'form-control',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
        }