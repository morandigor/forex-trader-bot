from fastapi import FastAPI
from app.scheduler import start_scheduler
from app.state.storage import storage
from app.telegram.bot import telegram_bot
import asyncio

app = FastAPI(title="Forex Bot", version="1.0.0")

@app.on_event("startup")
async def startup_event():
    print("Starting Forex Bot...")
    start_scheduler()
    await telegram_bot.send_message("Serviço online")

@app.get("/")
def root():
    return {
        "bot": "Forex London Breakout",
        "status": "online",
        "endpoints": ["/health", "/status"]
    }

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/status")
def status_check():
    return {
        "market_status": storage.get_market_status(),
        "daily_count": storage.get_daily_count(),
        "last_signal": storage.get_last_signal(),
        "asian_range": storage.get_asian_range(),
        "last_candle": storage.get_last_candle()
    }
