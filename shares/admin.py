from django.contrib import admin

from .models import Share


@admin.register(Share)
class ShareAdmin(admin.ModelAdmin):
    list_display = ('member', 'quantity', 'unit_price', 'purchased_at')

# Register your models here.
