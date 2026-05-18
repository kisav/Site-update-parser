import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
import asyncio

load_dotenv()

TOKEN = os.getenv('TOKEN')

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.reply("Commands: \n /link starts sending updates \n")

@dp.message(Command("link"))
async def linker(message: types.Message):
    chat_id = str(message.chat.id)
    with open("id.txt", 'w') as f:
        f.write(chat_id)
    await message.reply(f"Chat ID {chat_id} saved!")

async def send_message(text):
    with open("id.txt") as f:
        chat_id = int(f.read())
    await bot.send_message(chat_id=chat_id, text=f"{text}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())