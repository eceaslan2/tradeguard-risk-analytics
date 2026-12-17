"""Local SQLite persistence for reproducible investigation runs."""
from __future__ import annotations
import sqlite3
import pandas as pd
from tradeguard.core import quality_report

def save_trades(trades: pd.DataFrame, db_path: str) -> int:
    """Persist validated trades; duplicate IDs fail rather than overwrite."""
    report = quality_report(trades)
    if any(report[k] for k in ("missing_values", "duplicate_trade_ids", "invalid_quantities", "invalid_prices", "invalid_sides")):
        raise ValueError("Cannot persist invalid trades")
    frame = trades.copy()
    frame["timestamp"] = pd.to_datetime(frame["timestamp"], utc=True).dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    with sqlite3.connect(db_path) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS trades (trade_id TEXT PRIMARY KEY, timestamp TEXT NOT NULL, symbol TEXT NOT NULL, side TEXT NOT NULL, quantity REAL NOT NULL, price REAL NOT NULL)")
        frame[["trade_id", "timestamp", "symbol", "side", "quantity", "price"]].to_sql("incoming", conn, if_exists="replace", index=False)
        try:
            conn.execute("INSERT INTO trades SELECT trade_id, timestamp, symbol, side, quantity, price FROM incoming")
        finally:
            conn.execute("DROP TABLE incoming")
    return len(frame)

def load_trades(db_path: str) -> pd.DataFrame:
    with sqlite3.connect(db_path) as conn:
        frame = pd.read_sql_query("SELECT * FROM trades ORDER BY timestamp, trade_id", conn)
    frame["timestamp"] = pd.to_datetime(frame["timestamp"], utc=True)
    return frame
