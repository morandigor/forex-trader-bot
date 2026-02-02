from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime
import pytz
import asyncio

from app.config import settings
from app.providers.alternative_provider import TwelveDataProvider
from app.providers.manual_calendar import ManualNewsProvider
from app.strategy.london_breakout import LondonBreakoutStrategy
from app.strategy.filters import FilterService
from app.telegram.bot import telegram_bot
from app.state.storage import storage

# Initialize services
market_data = TwelveDataProvider()
news_provider = ManualNewsProvider()
filter_service = FilterService(news_provider)
strategy = LondonBreakoutStrategy()

scheduler = AsyncIOScheduler(timezone=settings.TIMEZONE)

async def run_trading_cycle():
    print(f"[{datetime.now()}] Running trading cycle...")
    
    # Check if market is open/feed is live
    # We can check if we get recent data
    
    # Fetch Data
    symbol = settings.SYMBOL
    candles_15m = market_data.get_latest_candles(symbol, settings.TIMEFRAME, limit=200)
    
    if not candles_15m:
        print("Market data provider failed or returned empty.")
        # Only notify once to avoid spam if still failing
        last_status = storage.get_market_status()
        if last_status != "ERROR":
            await telegram_bot.send_message("⚠️ Falha crítica: Provider de dados não retornou velas. Verifique sua API Key da TwelveData.")
        storage.set_market_status("ERROR")
        return

    # Check for stale data (Market Closed)
    last_candle_time = candles_15m[-1]['time']
    now = datetime.now(pytz.utc)
    # If last candle is older than 2 * timeframe + tolerance?
    # 15m * 2 = 30m.
    if (now - last_candle_time).total_seconds() > 30 * 60 + 300: # 35 mins
        print("Market closed or stale data.")
        storage.set_market_status("CLOSED")
        # await telegram_bot.send_message("Mercado fechado/sem dados novos: sem sinais") 
        # Don't spam on closed market
        return

    storage.set_market_status("OPEN")
    storage.set_last_candle(candles_15m[-1]['time'].isoformat())

    # Filters
    if not filter_service.is_trading_window(now):
        return

    if not filter_service.check_frequency():
        return

    if not filter_service.check_news(now, symbol):
        # News event active
        # storage.set_market_status("NEWS_BLOCKED")
        return
        
    # Strategy Analysis
    signal = strategy.analyze(candles_15m)
    
    if signal:
        # Check if we already acted on this candle/time?
        last_sig = storage.get_last_signal()
        if last_sig and last_sig['time'] == signal['time']:
            return # Already processed

        # New Signal
        print(f"New Signal: {signal}")
        
        # Persist
        storage.set_last_signal(signal)
        storage.set_daily_count(storage.get_daily_count() + 1)
        storage.set_open_trade(signal)
        
        # Notify
        msg = (
            f"🚀 SIGNAL {signal['side']} {symbol}\n"
            f"Entry: {signal['entry']}\n"
            f"SL: {signal['sl']:.2f}\n"
            f"TP: {signal['tp']:.2f}\n"
            f"Time: {signal['time']}"
        )
        await telegram_bot.send_message(msg)

def start_scheduler():
    # Run every 15 minutes, aligned
    # Or run every minute to check if 15m candle closed?
    # Safest is every minute check, but only act if new candle.
    # User said "Sinais para XAUUSD (15m)".
    # Let's run every 1 minute to catch the close quickly.
    scheduler.add_job(run_trading_cycle, 'cron', minute='*')
    scheduler.start()
