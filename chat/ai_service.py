# chat/ai_service.py
import openai
from django.conf import settings

def get_ai_response(user_message, conversation_history=None):
    """
    Получает ответ от OpenAI GPT
    """
    # Проверяем есть ли API ключ
    if not settings.OPENAI_API_KEY:
        return "⚠️ API ключ не настроен. Добавьте OPENAI_API_KEY в settings.py"
    
    try:
        # Настройка клиента (новая версия OpenAI)
        client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)
        
        # Подготавливаем историю диалога
        messages = [
            {"role": "system", "content": "Ты полезный AI-секретарь. Ты помогаешь с планированием, организацией и отвечаешь на вопросы. Будь дружелюбным и полезным."},
        ]
        
        # Добавляем историю если есть
        if conversation_history:
            for msg in conversation_history:
                role = "user" if msg.is_user else "assistant"
                messages.append({"role": role, "content": msg.content})
        
        # Добавляем текущее сообщение пользователя
        messages.append({"role": "user", "content": user_message})
        
        # Отправляем запрос к OpenAI (новая версия API)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            temperature=0.7,
            max_tokens=500,
        )
        
        # Извлекаем ответ AI
        ai_response = response.choices[0].message.content.strip()
        return ai_response
        
    except openai.AuthenticationError:
        return "❌ Ошибка аутентификации OpenAI. Проверьте API ключ."
    except openai.RateLimitError:
        return "⚠️ Превышен лимит запросов к OpenAI. Попробуйте позже."
    except Exception as e:
        return f"⚠️ Ошибка: {str(e)}"