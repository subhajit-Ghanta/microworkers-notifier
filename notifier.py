import os
import asyncio
import time
from telegram import Bot

BOT_TOKEN = os.environ["8838805001:AAHUuKjnA3voH28v8_NcKgC0_QA7aEYGF30"]
CHAT_ID = os.environ["6128760772"]

bot = Bot(BOT_TOKEN)

async def send_alert(message):
    await bot.send_message(
        chat_id=CHAT_ID,
        text=message
    )

while True:
    print("Notifier is running...")

    asyncio.run(
        send_alert("✅ Bot is working!")
    )

    time.sleep(300)  # every 5 minutes
