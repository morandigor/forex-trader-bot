import sqlite3
import json
import os
from typing import Dict, Any, Optional
from datetime import datetime
from app.config import settings

class Storage:
    def __init__(self):
        self.db_path = os.path.join(settings.DATA_DIR, "bot_state.db")
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS kv_store (
                key TEXT PRIMARY KEY,
                value TEXT,
                updated_at TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()

    def set(self, key: str, value: Any):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        json_val = json.dumps(value)
        cursor.execute('''
            INSERT OR REPLACE INTO kv_store (key, value, updated_at)
            VALUES (?, ?, ?)
        ''', (key, json_val, datetime.utcnow()))
        conn.commit()
        conn.close()

    def get(self, key: str) -> Optional[Any]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT value FROM kv_store WHERE key = ?', (key,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return json.loads(row[0])
        return None

    # Helper methods for specific state
    def get_last_candle(self):
        return self.get("last_candle")

    def set_last_candle(self, candle):
        self.set("last_candle", candle)

    def get_asian_range(self):
        return self.get("asian_range")

    def set_asian_range(self, range_data):
        self.set("asian_range", range_data)

    def get_last_signal(self):
        return self.get("last_signal")

    def set_last_signal(self, signal):
        self.set("last_signal", signal)

    def get_daily_count(self):
        return self.get("daily_count") or 0

    def set_daily_count(self, count):
        self.set("daily_count", count)

    def get_market_status(self):
        return self.get("market_status")

    def set_market_status(self, status):
        self.set("market_status", status)

    def get_open_trade(self):
        return self.get("open_trade")

    def set_open_trade(self, trade):
        self.set("open_trade", trade)

storage = Storage()
