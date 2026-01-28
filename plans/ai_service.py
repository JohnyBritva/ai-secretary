# chat/ai_service.py - дополняем
def generate_plan_from_conversation(conversation_text, user):
    """Генерирует план из диалога с AI"""
    prompt = f"""
    На основе этого диалога создай план:
    {conversation_text}
    
    Верни в формате JSON:
    {{
        "plan_title": "Название плана",
        "plan_description": "Описание",
        "plan_type": "daily/weekly/project",
        "tasks": [
            {{
                "title": "Название задачи",
                "description": "Описание",
                "priority": "high/medium/low",
                "estimated_hours": 1.5
            }}
        ]
    }}
    """
    
    response = get_ai_response(prompt)
    # Парсим JSON и создаём план с задачами
    # (это можно сделать позже)