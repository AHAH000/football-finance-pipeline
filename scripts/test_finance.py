import yfinance as yf
import pandas as pd

# Stock tickers for publicly listed football clubs
clubs = {
    "Manchester United": "MANU",
    "Juventus":          "JUVE.MI",
    "Borussia Dortmund": "BVB.DE",
    "Ajax":              "AJAX.AS"
}

for club, ticker in clubs.items():
    stock = yf.Ticker(ticker)
    hist = stock.history(period="1mo")
    if not hist.empty:
        latest = hist["Close"].iloc[-1]
        print(f"{club}: ${latest:.2f}")
    else:
        print(f"{club}: No data found")