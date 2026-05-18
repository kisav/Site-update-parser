from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv("TOKEN")

print(TOKEN)
bot = Bot(token=str(TOKEN))
dp = Dispatcher()