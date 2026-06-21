"""
Evidence forms for Cybercrime Management System
"""
from django import forms
from .models import Evidence
from complaints.models import Complaint
from cases.models import Case


class EvidenceForm(forms.ModelForm):
    """Form ya kupakia ushahidi"""
    
    class Meta:
        model = Evidence
        fields = ['title', 'description', 'file_type', 'file', 'complaint', 'case']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter evidence title',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Describe the evidence...',
                'rows': 4,
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'file_type': forms.Select(attrs={
                'class': 'form-control',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'file': forms.FileInput(attrs={
                'class': 'form-control',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'complaint': forms.Select(attrs={
                'class': 'form-control',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'case': forms.Select(attrs={
                'class': 'form-control',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['complaint'].required = False
        self.fields['case'].required = False
        self.fields['file_type'].label = 'File Type'
        self.fields['complaint'].label = 'Linked Complaint (optional)'
        self.fields['case'].label = 'Linked Case (optional)'
        
        # Filter complaints and cases
        self.fields['complaint'].queryset = Complaint.objects.all().order_by('-created_at')
        self.fields['case'].queryset = Case.objects.all().order_by('-created_at')
        
        # Add empty option
        self.fields['complaint'].empty_label = '-- Select Complaint --'
        self.fields['case'].empty_label = '-- Select Case --'