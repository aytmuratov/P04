import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
import os
from dotenv import load_dotenv


load_dotenv()
TOKEN = os.getenv('TOKEN')

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer(
        f"qalay"
        "Botga xush kelibsiz!"
    )





async def main():
    print("...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())