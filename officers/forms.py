"""
Officers forms for Cybercrime Management System
"""
from django import forms
from django.contrib.auth.models import User
from .models import Officer
from accounts.models import Profile


class OfficerForm(forms.ModelForm):
    """Form ya kuunda au kubadilisha afisa"""
    
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter username',
            'style': 'border-radius:12px;padding:12px 16px;'
        }),
        label='Username'
    )
    
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter email',
            'style': 'border-radius:12px;padding:12px 16px;'
        }),
        label='Email'
    )
    
    password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter password (leave blank to keep current)',
            'style': 'border-radius:12px;padding:12px 16px;'
        }),
        label='Password'
    )
    
    # ===== NEW FIELD =====
    profile_picture = forms.ImageField(
        required=False,
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': 'image/*',
            'style': 'border-radius:12px;padding:12px 16px;'
        }),
        label='Profile Picture'
    )
    # =====================
    
    class Meta:
        model = Officer
        fields = ['badge_number', 'rank', 'department', 'division', 'experience_years', 'is_active', 'phone_number', 'profile_picture']
        widgets = {
            'badge_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter badge number',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'rank': forms.Select(attrs={
                'class': 'form-control',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'department': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter department',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'division': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter division (optional)',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'experience_years': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Years of experience',
                'min': 0,
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'style': 'width:20px;height:20px;cursor:pointer;'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number',
                'style': 'border-radius:12px;padding:12px 16px;'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        self.instance = kwargs.get('instance', None)
        super().__init__(*args, **kwargs)
        
        if self.instance and self.instance.pk:
            # Editing existing officer
            self.fields['username'].initial = self.instance.user.username
            self.fields['email'].initial = self.instance.user.email
            self.fields['password'].required = False
            self.fields['password'].help_text = 'Leave blank to keep current password'
            
            # Show current picture if exists
            if self.instance.profile_picture:
                self.fields['profile_picture'].help_text = f'Current: {self.instance.profile_picture.name}'
        else:
            # Creating new officer
            self.fields['password'].required = True
            self.fields['password'].help_text = 'Enter a password for the new officer'
    
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if self.instance and self.instance.pk:
            if User.objects.exclude(pk=self.instance.user.pk).filter(username=username).exists():
                raise forms.ValidationError('This username is already taken.')
        else:
            if User.objects.filter(username=username).exists():
                raise forms.ValidationError('This username is already taken.')
        return username
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if self.instance and self.instance.pk:
            if User.objects.exclude(pk=self.instance.user.pk).filter(email=email).exists():
                raise forms.ValidationError('This email is already registered.')
        else:
            if User.objects.filter(email=email).exists():
                raise forms.ValidationError('This email is already registered.')
        return email
    
    def save(self, commit=True):
        username = self.cleaned_data['username']
        email = self.cleaned_data['email']
        password = self.cleaned_data.get('password', '')
        phone_number = self.cleaned_data.get('phone_number', '')
        profile_picture = self.cleaned_data.get('profile_picture')
        
        if self.instance and self.instance.pk:
            # Editing existing officer
            user = self.instance.user
            user.username = username
            user.email = email
            if password:
                user.set_password(password)
            user.save()
            
            # Update profile
            profile, created = Profile.objects.get_or_create(user=user)
            profile.role = 'officer'
            profile.phone_number = phone_number
            profile.save()
            
            # Save officer with picture
            officer = super().save(commit=False)
            if profile_picture:
                officer.profile_picture = profile_picture
            if commit:
                officer.save()
        else:
            # Creating new officer
            user, created = User.objects.get_or_create(
                username=username,
                defaults={'email': email}
            )
            
            if not created:
                if hasattr(user, 'officer'):
                    raise forms.ValidationError('This user is already an officer.')
                if user.email != email:
                    user.email = email
                    user.save()
            
            if password and created:
                user.set_password(password)
                user.save()
            elif password and not created:
                user.set_password(password)
                user.save()
            
            user.is_staff = True
            user.save()
            
            profile, profile_created = Profile.objects.get_or_create(user=user)
            profile.role = 'officer'
            profile.phone_number = phone_number
            profile.save()
            
            officer = super().save(commit=False)
            officer.user = user
            if profile_picture:
                officer.profile_picture = profile_picture
            if commit:
                officer.save()
        
        return officer