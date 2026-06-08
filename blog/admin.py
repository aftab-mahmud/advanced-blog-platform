from django.contrib import admin
from .models import Post, Category


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'status', 'views')
    list_filter = ('status', 'category')
    search_fields = ('title', 'content')


admin.site.register(Category)