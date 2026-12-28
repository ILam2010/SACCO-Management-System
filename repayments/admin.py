from django.contrib import admin

from .models import Repayment


@admin.register(Repayment)
class RepaymentAdmin(admin.ModelAdmin):
    list_display = ('loan', 'amount', 'reference', 'paid_at')

# Register your models here.
