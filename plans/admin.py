# plans/admin.py
from django.contrib import admin
from .models import Plan, Task

class TaskInline(admin.TabularInline):
    model = Task
    extra = 1
    fields = ['title', 'priority', 'status', 'due_date']
    ordering = ['order']

@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'plan_type', 'start_date', 'is_completed', 'task_count']
    list_filter = ['plan_type', 'is_completed', 'start_date']
    search_fields = ['title', 'description', 'user__username']
    inlines = [TaskInline]
    
    def task_count(self, obj):
        return obj.tasks.count()
    task_count.short_description = 'Задач'

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'plan', 'priority', 'status', 'due_date', 'is_overdue']
    list_filter = ['priority', 'status', 'due_date']
    search_fields = ['title', 'description', 'plan__title']
    
    def is_overdue(self, obj):
        if obj.due_date and obj.status != 'done':
            from django.utils import timezone
            return obj.due_date < timezone.now()
        return False
    is_overdue.boolean = True
    is_overdue.short_description = 'Просрочено'

# Register your models here.
