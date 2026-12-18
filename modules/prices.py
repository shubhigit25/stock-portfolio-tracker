import yfinance as yf
import streamlit as st


def symbol_is_valid(symbol):
    try:
        history = yf.Ticker(symbol).history(period="5d")
        return not history.empty
    except Exception:
        return False


@st.cache_data(ttl=300)
def get_current_prices(symbols):
    result = {}
    for symbol in symbols:
        try:
            history = yf.Ticker(symbol).history(period="5d")
            if history.empty:
                result[symbol] = None
            else:
                result[symbol] = float(history["Close"].iloc[-1])
        except Exception:
            result[symbol] = None
    return result