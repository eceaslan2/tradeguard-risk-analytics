import numpy as np
import pandas as pd
import pytest
from tradeguard.core import generate_trades, quality_report, flag_large_trades, historical_risk


def test_reproducible():
    pd.testing.assert_frame_equal(generate_trades(50, 5), generate_trades(50, 5))


def test_invalid_size():
    with pytest.raises(ValueError):
        generate_trades(0)


def test_quality():
    df = generate_trades(3)
    df.loc[1, "trade_id"] = df.loc[0, "trade_id"]
    df.loc[2, "quantity"] = -1
    assert quality_report(df)["duplicate_trade_ids"] == 1
    assert quality_report(df)["invalid_quantities"] == 1


def test_alerts():
    df = flag_large_trades(generate_trades(100))
    assert "notional" in df
    assert df["large_trade_alert"].sum() >= 1


def test_reject_bad_trade():
    df = generate_trades(5)
    df.loc[0, "price"] = -5
    with pytest.raises(ValueError):
        flag_large_trades(df)


def test_risk():
    result = historical_risk(np.linspace(-.1, .1, 100))
    assert np.isfinite(result["var"])
    assert result["expected_shortfall"] >= result["var"]
