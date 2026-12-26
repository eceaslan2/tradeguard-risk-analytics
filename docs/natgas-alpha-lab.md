# NatGas Alpha Lab
**Ece Aslan · Ongoing quantitative research · December 2026**

How much of a natural gas strategy’s performance comes from the exit decision? I started with a practical question. If a position is profitable after a few hours, should I take some profit or leave the full position open for a move that could last several days?

This is a separate project from [TradeGuard](../README.md). I keep the implementation and trade ledger private. This note reports aggregate research findings and the assumptions behind them.

## One experiment, 80 matched entries

I replayed the same 80 entries using 15-minute Dukascopy natural gas CFD bid and ask data. Entry dates span October 2019 to December 2026. I matched the entry identifiers across variants so changes in trade selection would not explain the differences.

At the earlier of four hours after entry and 16:00 New York time, the hybrid rule checks price movement and hourly trend. A position can continue if either supports the trade. For profitable extensions, I compared keeping the full position with two ways of taking profit early.

| Exit rule | Final simulated balance from €1,000 | Maximum drawdown at 15-minute closes |
| --- | ---: | ---: |
| Keep the full position | €1,448.76 | 2.27% |
| Close half | €1,383.70 | 1.97% |
| Vary the fraction using trend strength and momentum | €1,415.43 | 2.07% |

**The adaptive rule changed 25 outcomes.** Measured in units of initial trade risk after estimated costs, 11 improved and 14 deteriorated. The remaining 55 were unchanged. Compared with holding the full position, the adaptive rule gave up €33.33 to reduce measured drawdown by about 0.20 percentage points.

I retained the simpler hybrid rule as a research benchmark. The drawdown difference is small enough that the way I measure risk matters. Sampling only completed trades put all three drawdowns near 1.38%.

## What could overturn this result?

- **Execution.** The replay assumes fills at decision closes, proportional fees and estimated financing. A minimum ticket fee would make partial exits more expensive.
- **Risk measurement.** The 15-minute equity series includes open positions but misses intrabar extremes.
- **Selection.** I reused these observations during development. The results are cumulative simulations on a small selected sample. They cannot establish future profitability.

## Current work

I am testing whether projected turning windows improve on a simple half-cycle baseline. I record when each peak becomes observable so a later revision cannot silently improve an earlier forecast. For storage and weather, I require releases and forecast revisions available before the decision. Missing historical forecasts remain a coverage limitation.

A separate frozen model runs in delayed paper simulation. I keep its observations separate from these development experiments.
