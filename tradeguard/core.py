"""Synthetic trading data, validation, anomaly alerts and historical risk."""
import numpy as np
import pandas as pd

REQUIRED = ("trade_id", "symbol", "side", "quantity", "price")


def generate_trades(n=500, seed=42):
    if n < 1:
        raise ValueError("n must be positive")
    rng = np.random.default_rng(seed)
    symbols = rng.choice(["NG", "ES", "NQ", "CL"], size=n)
    base = {"NG": 3.5, "ES": 5500., "NQ": 19000., "CL": 75.}
    return pd.DataFrame({
        "trade_id": [f"T{i:06d}" for i in range(n)],
        "timestamp": pd.date_range("2026-01-01", periods=n, freq="min", tz="UTC"),
        "symbol": symbols,
        "side": rng.choice(["BUY", "SELL"], size=n),
        "quantity": rng.integers(1, 25, size=n),
        "price": np.round(np.array([base[s] for s in symbols]) * rng.lognormal(0, .015, n), 4),
    })


def quality_report(df):
    missing = set(REQUIRED) - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    q = pd.to_numeric(df["quantity"], errors="coerce")
    p = pd.to_numeric(df["price"], errors="coerce")
    return {
        "rows": len(df),
        "missing_values": int(df[list(REQUIRED)].isna().any(axis=1).sum()),
        "duplicate_trade_ids": int(df["trade_id"].duplicated().sum()),
        "invalid_quantities": int((q.isna() | ~np.isfinite(q) | (q <= 0)).sum()),
        "invalid_prices": int((p.isna() | ~np.isfinite(p) | (p <= 0)).sum()),
        "invalid_sides": int((~df["side"].isin(["BUY", "SELL"])).sum()),
    }


def flag_large_trades(df, quantile=.99):
    if not 0 < quantile < 1:
        raise ValueError("quantile must be between zero and one")
    report = quality_report(df)
    if report["invalid_quantities"] or report["invalid_prices"]:
        raise ValueError("Invalid quantity or price")
    result = df.copy()
    result["notional"] = result["quantity"].astype(float) * result["price"].astype(float)
    result["large_trade_alert"] = result["notional"] >= result["notional"].quantile(quantile)
    return result


def historical_risk(returns, confidence=.95):
    if not 0 < confidence < 1:
        raise ValueError("confidence must be between zero and one")
    values = np.asarray(returns, dtype=float)
    if values.ndim != 1 or len(values) < 20 or not np.isfinite(values).all():
        raise ValueError("At least 20 finite returns required")
    losses = -values
    var = float(np.quantile(losses, confidence))
    tail = losses[losses >= var]
    return {"var": max(var, 0.), "expected_shortfall": max(float(tail.mean()), 0.)}
