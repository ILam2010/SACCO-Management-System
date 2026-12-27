from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.shortcuts import redirect, render

from .forms import StaffUserCreationForm
from .roles import ADMINISTRATOR, role_required


@role_required(ADMINISTRATOR)
def create_user(request):
    if request.method == "POST":
        form = StaffUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            role_name = form.cleaned_data["role"]
            user.groups.add(Group.objects.get(name=role_name))
            messages.success(request, f"Account for {user.username} was created.")
            return redirect("accounts:create_user")
    else:
        form = StaffUserCreationForm()
    return render(request, "accounts/create_user.html", {"form": form})


@login_required
def account_home(request):
    return render(request, "accounts/home.html")
