import asyncio
from telegram import Bot
from telegram.error import TelegramError, NetworkError
from app.config import settings
import time

class TelegramService:
    def __init__(self):
        self.token = settings.TELEGRAM_BOT_TOKEN
        self.chat_id = settings.TELEGRAM_CHAT_ID
        self.bot = None
        if self.token:
            self.bot = Bot(token=self.token)

    async def send_message(self, text: str, retries: int = 3):
        if not self.bot or not self.chat_id:
            print("Telegram not configured.")
            return

        for attempt in range(retries):
            try:
                await self.bot.send_message(chat_id=self.chat_id, text=text)
                return
            except NetworkError as e:
                print(f"Telegram NetworkError: {e}. Retrying ({attempt+1}/{retries})...")
                await asyncio.sleep(2 * (attempt + 1))
            except TelegramError as e:
                print(f"Telegram Error: {e}")
                break
            except Exception as e:
                print(f"Unexpected error sending telegram: {e}")
                break

telegram_bot = TelegramService()
