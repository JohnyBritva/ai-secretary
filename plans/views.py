# plans/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Plan, Task
from django.utils import timezone

@login_required
def plan_list(request):
    """Список всех планов пользователя"""
    plans = Plan.objects.filter(user=request.user).order_by('-created_at')
    
    # Сегодняшний план (или создаём новый)
    today = timezone.now().date()
    today_plan, created = Plan.objects.get_or_create(
        user=request.user,
        plan_type='daily',
        start_date=today,
        defaults={'title': f'План на {today}'}
    )
    
    return render(request, 'plans/plan_list.html', {
        'plans': plans,
        'today_plan': today_plan,
    })

@login_required
def plan_detail(request, plan_id):
    """Детали плана с задачами"""
    plan = get_object_or_404(Plan, id=plan_id, user=request.user)
    
    if request.method == 'POST':
        # Добавление новой задачи
        title = request.POST.get('title')
        if title:
            Task.objects.create(
                plan=plan,
                title=title,
                priority=request.POST.get('priority', 'medium'),
                due_date=request.POST.get('due_date') or None
            )
        return redirect('plan_detail', plan_id=plan.id)
    
    return render(request, 'plans/plan_detail.html', {
        'plan': plan,
        'tasks': plan.tasks.all(),
    })
