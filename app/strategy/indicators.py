from typing import List

def calculate_ema(values: List[float], period: int) -> List[float]:
    if len(values) < period:
        return []
    
    alpha = 2 / (period + 1)
    ema = [sum(values[:period]) / period]  # First EMA is SMA
    
    for price in values[period:]:
        ema.append((price * alpha) + (ema[-1] * (1 - alpha)))
    
    # Pad the beginning to match length of values? 
    # Usually we just want the aligned values. 
    # Let's return list of same length, with None for first period-1?
    # Or just the valid EMA values. 
    # For this bot, we mostly need the *last* EMA.
    return ema

def calculate_atr(highs: List[float], lows: List[float], closes: List[float], period: int) -> List[float]:
    if len(highs) < period + 1:
        return []
        
    tr_values = [highs[0] - lows[0]] # First TR
    for i in range(1, len(highs)):
        hl = highs[i] - lows[i]
        hc = abs(highs[i] - closes[i-1])
        lc = abs(lows[i] - closes[i-1])
        tr_values.append(max(hl, hc, lc))
        
    # ATR is usually smoothed TR (RMA or EMA)
    # Standard ATR uses RMA (Wilder's Smoothing) = 1/N
    # alpha = 1/period
    
    atr = [sum(tr_values[:period]) / period]
    for tr in tr_values[period:]:
        prev_atr = atr[-1]
        current_atr = (prev_atr * (period - 1) + tr) / period
        atr.append(current_atr)
        
    return atr
