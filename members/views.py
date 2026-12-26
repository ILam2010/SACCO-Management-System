
from django.shortcuts import render, redirect, get_object_or_404

from .forms import MemberRegistrationForm
from .models import Member


def member_registration(request):
    if request.method == "POST":
        form = MemberRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("member_list")
    else:
        form = MemberRegistrationForm()

    return render(request, "members/member_registration.html", {
        "form": form
    })


def member_list(request):
    members = Member.objects.order_by("-date_joined")

    return render(request, "members/member_list.html", {
        "members": members
    })


def member_detail(request, pk):
    member = get_object_or_404(Member, pk=pk)

    return render(request, "members/member_detail.html", {
        "member": member
    })

def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)

    if request.method == "POST":
        form = MemberRegistrationForm(request.POST, instance=member)

        if form.is_valid():
            form.save()
            return redirect("member_detail", pk=member.pk)
    else:
        form = MemberRegistrationForm(instance=member)

    return render(request, "members/member_update.html", {
        "form": form,
        "member": member
    })