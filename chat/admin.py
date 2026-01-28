from django.contrib import admin
from .models import Conversation, Message

class MessageInline(admin.TabularInline):
    """Показываем сообщения внутри диалога"""
    model = Message
    extra = 0  # Не показывать пустые поля для новых сообщений
    readonly_fields = ['created_at']
    ordering = ['created_at']

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    """Настройка админки для диалогов"""
    list_display = ['user', 'title', 'created_at', 'message_count']
    list_filter = ['created_at', 'user']
    search_fields = ['title', 'user__username']
    inlines = [MessageInline]
    
    def message_count(self, obj):
        return obj.messages.count()
    message_count.short_description = 'Сообщений'

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    """Настройка админки для сообщений"""
    list_display = ['conversation', 'is_user', 'content_short', 'created_at']
    list_filter = ['is_user', 'created_at']
    search_fields = ['content', 'conversation__title']
    
    def content_short(self, obj):
        return obj.content[:50] + "..." if len(obj.content) > 50 else obj.content
    content_short.short_description = 'Сообщение'
# Register your models here.
