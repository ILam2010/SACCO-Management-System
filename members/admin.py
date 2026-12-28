from django.contrib import admin

from .models import Member


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('member_number', 'full_name', 'email', 'status')
    list_filter = ('status',)
    search_fields = ('member_number', 'full_name', 'email')

# Register your models here.
