from django.contrib import admin
from .models import Loan


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "member_name",
        "amount",
        "status",
        "application_date",
    )

    list_filter = ("status", "application_date")
    search_fields = ("member_name", "purpose")