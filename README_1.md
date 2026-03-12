# 🤖 AI Assistant Telegram Bot

Telegram-бот на базе GPT-4 с памятью диалога. Отвечает на вопросы, помогает с текстами, кодом и анализом данных.

![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)
![aiogram](https://img.shields.io/badge/aiogram-3.4-green?style=flat-square)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-orange?style=flat-square)

## ✨ Возможности

- 💬 Диалог с памятью (последние 10 сообщений)
- 🧠 GPT-4 Turbo под капотом
- 🌍 Отвечает на языке пользователя
- ⚡ Асинхронная архитектура (aiogram 3)
- 🔄 Команда /clear для сброса контекста

## 🚀 Быстрый старт

```bash
# 1. Клонируй репозиторий
git clone https://github.com/0xSerpentt/ai-assistant-bot
cd ai-assistant-bot

# 2. Установи зависимости
pip install -r requirements.txt

# 3. Настрой окружение
cp .env.example .env
# Заполни BOT_TOKEN и OPENAI_API_KEY в .env

# 4. Запусти бота
python bot.py
```

## ⚙️ Конфигурация

| Переменная | Описание |
|-----------|----------|
| `BOT_TOKEN` | Токен от @BotFather |
| `OPENAI_API_KEY` | Ключ OpenAI API |
| `SYSTEM_PROMPT` | Системный промпт (роль бота) |

## 🛠 Стек

- **Python 3.11**
- **aiogram 3.4** — фреймворк для Telegram ботов
- **OpenAI API** — GPT-4 Turbo
- **python-dotenv** — управление конфигурацией

## 📦 Структура

```
ai-assistant-bot/
├── bot.py          # Основная логика
├── config.py       # Конфигурация
├── requirements.txt
└── .env.example
```

---

> 💼 Нужен похожий бот для вашего бизнеса? Пишите: [@OxSerpentt](https://t.me/OxSerpentt)
