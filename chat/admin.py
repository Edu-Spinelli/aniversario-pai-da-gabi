from django.contrib import admin
from .models import Message, Photo


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('participant', 'content_preview', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('content', 'participant__name')
    readonly_fields = ('created_at',)

    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    content_preview.short_description = 'Content'


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('participant', 'caption_preview', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('caption', 'participant__name')
    readonly_fields = ('created_at',)

    def caption_preview(self, obj):
        if obj.caption:
            return obj.caption[:50] + '...' if len(obj.caption) > 50 else obj.caption
        return '(no caption)'
    caption_preview.short_description = 'Caption'
