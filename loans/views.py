
from decimal import Decimal, InvalidOperation

from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from .forms import LoanApplicationForm
from .models import Loan


def loan_application_create(request):
    if request.method == "POST":
        form = LoanApplicationForm(request.POST)

        if form.is_valid():
            member = form.cleaned_data["member"]

            Loan.objects.create(
                member=member,
                member_name=member.full_name,
                loan_type=form.cleaned_data["loan_type"],
                amount=form.cleaned_data["amount"],
                purpose=form.cleaned_data["purpose"],
                term=form.cleaned_data["term"],
            )

            return redirect("loan_application_list")
    else:
        form = LoanApplicationForm()

    return render(request, "loans/loan_application_form.html", {
        "form": form
    })


def loan_application_list(request):
    applications = Loan.objects.order_by("-application_date")

    return render(request, "loans/loan_application_list.html", {
        "applications": applications
    })


def loan_application_detail(request, pk):
    application = get_object_or_404(Loan, pk=pk)

    return render(request, "loans/loan_application_detail.html", {
        "application": application
    })


def loan_officer_review(request, pk):
    application = get_object_or_404(Loan, pk=pk)

    if request.method == "POST":
        decision = request.POST.get("decision")
        reason = request.POST.get("decision_reason", "").strip()
        approved_amount = request.POST.get("approved_amount", "").strip()

        error = None

        if application.status != Loan.Status.PENDING:
            error = "This application has already been reviewed."

        elif not reason:
            error = "Please provide a decision reason."

        elif decision == "approved":
            try:
                amount = Decimal(approved_amount)

                if amount <= 0 or amount > application.amount:
                    error = "Approved amount must be positive and cannot exceed the requested amount."
                else:
                    application.approved_amount = amount
                    application.status = Loan.Status.APPROVED

            except (InvalidOperation, ValueError):
                error = "Please enter a valid approved amount."

        elif decision == "rejected":
            application.approved_amount = None
            application.status = Loan.Status.REJECTED

        else:
            error = "Invalid decision."

        if error is None:
            application.decision_reason = reason
            application.decision_date = timezone.now()
            application.save()

            return redirect(
                "loan_application_detail",
                pk=application.pk
            )

        return render(request, "loans/loan_officer_review.html", {
            "application": application,
            "error": error
        })

    return render(request, "loans/loan_officer_review.html", {
        "application": application
    })
