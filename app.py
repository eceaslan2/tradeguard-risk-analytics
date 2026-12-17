"""Run with: streamlit run app.py"""
import numpy as np
import streamlit as st
from tradeguard.core import generate_trades, quality_report, historical_risk
from tradeguard.investigations import investigate

st.set_page_config(page_title="TradeGuard", layout="wide")
st.title("TradeGuard | Trading Surveillance & Risk Analytics")
st.caption("Educational synthetic-data demonstration. Alerts are not evidence of misconduct.")
n = st.sidebar.slider("Synthetic transactions", 100, 5000, 500, step=100)
quantile = st.sidebar.slider("Alert threshold percentile", 90, 99, 99) / 100
trades = generate_trades(n)
alerts = investigate(trades, quantile)
quality = quality_report(trades)
a, b, c = st.columns(3)
a.metric("Transactions", quality["rows"])
b.metric("Investigation alerts", len(alerts))
c.metric("Data-quality findings", sum(v for k, v in quality.items() if k != "rows"))
st.subheader("Investigation alerts")
st.dataframe(alerts, use_container_width=True)
st.download_button("Download alert report (CSV)", alerts.to_csv(index=False), "tradeguard_alerts.csv", "text/csv")
st.subheader("Data-quality report")
st.json(quality)
st.subheader("Historical risk illustration")
rng = np.random.default_rng(42)
returns = rng.normal(.0002, .015, size=500)
risk = historical_risk(returns)
st.write(f"95% historical VaR: {risk['var']:.2%} of return")
st.write(f"95% historical Expected Shortfall: {risk['expected_shortfall']:.2%} of return")
st.line_chart(np.cumprod(1 + returns))
st.caption("Risk uses simulated returns independent of the transaction sample.")
