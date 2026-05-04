import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Command
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer("Salom!")

@dp.message(Command("time"))
async def time_handler(message: types.Message):
    now = datetime.now().strftime("%H:%M:%S")
    await message.answer(f"Hozirgi vaqt: {now}")

@dp.message()
async def echo_handler(message: types.Message):
    await message.answer(message.text)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())