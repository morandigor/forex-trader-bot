import requests
from typing import List, Dict, Any
from datetime import datetime
import pytz
from app.config import settings
from app.providers.market_data_base import MarketDataProvider

class TwelveDataProvider(MarketDataProvider):
    def __init__(self):
        self.api_key = settings.TWELVEDATA_API_KEY
        self.base_url = "https://api.twelvedata.com"

    def get_latest_candles(self, symbol: str, interval: str, limit: int = 100) -> List[Dict[str, Any]]:
        # TwelveData uses 15min and 1h
        td_interval = interval
        if interval == '15m':
            td_interval = '15min'
        
        url = f"{self.base_url}/time_series"
        # Ensure symbol is correct for TwelveData (XAU/USD is usually fine, or Gold)
        params = {
            "symbol": symbol,
            "interval": td_interval,
            "apikey": self.api_key,
            "outputsize": limit,
            "format": "json"
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            if response.status_code != 200:
                print(f"TwelveData Error: {response.status_code} - {response.text}")
                return []
            
            data = response.json()
            if data.get("status") == "error":
                print(f"TwelveData API Error: {data.get('message')}")
                return []
                
            candles = []
            # TwelveData returns newest first, so reverse it
            for c in reversed(data["values"]):
                # Time string format: "2023-10-27 15:45:00"
                # It is usually in exchange timezone or UTC?
                # TwelveData default is UTC usually or exchange. Assuming UTC for simplicity or configured via params.
                # Use pytz to handle timezone.
                dt = datetime.strptime(c["datetime"], "%Y-%m-%d %H:%M:%S")
                # Assume UTC for now
                dt = dt.replace(tzinfo=pytz.UTC)
                
                candles.append({
                    "time": dt,
                    "open": float(c["open"]),
                    "high": float(c["high"]),
                    "low": float(c["low"]),
                    "close": float(c["close"]),
                    "volume": float(c.get("volume", 0))
                })
            return candles
        except Exception as e:
            print(f"Exception in TwelveData: {e}")
            return []

    def get_current_price(self, symbol: str) -> float:
        url = f"{self.base_url}/price"
        params = {
            "symbol": symbol,
            "apikey": self.api_key
        }
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            return float(data["price"])
        except Exception:
            return 0.0
