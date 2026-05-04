import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer("Salom! ")

async def time_handler(message: types.Message):
    now = datetime.now().strftime("%H:%M:%S")
    await message.answer(f"Hozirgi vaqt: {now}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())