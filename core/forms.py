from django import forms
from .models import Application, ContactMessage


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = [
            "full_name",
            "email",
            "phone",
            "college",
            "position",
            "resume",
        ]

        widgets = {
            "full_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your full name",
                "autofocus": True,
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your email address",
            }),
            "phone": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your phone number",
            }),
            "college": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your college name",
            }),
            "position": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "e.g. Python Full Stack Intern",
            }),
            "resume": forms.ClearableFileInput(attrs={
                "class": "form-control",
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "form-control")
    
    def clean_resume(self):

        resume = self.cleaned_data["resume"]

        if not resume.name.lower().endswith(".pdf"):
            raise forms.ValidationError(
                "Please upload a PDF resume."
            )

        if resume.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                "Resume must be smaller than 5 MB."
            )

        return resume


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = [
            "name",
            "email",
            "subject",
            "message",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your name",
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your email address",
            }),
            "subject": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Subject",
            }),
            "message": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Write your message...",
                "rows": 5,
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "form-control")