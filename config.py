"""
Configuration settings for TechSmart Support Bot
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-3.5-turbo"

# Knowledge Base Configuration
DATA_DIR = "data"

# Bot Messages (Russian)
MESSAGES = {
    "welcome": """👋 Добро пожаловать в службу поддержки TechSmart!

Я помогу вам с вопросами о:
📦 Доставке и возврате
🛡️ Гарантии
❓ Часто задаваемые вопросы

Просто напишите ваш вопрос, и я постараюсь помочь!

Также вы можете использовать команды:
/delivery - Информация о доставке
/warranty - Гарантийная политика
/faq - Часто задаваемые вопросы
/help - Помощь""",
    
    "help": """🔧 Доступные команды:

/start - Начать работу с ботом
/delivery - Информация о доставке и возврате
/warranty - Гарантийная политика
/faq - Часто задаваемые вопросы
/help - Показать это сообщение

Или просто напишите ваш вопрос!""",
    
    "error": "❌ Произошла ошибка. Пожалуйста, попробуйте позже или свяжитесь с оператором.",
    
    "thinking": "🔍 Ищу ответ на ваш вопрос...",
    
    "no_answer": """😔 К сожалению, я не нашёл точного ответа на ваш вопрос.

Вы можете:
• Переформулировать вопрос
• Связаться с оператором: @techsmart_support
• Позвонить: 8-800-123-45-67 (бесплатно)""",
    
    "operator_contact": """📞 Связаться с оператором:

Telegram: @techsmart_support
Телефон: 8-800-123-45-67 (бесплатно)
Email: support@techsmart.ru

Время работы: Пн-Пт 9:00-21:00, Сб-Вс 10:00-18:00"""
}
