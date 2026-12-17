from django.contrib import admin
from .models import Post

feature/model-dan-admin-v2

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_date', 'published_date')
    list_filter = ('created_date', 'published_date')
    search_fields = ('title', 'text', 'author__username')

# Register model post
admin.site.register(Post)
 main
