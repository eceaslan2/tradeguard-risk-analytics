import sqlite3
import pytest
from tradeguard.core import generate_trades
from tradeguard.investigations import investigate
from tradeguard.storage import save_trades, load_trades

def test_investigations_traceable():
    trades = generate_trades(100)
    alerts = investigate(trades)
    assert len(alerts) >= 1
    assert set(alerts.trade_id).issubset(set(trades.trade_id))
    assert set(alerts.alert_type) == {"LARGE_NOTIONAL"}

def test_investigations_reject_duplicate():
    trades = generate_trades(10)
    trades.loc[1, "trade_id"] = trades.loc[0, "trade_id"]
    with pytest.raises(ValueError):
        investigate(trades)

def test_sqlite_roundtrip(tmp_path):
    db = str(tmp_path / "trades.sqlite")
    trades = generate_trades(20)
    assert save_trades(trades, db) == 20
    loaded = load_trades(db)
    assert len(loaded) == 20
    assert loaded.trade_id.tolist() == trades.trade_id.tolist()

def test_sqlite_duplicate_prevented(tmp_path):
    db = str(tmp_path / "trades.sqlite")
    trades = generate_trades(5)
    save_trades(trades, db)
    with pytest.raises(sqlite3.IntegrityError):
        save_trades(trades, db)
    assert len(load_trades(db)) == 5
