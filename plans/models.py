# plans/models.py
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Plan(models.Model):
    """План (например, на день, неделю, проект)"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='plans')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    plan_type = models.CharField(max_length=20, choices=[
        ('daily', 'Ежедневный'),
        ('weekly', 'Еженедельный'),
        ('project', 'Проект'),
        ('custom', 'Произвольный'),
    ], default='daily')
    start_date = models.DateField(default=timezone.now)
    end_date = models.DateField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.title} ({self.get_plan_type_display()})"
    
    class Meta:
        ordering = ['-created_at']

class Task(models.Model):
    """Задача в плане"""
    plan = models.ForeignKey(Plan, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    priority = models.CharField(max_length=10, choices=[
        ('high', '🔴 Высокий'),
        ('medium', '🟡 Средний'),
        ('low', '🟢 Низкий'),
    ], default='medium')
    status = models.CharField(max_length=20, choices=[
        ('todo', '📝 К выполнению'),
        ('in_progress', '⚡ В процессе'),
        ('done', '✅ Выполнено'),
        ('cancelled', '❌ Отменено'),
    ], default='todo')
    due_date = models.DateTimeField(null=True, blank=True)
    estimated_hours = models.FloatField(default=1.0, help_text="Оценка в часах")
    actual_hours = models.FloatField(default=0.0)
    order = models.IntegerField(default=0)  # для сортировки
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['order', 'priority', 'due_date']
# Create your models here.
