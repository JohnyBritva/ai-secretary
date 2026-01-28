from django.db import models

from django.contrib.auth.models import User

class Conversation(models.Model):
    """Диалог/беседа с AI"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username}: {self.title or 'Без названия'}"
    
    class Meta:
        ordering = ['-updated_at']

class Message(models.Model):
    """Сообщение в диалоге"""
    conversation = models.ForeignKey(
        Conversation, 
        on_delete=models.CASCADE, 
        related_name='messages'
    )
    is_user = models.BooleanField(default=True)  # True = от пользователя, False = от AI
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        sender = "👤 User" if self.is_user else "🤖 AI"
        return f"{sender}: {self.content[:50]}..."
    
    class Meta:
        ordering = ['created_at']
# Create your models here.
