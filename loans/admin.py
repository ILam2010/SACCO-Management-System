from django.contrib import admin

from .models import Loan


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('member', 'principal', 'interest_rate', 'term_months', 'status')
    list_filter = ('status',)

# Register your models here.
