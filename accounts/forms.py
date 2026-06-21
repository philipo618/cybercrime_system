"""
Accounts forms for Cybercrime Management System
"""
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Profile


class RegisterForm(UserCreationForm):
    """Form ya kusajili mtumiaji mpya"""
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
    )
    phone_number = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter phone number (optional)',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
    )
    role = forms.ChoiceField(
        choices=Profile.ROLE_CHOICES,
        initial='citizen',
        widget=forms.Select(attrs={
            'class': 'form-control',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'phone_number', 'role', 'password1', 'password2']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Style all fields
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Choose a username',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Create a password',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm your password',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        
        if commit:
            user.save()
            # Use get_or_create to avoid duplicate
            profile, created = Profile.objects.get_or_create(user=user)
            profile.phone_number = self.cleaned_data.get('phone_number', '')
            profile.role = self.cleaned_data.get('role', 'citizen')
            profile.save()
        
        return user


class LoginForm(AuthenticationForm):
    """Form ya kuingia kwenye mfumo"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter your username',
            'autofocus': True,
            'style': 'border-radius:12px;padding:12px 16px;'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter your password',
            'style': 'border-radius:12px;padding:12px 16px;'
        })


class UserUpdateForm(forms.ModelForm):
    """Form ya kubadilisha taarifa za user"""
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
    )
    first_name = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'First name',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
    )
    last_name = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Last name',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'readonly': True,
            'style': 'border-radius:12px;padding:12px 16px;background-color:#f8f9fa;cursor:not-allowed;'
        })
        self.fields['email'].widget.attrs.update({
            'class': 'form-control',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
        self.fields['first_name'].widget.attrs.update({
            'class': 'form-control',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
        self.fields['last_name'].widget.attrs.update({
            'class': 'form-control',
            'style': 'border-radius:12px;padding:12px 16px;'
        })


class ProfileUpdateForm(forms.ModelForm):
    """Form ya kubadilisha profile"""
    
    phone_number = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Phone number',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
    )
    department = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Department',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
    )
    profile_picture = forms.ImageField(
        required=False,
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': 'image/*',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
    )
    
    class Meta:
        model = Profile
        fields = ['phone_number', 'department', 'profile_picture', 'role']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['phone_number'].widget.attrs.update({
            'class': 'form-control',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
        self.fields['department'].widget.attrs.update({
            'class': 'form-control',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
        self.fields['profile_picture'].widget.attrs.update({
            'class': 'form-control',
            'style': 'border-radius:12px;padding:12px 16px;'
        })
        self.fields['role'].widget.attrs.update({
            'class': 'form-control',
            'style': 'border-radius:12px;padding:12px 16px;'
        })