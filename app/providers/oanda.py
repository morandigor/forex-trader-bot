import requests
from typing import List, Dict, Any
from datetime import datetime
import pytz
from app.providers.market_data_base import MarketDataProvider

class OandaProvider(MarketDataProvider):
    def __init__(self, api_key: str, account_id: str, environment: str = "practice"):
        self.api_key = api_key
        self.account_id = account_id
        self.base_url = "https://api-fxpractice.oanda.com/v3" if environment == "practice" else "https://api-fxtrade.oanda.com/v3"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def get_latest_candles(self, symbol: str, interval: str, limit: int = 100) -> List[Dict[str, Any]]:
        # Map interval to Oanda format
        granularity = "M15" if interval == "15m" else "H1"
        # Oanda symbol format: XAU_USD
        oanda_symbol = symbol.replace("/", "_")
        
        url = f"{self.base_url}/instruments/{oanda_symbol}/candles"
        params = {
            "count": limit,
            "granularity": granularity,
            "price": "M"
        }
        
        try:
            response = requests.get(url, headers=self.headers, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            candles = []
            for c in data.get("candles", []):
                if not c.get("complete"): continue
                dt = datetime.fromisoformat(c["time"].replace("Z", "+00:00"))
                mid = c["mid"]
                candles.append({
                    "time": dt,
                    "open": float(mid["o"]),
                    "high": float(mid["h"]),
                    "low": float(mid["l"]),
                    "close": float(mid["c"]),
                    "volume": float(c["volume"])
                })
            return candles
        except Exception as e:
            print(f"Oanda Error: {e}")
            return []

    def get_current_price(self, symbol: str) -> float:
        oanda_symbol = symbol.replace("/", "_")
        url = f"{self.base_url}/accounts/{self.account_id}/pricing"
        params = {"instruments": oanda_symbol}
        try:
            response = requests.get(url, headers=self.headers, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            for price in data.get("prices", []):
                return (float(price["bids"][0]["price"]) + float(price["asks"][0]["price"])) / 2
        except Exception:
            return 0.0
