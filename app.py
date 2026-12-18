"""Stock Portfolio Tracker - Streamlit UI.

This file only handles the user interface. All logic lives in modules:

    database.py      init_db(), add_trade(...), delete_trade(trade_id), get_trades()
    prices.py        symbol_is_valid(symbol), get_current_prices(symbols)
    calculations.py  build_portfolio(trades_df, prices), portfolio_summary(portfolio_df)
    charts.py        allocation_pie(portfolio_df), pnl_bar(portfolio_df),
                     price_history_chart(symbol)

Run with:  streamlit run app.py
"""

from datetime import date

import streamlit as st

from modules import calculations, charts, database, prices

# ---------------------------------------------------------------- page setup
st.set_page_config(page_title="Stock Portfolio Tracker", page_icon="📈", layout="wide")
st.title("📈 Stock Portfolio Tracker")

# Streamlit reruns this whole script on every interaction,
# so init_db() must be safe to call repeatedly (use CREATE TABLE IF NOT EXISTS).
database.init_db()


# ------------------------------------------------------------------- sidebar
with st.sidebar:
    st.header("Add a trade")

    with st.form("add_trade_form", clear_on_submit=True):
        symbol = st.text_input("Ticker symbol", placeholder="AAPL or RELIANCE.NS")
        quantity = st.number_input("Quantity", min_value=0.0, step=1.0)
        buy_price = st.number_input("Buy price per share", min_value=0.0, step=0.5)
        trade_date = st.date_input("Trade date", value=date.today(), max_value=date.today())
        submitted = st.form_submit_button("Add to portfolio")

    if submitted:
        symbol = symbol.strip().upper()
        if not symbol:
            st.error("Please enter a ticker symbol.")
        elif quantity <= 0 or buy_price <= 0:
            st.error("Quantity and buy price must be greater than zero.")
        elif not prices.symbol_is_valid(symbol):
            st.error(f"Could not find price data for '{symbol}'. Check the ticker.")
        else:
            database.add_trade(symbol, quantity, buy_price, trade_date.isoformat())
            st.success(f"Added {quantity:g} x {symbol}")
            st.rerun()

    st.divider()
    st.header("Remove a trade")

    trades = database.get_trades()  # DataFrame: id, symbol, quantity, buy_price, trade_date
    if trades.empty:
        st.caption("No trades to remove.")
    else:
        labels = {
            row.id: f"{row.symbol} | {row.quantity:g} @ {row.buy_price:.2f} | {row.trade_date}"
            for row in trades.itertuples()
        }
        trade_to_delete = st.selectbox(
            "Select a trade", options=list(labels.keys()), format_func=lambda i: labels[i]
        )
        if st.button("Delete selected trade"):
            database.delete_trade(trade_to_delete)
            st.rerun()



trades = database.get_trades()

if trades.empty:
    st.info("Your portfolio is empty. Add your first trade from the sidebar.")
    st.stop()  # nothing below makes sense without data

# Fetch live prices (prices.py should cache these, e.g. with st.cache_data(ttl=...))
symbols = sorted(trades["symbol"].unique().tolist())
current_prices = prices.get_current_prices(symbols)  # dict: {"AAPL": 190.5, ...}

missing = [s for s in symbols if current_prices.get(s) is None]
if missing:
    st.warning(f"Could not fetch live prices for: {', '.join(missing)}")

portfolio = calculations.build_portfolio(trades, current_prices)
summary = calculations.portfolio_summary(portfolio)  # dict with the keys used below

# ---- metric cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Invested", f"{summary['total_invested']:,.2f}")
c2.metric("Current Value", f"{summary['current_value']:,.2f}")
c3.metric(
    "Profit / Loss",
    f"{summary['pnl']:,.2f}",
    delta=f"{summary['return_pct']:.2f}%",
)
c4.metric("Holdings", len(portfolio))

if st.button("🔄 Refresh prices"):
    st.cache_data.clear()
    st.rerun()

# ---- tabs
tab_holdings, tab_charts, tab_history = st.tabs(["Holdings", "Charts", "Price history"])

with tab_holdings:
    st.subheader("Your holdings")
    st.dataframe(portfolio, hide_index=True)

    st.subheader("All trades")
    st.dataframe(trades, hide_index=True)

with tab_charts:
    left, right = st.columns(2)
    with left:
        st.plotly_chart(charts.allocation_pie(portfolio))
    with right:
        st.plotly_chart(charts.pnl_bar(portfolio))

with tab_history:
    chosen = st.selectbox("Choose a stock", symbols)
    st.plotly_chart(charts.price_history_chart(chosen))