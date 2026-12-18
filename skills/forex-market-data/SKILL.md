---
name: forex-market-data
description: Validate Forex market data before analysis or backtesting, including timestamps, OHLC integrity, missing bars, bid/ask spreads, symbol metadata, freshness and source provenance.
---

# Forex Market Data Quality

## Purpose
Prevent bad or mismatched market data from entering indicators, backtests or demo monitoring.

## Inputs
- OHLC or tick records with symbol, timeframe and timestamps.
- Bid/ask fields where available.
- Source name, download time, timezone and symbol metadata.
- Expected trading calendar/session assumptions.

## Workflow
1. Preserve raw source files unchanged; write normalized copies separately.
2. Normalize timestamps to UTC and record the original timezone.
3. Check monotonic timestamps, duplicates, missing intervals and daylight-saving transitions.
4. Validate OHLC constraints: high >= max(open, close), low <= min(open, close), high >= low; reject zero/negative prices.
5. For bid/ask data, check ask >= bid and compute spread in price and points. Flag outliers; do not silently replace.
6. Compare symbol digits, point size, contract size, tick size/value and trading sessions against broker metadata before sizing.
7. Mark incomplete/current candles as provisional; do not use them as confirmed closes.
8. Record source, retrieval timestamp, date range, row count, gaps and all transformations.

## Output
Return JSON-like report: status (PASS/WARN/REJECT), source, symbol, timeframe, UTC range, rows, duplicates, gaps, invalid bars, spread stats, provisional rows, transformations and reason codes.

## Failure rules
- REJECT if timestamps cannot be interpreted, OHLC is impossible, price is non-positive, data is stale for the intended use, or symbol metadata is unknown.
- Never fabricate missing prices or backfill from a different provider without labelling it.
- Never infer volume is centralized traded volume; FX tick volume is not centralized volume.
- This skill is read-only and cannot place trades.
