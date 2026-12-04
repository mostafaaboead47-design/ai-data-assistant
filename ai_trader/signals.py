def analyze(last_row):

    required = [
        "Close",
        "SMA20",
        "SMA50",
        "RSI14",
        "MACD",
        "MACD_SIGNAL"
    ]

    for key in required:
        if key not in last_row or last_row[key] != last_row[key]:
            return {
                "signal": "WAIT",
                "reason": "Insufficient indicator history"
            }

    bullish = (
        last_row["Close"] > last_row["SMA20"]
        and last_row["SMA20"] > last_row["SMA50"]
    )

    bearish = (
        last_row["Close"] < last_row["SMA20"]
        and last_row["SMA20"] < last_row["SMA50"]
    )

    momentum_up = (
        last_row["MACD"] > last_row["MACD_SIGNAL"]
    )

    rsi = last_row["RSI14"]

    if bullish and momentum_up and 45 <= rsi <= 68:
        return {
            "signal": "PAPER_BUY_CANDIDATE",
            "reason": "Trend and momentum are positive"
        }

    if bearish and not momentum_up and 32 <= rsi <= 55:
        return {
            "signal": "PAPER_SELL_CANDIDATE",
            "reason": "Trend and momentum are negative"
        }

    return {
        "signal": "WAIT",
        "reason": "Conditions are not aligned"
    }
  
