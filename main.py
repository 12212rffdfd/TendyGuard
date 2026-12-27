import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "🛡 Добро пожаловать в TendyGuard!\n\n"
        "/check — проверить пользователя\n"
        "/report — отправить жалобу\n"
        "/help — помощь"
    )


@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer("ℹ️ TendyGuard готовится к работе!")


@dp.message(Command("check"))
async def check(message: Message):
    await message.answer("🔎 Проверка базы пока настраивается.")


@dp.message(Command("report"))
async def report(message: Message):
    await message.answer("📝 Приём жалоб скоро будет доступен.")


async def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN не задан")

    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
