from django.contrib import admin

from .models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'status',
        'category',
        'city',
        'state',
        'start_date',
        'end_date',
        'display_order',
    )
    list_filter = ('status', 'category', 'state', 'city')
    search_fields = ('title', 'city', 'state', 'address')
    ordering = ('display_order', '-created_at')
