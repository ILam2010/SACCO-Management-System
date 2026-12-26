
from django import forms
from members.models import Member


class LoanApplicationForm(forms.Form):

    member = forms.ModelChoiceField(
        label="Select Registered Member",
        queryset=Member.objects.order_by("full_name"),
        empty_label="Choose a registered member",
        widget=forms.Select(attrs={
            "class": "form-control"
        })
    )

    loan_type = forms.ChoiceField(
        label="Loan Type",
        choices=[
            ("ordinary", "Ordinary Loan"),
            ("emergency", "Emergency Loan"),
        ],
        widget=forms.Select(attrs={
            "class": "form-control"
        })
    )

    amount = forms.DecimalField(
        label="Requested Loan Amount (ETB)",
        min_value=0.01,
        max_digits=12,
        decimal_places=2,
        widget=forms.NumberInput(attrs={
            "placeholder": "Enter requested amount",
            "class": "form-control"
        })
    )

    purpose = forms.CharField(
        label="Purpose of Loan",
        max_length=500,
        widget=forms.Textarea(attrs={
            "placeholder": "Explain why you need the loan",
            "rows": 4,
            "class": "form-control"
        })
    )

    term = forms.IntegerField(
        label="Requested Repayment Term (Months)",
        min_value=1,
        widget=forms.NumberInput(attrs={
            "placeholder": "Enter repayment period in months",
            "class": "form-control"
        })
    )
