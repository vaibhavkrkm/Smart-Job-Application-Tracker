from django import forms
from .models import JobApplication

class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        # excluding date_applied because the model automatically sets it to today
        fields = ['company', 'role', 'status', 'job_link']
        
        # using widgets to attach Bootstrap classes to the generated HTML inputs
        widgets = {
            'company': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Google'}),
            'role': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. SDE Intern'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'job_link': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'}),
        }
