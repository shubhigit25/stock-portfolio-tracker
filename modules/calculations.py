import pandas as pd


def build_portfolio(trades, prices):
    trades = trades.copy()
    trades["invested"] = trades["quantity"] * trades["buy_price"]

    holdings = trades.groupby("symbol")[["quantity", "invested"]].sum().reset_index()
    holdings = holdings.rename(
        columns={"quantity": "total_quantity", "invested": "total_invested"}
    )

    holdings["average_buy_price"] = holdings["total_invested"] / holdings["total_quantity"]
    holdings["current_price"] = holdings["symbol"].map(prices)
    holdings["current_value"] = holdings["total_quantity"] * holdings["current_price"]
    holdings["profit_loss"] = holdings["current_value"] - holdings["total_invested"]
    holdings["return_percentage"] = holdings["profit_loss"] / holdings["total_invested"] * 100

    return holdings[
        [
            "symbol",
            "total_quantity",
            "average_buy_price",
            "total_invested",
            "current_price",
            "current_value",
            "profit_loss",
            "return_percentage",
        ]
    ]
def portfolio_summary(portfolio):
    total_invested = float(portfolio["total_invested"].sum())

    priced = portfolio.dropna(subset=["current_price"])
    priced_invested = float(priced["total_invested"].sum())
    current_value = float(priced["current_value"].sum())
    pnl = current_value - priced_invested

    return_pct = pnl / priced_invested * 100 if priced_invested > 0 else 0.0

    return {
        "total_invested": total_invested,
        "current_value": current_value,
        "pnl": pnl,
        "return_pct": return_pct,
    }