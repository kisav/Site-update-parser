import os
import asyncio
from dotenv import load_dotenv
from url_parser import parse
from telegram_utils import send_message
from bot_instance import dp, bot

load_dotenv()
URL = os.getenv("URL")

async def periodic_parse():
    while True:
        result = parse(URL)
        if result is None:
            pass
        else:
            await send_message(text= result)
        await asyncio.sleep(60)

async def main():
    asyncio.create_task(periodic_parse())
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())