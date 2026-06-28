from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title','slug','author', 'content', 'published','status')
    list_filter = ('status','author','published','created')
    search_fields = ('title','content')
    prepopulated_fields = {'slug':('title',)}
    raw_id_fields = ('author',)
    date_hierarchy = 'published'
    ordering = ('published','status')
