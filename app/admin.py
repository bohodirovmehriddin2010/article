from django.contrib import admin
from .models import Article
from unfold import admin as ad
@admin.register(Article)
class ArticleAdmin(ad.ModelAdmin):
    list_display = ('title', 'date')
    search_fields = ('title',)
    # fieldsets = (
    #     (None, {
    #         'fields': ('title', 'description')
    #     }),
    #     ('Qo‘shimcha ma’lumot', {
    #         'classes': ('collapse',), 
    #         'fields': ('date',),
    #     }),
    # )
