---
name: forex-risk-review
description: Independently review a proposed Forex trade for position size, stop distance, spread, margin, daily loss, drawdown, correlated exposure and account constraints; fail closed on missing inputs.
---

# Forex Risk Review

## Purpose
Review candidate orders against deterministic risk policy. The LLM may explain a decision but must not calculate or override the final hard gate.

## Required inputs
Account currency/equity/free margin; symbol contract metadata; side; entry and stop prices; tick size/value; lot min/max/step; current spread; commission/swap assumptions; open positions and pending orders; configured risk limits; daily P&L and drawdown.

## Review sequence
1. Validate every required input and its timestamp.
2. Confirm stop-loss exists and is on the loss side of entry.
3. Compute monetary loss at stop using broker contract/tick metadata and account-currency conversion.
4. Compute volume rounded down to broker lot step; never round up risk.
5. Recompute worst-case risk after rounding, spread, commission and conservative slippage allowance.
6. Check per-trade risk, daily loss, max drawdown, total open risk, correlated currency exposure and position count.
7. Check spread cap, margin requirement, free margin buffer, trading session and symbol trading permissions.
8. Emit APPROVE/REJECT with machine-readable reason codes. Any unknown input => REJECT.

## Hard prohibitions
- Do not use Kelly sizing for initial deployment.
- No martingale, grid averaging-down or loss-recovery escalation.
- No moving stop farther away to fit a size.
- No risk-limit changes based on a model's confidence.
- No live-order action. Deterministic Python risk engine remains authoritative.
