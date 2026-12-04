AI-TRADER/
│
├── main.py
├── config.json
├── requirements.txt
│
└── ai_trader/
    ├── __init__.py
    ├── app.py       ←
import json
from pathlib import Path

from .data import fetch_history
from .indicators import add_indicators
from .signals import analyze
from .risk import position_size
from .paper import PaperAccount


def run():
    config = json.loads(
        Path("config.json").read_text(encoding="utf-8")
    )

    account = PaperAccount(config["starting_cash"])

    print("\n=== AI TRADER ===")
    print("PAPER / ANALYSIS MODE")
    print("No real orders will be sent.\n")

    for symbol in config["symbols"]:
        try:
            history = fetch_history(
                symbol,
                config["period"],
                config["interval"]
            )

            enriched = add_indicators(history).dropna()

            if enriched.empty:
                print(f"{symbol}: Not enough history.")
                continue

            row = enriched.iloc[-1]
            result = analyze(row)

            price = float(row["Close"])
            stop = price * 0.98

            units = position_size(
                account.cash,
                price,
                stop,
                config["risk_per_trade_pct"]
            )

            print(f"\nMarket: {symbol}")
            print(f"Price: {price:.4f}")
            print(f"RSI: {row['RSI14']:.2f}")
            print(f"Signal: {result['signal']}")
            print(f"Reason: {result['reason']}")
            print(f"Estimated units: {units:.6f}")

        except Exception as exc:
            print(f"{symbol}: ERROR — {exc}")

    print("\nPaper account:", account.summary())
    print("\nAnalysis completed.")
    print("No real trades executed.")


if __name__ == "__main__":
    run()
  
    ├── data.py
    ├── indicators.py
    ├── signals.py
    ├── risk.py
    └── paper.py
