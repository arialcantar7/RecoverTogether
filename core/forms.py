from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Activity, Post, Comment, JournalEntry
from .models import EmergencyContact


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']

        if commit:
            user.save()

        return user

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

from .models import Activity, Post, Comment, JournalEntry


class ActivityForm(forms.ModelForm):
    class Meta:
        model = Activity
        fields = [
            'title',
            'category',
            'description',
            'location',
            'start_time',
            'end_time',
            'reminder_at',
        ]

        widgets = {
            'start_time': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'}
            ),
            'end_time': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'}
            ),
            'reminder_at': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 3}
            ),
        }

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['category', 'content']
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Share your recovery experience...'
            }),
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.TextInput(attrs={
                'placeholder': 'Write a comment...'
            }),
        }


class JournalEntryForm(forms.ModelForm):
    class Meta:
        model = JournalEntry
        fields = ['title', 'content']
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 6,
                'placeholder': 'Write about your recovery journey...'
            }),
        }

class EmergencyContactForm(forms.ModelForm):
    class Meta:
        model = EmergencyContact
        fields = ["name", "relationship", "phone", "email"]

        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Full name"
            }),
            "relationship": forms.TextInput(attrs={
                "placeholder": "Friend, parent, sponsor, etc."
            }),
            "phone": forms.TextInput(attrs={
                "placeholder": "Phone number",
                "type": "tel"
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "Email address (optional)"
            }),
        }


