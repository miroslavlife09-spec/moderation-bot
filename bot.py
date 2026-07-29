import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

from config import BOT_TOKEN, OWNER_ID

bot = Bot(BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: Message):
    if message.from_user.id != OWNER_ID:
        await message.answer("⛔ У вас нет доступа к этому боту.")
        return

    await message.answer(
        "👋 Добро пожаловать!\n\n"
        "Вы владелец бота."
    )


async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)


if name == "main":
    asyncio.run(main())
