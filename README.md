# 📈 Stock Portfolio Tracker

A Python-based application to manage stock investments,
track portfolio performance, and visualize financial data.

🔗 **Live demo:** [https://stock-portfolio-tracker-jiya.streamlit.app/](https://stock-portfolio-tracker-jiya.streamlit.app/)

> The demo is public and shared between visitors, and its data may reset when the server restarts. Please use sample trades only.

## 📸 Screenshots

### Dashboard and holdings
![Holdings](screenshots/01-holdings.png)

### Allocation and profit/loss charts
![Charts](screenshots/02-charts.png)

### Price history
![Price history](screenshots/03-price-history.png)

### Risk analytics
![Analytics](screenshots/04-analytics.png)

## 🚀 Features
- Add and remove stock trades, including fractional shares and multiple buys of the same stock
- Live prices from Yahoo Finance (US stocks like `AAPL` and Indian stocks like `TCS.NS`)
- Dashboard cards for total invested, current value, profit/loss and return %
- Weighted average buy price per holding
- Interactive Plotly charts: portfolio allocation, profit/loss per stock, and 1-year price history
- Risk analytics: annualized volatility for each holding
- Trades stored in a local SQLite database
- Price caching to avoid repeated API calls
- Unit tests for the calculation logic (pytest)

## 🛠️ Technologies Used
- Python
- Streamlit
- Pandas
- Plotly
- SQLite

## ▶️ Getting Started

1. Clone the repository
   ```bash
   git clone https://github.com/shubhigit25/stock-portfolio-tracker.git
   cd stock-portfolio-tracker
   ```

2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Run the app
   ```bash
   streamlit run app.py
   ```

The SQLite database is created automatically on first run.

## 🧪 Running the Tests

```bash
python -m pytest
```
## 🗂️ Project Structure

```
stock-portfolio-tracker/
├── app.py                 # Streamlit UI (no business logic)
├── modules/
│   ├── database.py        # SQLite: create table, add, list, delete trades
│   ├── prices.py          # Live prices and ticker validation (yfinance)
│   ├── calculations.py    # Holdings, average price, profit/loss, totals
│   ├── charts.py          # Plotly charts
│   └── analytics.py       # Annualized volatility (NumPy)
├── tests/
│   └── test_calculations.py
├── screenshots/
├── requirements.txt
└── README.md
```

The UI layer only displays data. All database, price and calculation logic lives in separate modules, which makes each part easy to test and change.


## 🔮 Future Scope
- Sell transactions with realized and unrealized profit/loss
- Benchmark comparison against an index (for example Nifty 50 or S&P 500)
- Portfolio value over time chart
- Stock price alerts
- CSV import and export of trades
- Live deployment on Streamlit Community Cloud