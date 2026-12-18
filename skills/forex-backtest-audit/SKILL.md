---
name: forex-backtest-audit
description: Audit Forex strategy backtests for look-ahead bias, data leakage, realistic bid/ask execution, fees, swaps, slippage, overfitting, sample size and out-of-sample robustness.
---

# Forex Backtest Audit

## Required evidence
Strategy specification and version; raw data provenance; symbol/timeframe; date range; execution model; spread, commission, swap and slippage; parameter search history; trade list; equity curve; train/validation/test split.

## Audit checklist
1. Verify chronological splits; never randomly shuffle time series.
2. Ensure indicators and SMC structures are computed only from information available at the decision timestamp.
3. Confirm signal uses closed candles unless intrabar logic is explicitly modelled.
4. Test bid/ask side correctly: buys enter ask/exit bid; sells enter bid/exit ask, subject to broker execution rules.
5. Include variable spread, commission, swaps/financing, slippage, rejected orders and realistic stop/limit fill rules.
6. Check duplicate signals, overlapping trades, timezone errors, survivorship/data selection bias and missing bars.
7. Compare in-sample, validation and untouched out-of-sample results.
8. Review parameter sensitivity, walk-forward windows, Monte Carlo/trade-order resampling and regime splits.
9. Report trade count, expectancy in R, profit factor, max drawdown, exposure, average holding time and cost contribution.
10. Include failed/flat strategies; do not hide them.

## Output
PASS / WARN / FAIL with evidence, severity, reproducibility details and required fixes. Do not label a strategy profitable based on one backtest. No skill can promote a strategy to live.
