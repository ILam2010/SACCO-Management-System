from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .roles import ROLE_NAMES


class StaffUserCreationForm(UserCreationForm):
    role = forms.ChoiceField(choices=[(role, role) for role in ROLE_NAMES])

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ("username", "first_name", "last_name", "email")
