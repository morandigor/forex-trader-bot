import os
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    TELEGRAM_BOT_TOKEN: str = ""
    TELEGRAM_CHAT_ID: str = ""
    TWELVEDATA_API_KEY: str = ""
    NEWS_PROVIDER: str = "manual"
    MANUAL_CALENDAR_PATH: str = "data/calendar.json"
    DATA_DIR: str = "data"
    
    # Trading defaults
    SYMBOL: str = "XAU/USD"
    TIMEFRAME: str = "15m"
    RISK_SL_ATR: float = 1.0
    RISK_TP_ATR: float = 2.0
    BREAKOUT_FACTOR: float = 0.15
    
    # Time settings
    TIMEZONE: str = "Europe/London"
    ASIAN_RANGE_START: str = "00:00"
    ASIAN_RANGE_END: str = "06:00"

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()

# Ensure data directory exists
if not os.path.exists(settings.DATA_DIR):
    try:
        os.makedirs(settings.DATA_DIR, exist_ok=True)
    except Exception:
        # Fallback for read-only systems or if /data is not writable, though user specified /data
        pass
