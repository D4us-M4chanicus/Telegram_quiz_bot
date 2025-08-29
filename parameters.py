import os
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

# Уникальный идентификатор для доступа к Telegram-боту
IDENTIFIER = os.getenv("BOT_TOKEN")

# Имя базы данных
QUIZ = "quiz_bot.db"
