---
name: forex-performance-review
description: Produce weekly and monthly Forex performance reviews from closed trade records, separating expectancy, drawdown, execution costs, strategy versions and process adherence.
---

# Forex Performance Review

## Metrics
Trade count, win/loss/breakeven, net P&L, expectancy in currency and R, profit factor, average win/loss, max drawdown and duration, consecutive losses, exposure, holding time, MAE/MFE, spread/commission/swap/slippage contribution.

## Grouping
Review by symbol, session, strategy/version, setup, timeframe, regime, exit reason and rule-adherence tag. Suppress conclusions when group sample is too small.

## Workflow
1. Use closed trades for realized headline metrics; report open positions separately.
2. Deduplicate by immutable trade ID.
3. Reconcile fills, partial exits, fees and swaps.
4. Compare actual execution costs with assumptions used in backtests.
5. Compare strategy versions only on comparable out-of-sample periods.
6. Include losing periods and missing records.
7. Produce process improvements separately from strategy changes.

## Output
Period, sample size, headline metrics, drawdown, cost analysis, breakdowns, notable exceptions, lessons and next review actions. Metrics are descriptive, not a forecast.
