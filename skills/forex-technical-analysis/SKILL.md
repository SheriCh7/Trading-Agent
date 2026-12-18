---
name: forex-technical-analysis
description: Analyze Forex price structure, trend, support/resistance, volatility and multi-timeframe alignment using timestamped OHLC evidence without claiming predictive certainty.
---

# Forex Technical Analysis

## Inputs
Symbol, broker/source, UTC timestamp, timeframe and sufficient OHLC history. Volume must be labelled tick volume if that is what the feed supplies.

## Workflow
1. Confirm data quality and candle completion status.
2. Establish higher-timeframe context (for example H4/H1) before lower timeframe (M15) observations.
3. Describe market structure: swing highs/lows, trend/range, breaks and failed breaks.
4. Identify support/resistance as zones with the source candles and timestamps, not false precision.
5. Calculate indicators from closed data only; disclose settings.
6. For SMC concepts (BOS, CHoCH, FVG, order blocks), state the confirmation candle/time and whether the concept is retrospective.
7. Present bullish, bearish and neutral scenarios with trigger, invalidation and evidence; do not invent numeric probabilities.
8. State conflicting evidence and when no-trade is the correct conclusion.

## Output
Market state, timeframe map, key zones, evidence table, scenarios, invalidation, uncertainty and data caveats. Chart analysis is advisory only.
