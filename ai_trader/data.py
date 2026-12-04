
import yfinance as yf

def fetch_history(symbol, period="6mo", interval="1d"):
    ticker = yf.Ticker(symbol)

    df = ticker.history(
        period=period,
        interval=interval,
        auto_adjust=True
    )

    if df is None or df.empty:
        raise ValueError(
            f"No market data available for {symbol}"
        )

    return df.dropna()
  
