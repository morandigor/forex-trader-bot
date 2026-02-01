from abc import ABC, abstractmethod
from datetime import datetime

class NewsProvider(ABC):
    @abstractmethod
    def is_news_event(self, timestamp: datetime, symbol: str, buffer_minutes: int = 30) -> bool:
        """
        Check if there is a high impact news event within +/- buffer_minutes of timestamp.
        """
        pass
