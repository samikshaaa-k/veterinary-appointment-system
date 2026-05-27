"""
Accounts Forms

Forms for user registration and authentication.
Includes validation for:
- Username uniqueness
- Email validation
- Password confirmation
"""

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.validators import RegexValidator


class UserRegistrationForm(UserCreationForm):
    """
    Custom registration form extending Django's UserCreationForm.
    Adds email, first_name, last_name, and phone fields.
    """
    phone = forms.CharField(
        max_length=16,
        required=False,
        validators=[RegexValidator(
            regex=r'^\+?\d{10,15}$',
            message='Enter a valid phone number (10-15 digits, optional + prefix).'
        )],
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'e.g. +919876543210'
        }),
        help_text='Optional — for SMS appointment notifications.'
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email'
        })
    )
    first_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your first name'
        })
    )
    last_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your last name'
        })
    )
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Choose a username'
        })
    )
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter password'
        })
    )
    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm password'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']

    def clean_email(self):
        """Validate that email is unique."""
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email is already registered.')
        return email

    def clean_username(self):
        """Validate username format."""
        username = self.cleaned_data.get('username')
        if len(username) < 4:
            raise forms.ValidationError('Username must be at least 4 characters.')
        return username


class UserLoginForm(AuthenticationForm):
    """
    Custom login form with Bootstrap styling.
    """
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )
