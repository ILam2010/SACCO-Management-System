from django.contrib import admin

from .models import Saving


@admin.register(Saving)
class SavingAdmin(admin.ModelAdmin):
    list_display = ('account', 'transaction_type', 'amount', 'reference', 'created_at')
    list_filter = ('transaction_type',)

# Register your models here.
