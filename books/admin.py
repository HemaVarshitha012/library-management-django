from django.contrib import admin
from .models import Book,Author,Category

# Register your models here.
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'total_copies', 'available_copies', 'is_active', 'date_added')
    list_filter = ('category', 'is_active')
    search_fields = ('title', 'author', 'isbn')
    ordering = ('title',)

admin.site.register(Author)
admin.site.register(Book)
admin.site.register(Category)