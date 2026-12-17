"""Run with: streamlit run app.py"""
import numpy as np
import streamlit as st
from tradeguard.core import generate_trades, quality_report, flag_large_trades, historical_risk

st.set_page_config(page_title="TradeGuard", layout="wide")
st.title("TradeGuard | Trading Surveillance & Risk Analytics")
st.caption("Educational synthetic-data demonstration; alerts are not evidence of misconduct.")
n = st.sidebar.slider("Transactions", 100, 5000, 500, step=100)
trades = generate_trades(n)
flagged = flag_large_trades(trades)
quality = quality_report(trades)
a, b, c = st.columns(3)
a.metric("Transactions", quality["rows"])
b.metric("Large-trade alerts", int(flagged["large_trade_alert"].sum()))
c.metric("Data-quality issues", sum(v for k, v in quality.items() if k != "rows"))
st.subheader("Flagged transactions")
st.dataframe(flagged.loc[flagged["large_trade_alert"]], use_container_width=True)
st.subheader("Historical risk illustration")
rng = np.random.default_rng(42)
risk = historical_risk(rng.normal(.0002, .015, size=500))
st.write(f"95% historical VaR: {risk['var']:.2%} of return")
st.write(f"95% historical Expected Shortfall: {risk['expected_shortfall']:.2%} of return")
st.caption("Risk uses simulated returns independent of the transaction sample.")
