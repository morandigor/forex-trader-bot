from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional

class MarketDataProvider(ABC):
    @abstractmethod
    def get_latest_candles(self, symbol: str, interval: str, limit: int = 100) -> List[Dict[str, Any]]:
        """
        Return list of candles:
        [{'time': datetime, 'open': float, 'high': float, 'low': float, 'close': float, 'volume': float}, ...]
        Ordered from oldest to newest.
        """
        pass

    @abstractmethod
    def get_current_price(self, symbol: str) -> float:
        pass
