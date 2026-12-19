import pandas as pd
import pytest

from modules import calculations


def test_average_buy_price_is_weighted():
    trades = pd.DataFrame({
        "symbol": ["AAPL", "AAPL"],
        "quantity": [10, 30],
        "buy_price": [100, 140],
    })
    portfolio = calculations.build_portfolio(trades, {"AAPL": 150})
    assert portfolio.loc[0, "average_buy_price"] == 130

def test_portfolio_summary_totals():
    trades = pd.DataFrame({
        "symbol": ["AAPL", "AAPL", "TCS.NS"],
        "quantity": [10, 30, 5],
        "buy_price": [100, 140, 3500],
    })
    portfolio = calculations.build_portfolio(trades, {"AAPL": 150, "TCS.NS": 3600})
    summary = calculations.portfolio_summary(portfolio)

    assert summary["total_invested"] == 22700
    assert summary["current_value"] == 24000
    assert summary["pnl"] == 1300
    assert summary["return_pct"] == pytest.approx(5.7268, abs=0.001)