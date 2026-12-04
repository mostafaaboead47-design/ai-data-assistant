import pandas as pd


def add_indicators(df):
    out = df.copy()

    close = out["Close"]

    # Moving averages
    out["SMA20"] = close.rolling(20).mean()
    out["SMA50"] = close.rolling(50).mean()

    # RSI indicator
    delta = close.diff()

    gain = delta.clip(lower=0).rolling(14).mean()
    loss = (-delta.clip(upper=0)).rolling(14).mean()

    rs = gain / loss.replace(0, float("nan"))

    out["RSI14"] = 100 - (100 / (1 + rs))

    # MACD indicator
    ema12 = close.ewm(
        span=12,
        adjust=False
    ).mean()

    ema26 = close.ewm(
        span=26,
        adjust=False
    ).mean()

    out["MACD"] = ema12 - ema26

    out["MACD_SIGNAL"] = out["MACD"].ewm(
        span=9,
        adjust=False
    ).mean()

    return out
  
