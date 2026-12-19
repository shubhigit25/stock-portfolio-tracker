import numpy as np
import yfinance as yf


def annual_volatility(symbol, period="1y"):
    try:
        history = yf.Ticker(symbol).history(period=period)
    except Exception:
        return None

    if history.empty:
        return None

    returns = history["Close"].pct_change().dropna()
    if len(returns) < 2:
        return None

    return float(returns.std() * np.sqrt(252))