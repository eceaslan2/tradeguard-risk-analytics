# TradeGuard

**Development recorded since:** 17 December 2026 · **Public repository created:** 17 December 2026 · **Status:** Research prototype

**Trading surveillance and risk analytics · Ece Aslan**

[Run the dashboard](#run-locally) · [Inspect the alert logic](tradeguard/investigations.py) · [Read my separate NatGas Alpha Lab study](docs/natgas-alpha-lab.md)

How would an analyst trace an unusual execution back to the data that triggered an alert? TradeGuard generates synthetic executions, checks their quality and returns a ranked investigation queue with trade IDs and an explanation for every flag.

**Python · pandas · NumPy · SQLite · Streamlit · pytest**

## Follow one alert

1. [Generate and validate executions](tradeguard/core.py) for NG, ES, NQ and CL. Duplicate IDs or invalid prices stop the investigation before ranking.
2. [Rank trades](tradeguard/investigations.py) by quantity × price. The default screen includes values at or above the sample’s 99th percentile. Ties can flag more than 1% of the sample.
3. [Inspect the dashboard](app.py), download the flagged rows and use the original trade ID to look up the execution in [SQLite](tradeguard/storage.py).

**Why the threshold matters.** A pooled threshold can favor high-priced instruments. Two trades with equal quantities can have very different price scales and contract multipliers. A useful next test is to compare alert rates by symbol before and after applying contract specifications.

The dashboard also illustrates 95% historical VaR and Expected Shortfall on an independent simulated return series. All executions are synthetic.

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
- The investigation engine flags notional values at or above the chosen **sample** quantile. This is a screening heuristic, not a market-abuse classifier.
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
