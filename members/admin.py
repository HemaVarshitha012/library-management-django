from django.contrib import admin
from .models import Member

# Register your models here.
@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'phone_number', 'membership_active','date_joined']
    list_filter = ['membership_active', 'date_joined']
    search_fields = ['first_name', 'last_name', 'email', 'phone_number']
    ordering = ['last_name', 'first_name']
