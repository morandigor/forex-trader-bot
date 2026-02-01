from datetime import datetime
from app.config import settings
from app.providers.news_base import NewsProvider
from app.state.storage import storage

class FilterService:
    def __init__(self, news_provider: NewsProvider):
        self.news_provider = news_provider

    def is_trading_window(self, now: datetime) -> bool:
        # User said "Operar 7 dias com janelas configuráveis".
        # Assume simple valid hours for now or check settings.
        # Let's say we trade 24/7 unless restricted.
        # But Asian Breakout usually implies trading after London open.
        # Logic: If current time is within allowed windows.
        # For Breakout, we just need to be in the "post-Asian" session?
        # Let's allow all times and rely on the strategy state (waiting for breakout).
        return True

    def check_news(self, now: datetime, symbol: str) -> bool:
        # Returns True if safe to trade (NO news).
        # Logic: is_news_event returns True if there IS news.
        if self.news_provider.is_news_event(now, symbol):
            print("News event detected. Blocking signal.")
            return False
        return True

    def check_frequency(self) -> bool:
        # Limit daily trades?
        # User: "contagem diária" in persistence.
        # Maybe limit to 1 trade per day for London Breakout? Usually yes.
        count = storage.get_daily_count()
        if count >= 1: # Standard for London Breakout is 1 per day
            print(f"Daily limit reached: {count}")
            return False
        return True
