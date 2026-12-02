from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.utils.crypto import get_random_string

from .models import Profile


class CustomUserCreationForm(UserCreationForm):
	password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
	password2 = forms.CharField(label='Confirm Password', widget=forms.PasswordInput)
	generated_password = forms.CharField(label='Generated Password', required=False, widget=forms.TextInput(attrs={'readonly': True}))

	class Meta:
		model = User
		fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2', 'generated_password')

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		generated_password = get_random_string(length=12, allowed_chars='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*(-_=+)')
		self.fields['generated_password'].initial = generated_password


class ProfileForm(forms.ModelForm):
	class Meta:
		model = Profile
		fields = ["address", "phone_number", "avatar", "banner", "about"]
		widgets = {
			'avatar': forms.FileInput(attrs={'class': 'custom-avatar-widget'}),  # Set the widget for avatar field
			'banner': forms.FileInput(attrs={'class': 'custom-banner-widget'}),  # Set the widget for banner field
		}