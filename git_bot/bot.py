import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from dotenv import load_dotenv

load_dotenv()

bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer("Salom! Bot ishga tushdi ")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())