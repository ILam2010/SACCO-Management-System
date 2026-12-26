from django import forms
from .models import Member


class MemberRegistrationForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = [
            "full_name",
            "email",
            "phone_number",
            "address",
        ]

        widgets = {
            "full_name": forms.TextInput(attrs={
                "placeholder": "Enter full name"
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "Enter email address"
            }),
            "phone_number": forms.TextInput(attrs={
                "placeholder": "Enter phone number"
            }),
            "address": forms.TextInput(attrs={
                "placeholder": "Enter address"
            }),
        }