# TradeGuard — Trading Surveillance & Risk Analytics

An educational, reproducible trading analytics MVP built with Python, pandas, NumPy, SQLite, Streamlit and pytest. Uses **synthetic executions only**.

## Features
- Seeded synthetic trade generator for NG, ES, NQ and CL.
- Data-quality reporting: missing values, duplicate IDs, invalid sides, quantities and prices.
- Explainable large-notional investigation alerts, linked to trade IDs and downloadable as CSV.
- SQLite persistence with primary-key enforcement and round-trip tests.
- Historical 95% Value-at-Risk and Expected Shortfall using independently simulated returns.
- Interactive Streamlit dashboard, Dockerfile, and GitHub Actions tests.

## Run locally
Requires Python 3.10+.

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
streamlit run app.py
```

## Docker
```bash
docker build -t tradeguard .
docker run --rm -p 8501:8501 tradeguard
```
Visit http://localhost:8501.

## Python usage
```python
from tradeguard.core import generate_trades, quality_report
from tradeguard.investigations import investigate
from tradeguard.storage import save_trades, load_trades

trades = generate_trades(500, seed=42)
print(quality_report(trades))
print(investigate(trades).head())
save_trades(trades, "trades.sqlite")
print(len(load_trades("trades.sqlite")))
```

## Methodology and limitations
- The investigation engine flags notional values above the chosen **sample** quantile. This is a screening heuristic, not a market-abuse classifier.
- Prices and quantities are synthetic; their product is a demonstration notional proxy, **not** reliable exchange-traded contract exposure.
- Historical VaR/Expected Shortfall are measured in return units on a separate simulated return series, not the transaction book. They are illustrative rather than validated forecasts.
- No production authentication, live data ingestion, backtesting, compliance certification, or operational SLAs are provided.

## Structure
- `tradeguard/core.py`: synthetic data, validation and risk
- `tradeguard/investigations.py`: investigation alerts
- `tradeguard/storage.py`: SQLite storage
- `app.py`: dashboard and CSV export
- `tests/`: automated tests
- `.github/workflows/ci.yml`: CI

## Roadmap
Venue-specific trade economics, P&L reconciliation, per-instrument thresholds, alert case management, real market feeds, profiling and load tests.
