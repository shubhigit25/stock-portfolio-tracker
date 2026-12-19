import numpy as np
import streamlit as st
import yfinance as yf


@st.cache_data(ttl=3600)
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