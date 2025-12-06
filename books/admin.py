from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'created_at', 'updated_at', 'deleted_at')
    list_filter = ('created_at', 'updated_at', 'deleted_at', 'category')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at', 'deleted_at')
    filter_horizontal = ('tags',)
    fieldsets = (
        (None, {
            'fields': ('name', 'description', 'category', 'tags')
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at', 'deleted_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        """Показывать все записи, включая удаленные, в админке"""
        qs = self.model._default_manager.select_related('category').prefetch_related('tags')
        ordering = self.get_ordering(request)
        if ordering:
            qs = qs.order_by(*ordering)
        return qs
