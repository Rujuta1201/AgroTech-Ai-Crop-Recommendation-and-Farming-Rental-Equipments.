from django.contrib import admin
from .models import NewsPost

@admin.register(NewsPost)
class NewsPostAdmin(admin.ModelAdmin):
    # Columns to display in the list view
    list_display = ('title', 'category', 'author', 'created_at')
    
    # Sidebar filters for easier navigation
    list_filter = ('category', 'created_at', 'author')
    
    # Search box to find specific articles by title or content
    search_fields = ('title', 'content')
    
    # Default ordering (newest first)
    ordering = ('-created_at',)
    
    # Makes the date field read-only in the edit form
    readonly_fields = ('created_at',)

    # Organizes the edit form into sections
    fieldsets = (
        ('Article Content', {
            'fields': ('title', 'category', 'content', 'image_url')
        }),
        ('Metadata', {
            'fields': ('author', 'created_at'),
        }),
    )