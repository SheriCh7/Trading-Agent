---
name: forex-trade-journal
description: Record Forex trade decisions and perform structured postmortems using planned risk, actual fills, rule adherence, MAE/MFE, exit reason and market context.
---

# Forex Trade Journal and Postmortem

## Required fields
Trade ID, symbol, side, setup/version, decision timestamp, entry/stop/target plan, planned monetary risk, actual fills, volume, spread, commission, swap, exit, realized P&L, screenshots/data snapshot reference and rule adherence.

## Postmortem
1. Compare planned vs actual entry, stop, size and exit.
2. Calculate R multiple from initial planned risk.
3. Calculate MAE/MFE using timestamped price data and correct bid/ask side.
4. Classify outcome separately from process quality: a winning trade can violate rules; a losing trade can follow rules.
5. Tag execution issues, data issues, regime mismatch and thesis invalidation.
6. Capture one actionable lesson; do not change strategy rules from a single trade.
7. Keep immutable raw record and append corrections with timestamps.

## Output
Structured trade record + postmortem + review flags. No psychological diagnosis and no execution.
