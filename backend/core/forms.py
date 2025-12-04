from django import forms
from .models import Project,Feedback,User
from django.contrib.auth.forms import UserCreationForm

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'role')


class ProjectSubmissionForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'file', 'tech_stack']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Enter your project description here...'}),
        }

    def __init__(self, *args, **kwargs):
        super(ProjectSubmissionForm, self).__init__(*args, **kwargs)
          


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['comments', 'is_approved']
        widgets = {
            'comments': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super(FeedbackForm, self).__init__(*args, **kwargs)
        self.fields['comments'].widget.attrs.update({
            'placeholder': 'Write your feedback here...',
            'class': 'form-control'
        })
        self.fields['is_approved'].widget.attrs.update({
            'class': 'form-check-input'
        })

