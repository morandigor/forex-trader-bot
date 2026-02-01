import json
import os
from datetime import datetime, timedelta
from typing import List, Dict
from app.config import settings
from app.providers.news_base import NewsProvider
import pytz

class ManualNewsProvider(NewsProvider):
    def __init__(self):
        self.file_path = settings.MANUAL_CALENDAR_PATH
        self.events = self._load_events()

    def _load_events(self) -> List[Dict]:
        if not os.path.exists(self.file_path):
            return []
        try:
            with open(self.file_path, 'r') as f:
                data = json.load(f)
                # Parse dates
                events = []
                for event in data:
                    # Format "YYYY-MM-DD HH:MM"
                    dt = datetime.strptime(event['time'], "%Y-%m-%d %H:%M")
                    # Assume events are in London time or UTC? User said 00:00-06:00 London for range.
                    # Usually calendar is UTC. Let's assume UTC.
                    dt = dt.replace(tzinfo=pytz.UTC)
                    event['dt'] = dt
                    events.append(event)
                return events
        except Exception as e:
            print(f"Error loading calendar: {e}")
            return []

    def is_news_event(self, timestamp: datetime, symbol: str, buffer_minutes: int = 30) -> bool:
        # Filter for high impact and USD (since XAUUSD)
        # Assuming symbol 'XAU/USD' involves USD.
        
        # Refresh events if file changed? For now, load once or reload periodically.
        # Let's reload to be safe if file is updated manually.
        self.events = self._load_events()
        
        if not self.events:
            return True # Conservative mode: if no calendar, assume risk? 
            # User said: "Se calendário falhar: modo conservador (sem sinais)."
            # So if file missing, return True (block trading)? 
            # Or if check fails? 
            # Logic: is_news_event returns True if there IS news, so we should BLOCK.
            # If calendar fails (file not found), we should probably block.
        
        relevant_currencies = ['USD'] 
        
        for event in self.events:
            if event.get('currency') in relevant_currencies and event.get('impact') == 'high':
                diff = abs((event['dt'] - timestamp).total_seconds() / 60)
                if diff <= buffer_minutes:
                    return True
        return False
