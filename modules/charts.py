import plotly.express as px
import yfinance as yf


def allocation_pie(portfolio):
    priced = portfolio.dropna(subset=["current_value"])
    fig = px.pie(
        priced,
        names="symbol",
        values="current_value",
        title="Portfolio allocation (by current value)",
    )
    return fig
def pnl_bar(portfolio):
    priced = portfolio.dropna(subset=["profit_loss"]).copy()
    priced["result"] = ["Profit" if x >= 0 else "Loss" for x in priced["profit_loss"]]
    fig = px.bar(
        priced,
        x="symbol",
        y="profit_loss",
        color="result",
        color_discrete_map={"Profit": "green", "Loss": "red"},
        title="Profit / Loss per stock",
    )
    return fig
def price_history_chart(symbol, period="1y"):
    try:
        history = yf.Ticker(symbol).history(period=period).reset_index()
    except Exception:
        history = None

    if history is None or history.empty:
        return px.line(title=f"No price data available for {symbol}")

    return px.line(
        history,
        x="Date",
        y="Close",
        title=f"{symbol} price history ({period})",
    )