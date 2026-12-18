---
name: forex-pair-stat-arb
description: Research relative-value and mean-reversion hypotheses across Forex pairs using correlation, cointegration, spread stability and transaction-cost-aware tests.
---

# Forex Pair Statistical-Arbitrage Research

## Important distinction
Forex pairs share currencies and are not independent assets. Correlation alone is not cointegration and does not establish a durable trading edge.

## Workflow
1. Define a liquid, broker-supported pair universe and aligned UTC sampling.
2. Use synchronized mid-price or log-price series for research; preserve bid/ask for execution-cost evaluation.
3. Check missingness, non-synchronous candles, outliers and structural breaks.
4. Estimate rolling correlation only as a descriptive filter.
5. Test cointegration on appropriate price/log-price series and report test assumptions and p-values.
6. Estimate hedge ratio using training data only; do not fit on the full sample.
7. Evaluate spread stationarity, half-life stability and regime dependence.
8. Use walk-forward/out-of-sample tests and include spread, commission, swap, slippage and financing.
9. Test exposure to shared currencies, USD factor and sudden correlation breakdown.
10. Reject if relationship is unstable, sample too small or costs erase the edge.

## Output
Pair candidates, data window, tests, hedge ratio, diagnostics, cost model, stress results and reject/continue decision. Research only; no auto execution.
