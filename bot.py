"""
🤖 AI Assistant Telegram Bot
Бот-ассистент на базе GPT-4 с памятью диалога
Автор: @OxSerpentt
"""

import asyncio
import logging
from openai import AsyncOpenAI
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
from config import BOT_TOKEN, OPENAI_API_KEY, SYSTEM_PROMPT

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())
openai_client = AsyncOpenAI(api_key=OPENAI_API_KEY)

# Хранилище истории диалогов
dialog_history: dict[int, list] = {}


def get_history(user_id: int) -> list:
    if user_id not in dialog_history:
        dialog_history[user_id] = []
    return dialog_history[user_id]


def clear_history(user_id: int):
    dialog_history[user_id] = []


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"👋 Привет, {message.from_user.first_name}!\n\n"
        "Я AI-ассистент на базе GPT-4. Задай любой вопрос.\n\n"
        "📌 Команды:\n"
        "/clear — очистить историю диалога\n"
        "/help — помощь"
    )


@dp.message(Command("clear"))
async def cmd_clear(message: Message):
    clear_history(message.from_user.id)
    await message.answer("🗑 История диалога очищена. Начнём заново!")


@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "🤖 Я помогу с любыми вопросами:\n\n"
        "• Ответы на вопросы\n"
        "• Написание текстов\n"
        "• Анализ данных\n"
        "• Помощь с кодом\n"
        "• Переводы\n\n"
        "Просто напиши свой вопрос!"
    )


@dp.message(F.text)
async def handle_message(message: Message):
    user_id = message.from_user.id
    history = get_history(user_id)

    # Добавляем сообщение пользователя в историю
    history.append({"role": "user", "content": message.text})

    # Ограничиваем историю последними 10 сообщениями
    if len(history) > 20:
        history = history[-20:]
        dialog_history[user_id] = history

    # Показываем что бот печатает
    await bot.send_chat_action(message.chat.id, "typing")

    try:
        response = await openai_client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                *history
            ],
            max_tokens=1000,
            temperature=0.7
        )

        answer = response.choices[0].message.content

        # Добавляем ответ в историю
        history.append({"role": "assistant", "content": answer})

        await message.answer(answer, parse_mode="Markdown")

    except Exception as e:
        logger.error(f"OpenAI error: {e}")
        await message.answer("⚠️ Произошла ошибка. Попробуйте ещё раз.")


async def main():
    logger.info("🚀 Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
