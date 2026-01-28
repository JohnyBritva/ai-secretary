# chat/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Conversation, Message
from .ai_service import get_ai_response  
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
@login_required
def chat_page(request):
    """Страница чата"""
    # Получаем или создаём диалог для пользователя
    conversation, created = Conversation.objects.get_or_create(
        user=request.user,
        defaults={'title': 'Мой диалог с AI'}
    )
    
    # Получаем последние 20 сообщений
    messages = Message.objects.filter(conversation=conversation).order_by('created_at')[:20]
    
    return render(request, 'chat/chat.html', {
        'conversation': conversation,
        'messages': messages,
    })
def send_message(request):
    """API endpoint для отправки сообщений (AJAX)"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '').strip()
            
            if not user_message:
                return JsonResponse({'error': 'Пустое сообщение'}, status=400)
            
            # Получаем или создаём диалог
            conversation, created = Conversation.objects.get_or_create(
                user=request.user,
                defaults={'title': 'Новый диалог'}
            )
            
            # Сохраняем сообщение пользователя
            Message.objects.create(
                conversation=conversation,
                is_user=True,
                content=user_message
            )
            
            # Получаем историю
            history = Message.objects.filter(
                conversation=conversation
            ).order_by('-created_at')[:10]
            history = list(reversed(history))
            
            # Получаем ответ от OpenAI
            ai_response = get_ai_response(user_message, history)
            
            # Сохраняем ответ AI
            Message.objects.create(
                conversation=conversation,
                is_user=False,
                content=ai_response
            )
            
            return JsonResponse({
                'success': True,
                'user_message': user_message,
                'ai_response': ai_response
            })
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Метод не поддерживается'}, status=405)