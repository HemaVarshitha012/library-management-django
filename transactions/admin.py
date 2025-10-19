from django.contrib import admin
from .models import BorrowRecord
# Register your models here.

@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ['member', 'book', 'borrow_date', 'due_date', 'return_date', 'status', 'fine_amount']
    list_filter = ['status', 'borrow_date', 'due_date']
    search_fields = ['member__first_name', 'member__last_name', 'book__title']
    ordering = ['-borrow_date']