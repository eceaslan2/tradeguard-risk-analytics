"""Explainable investigation alerts for synthetic executions."""
from __future__ import annotations
import pandas as pd
from tradeguard.core import flag_large_trades, quality_report

def investigate(trades: pd.DataFrame, quantile: float = 0.99) -> pd.DataFrame:
    """Return traceable large-notional alerts; not evidence of misconduct."""
    report = quality_report(trades)
    if any(report[k] for k in ("missing_values", "duplicate_trade_ids", "invalid_quantities", "invalid_prices", "invalid_sides")):
        raise ValueError("Input fails data-quality checks; resolve issues before investigation")
    flagged = flag_large_trades(trades, quantile)
    out = flagged.loc[flagged["large_trade_alert"], ["trade_id", "timestamp", "symbol", "side", "quantity", "price", "notional"]].copy()
    out["alert_type"] = "LARGE_NOTIONAL"
    out["reason"] = "Trade notional meets or exceeds the sample quantile threshold"
    return out.sort_values(["notional", "trade_id"], ascending=[False, True]).reset_index(drop=True)
