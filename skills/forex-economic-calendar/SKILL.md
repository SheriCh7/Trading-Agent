---
name: forex-economic-calendar
description: Build a Forex event-risk brief from a permitted economic calendar source, including central-bank decisions, inflation, employment and GDP releases, with timezone and source checks.
---

# Forex Economic Calendar

## Scope
Prepare a schedule and event-risk summary. Do not forecast exact price moves or create trades from headlines alone.

## Source policy
- Prefer broker-provided calendar, official central-bank/statistics releases, or a source whose access and reuse terms permit the intended use.
- Do not assume Forex Factory scraping is allowed. Check current site terms, robots policy and rate limits before using scrapers.
- FMP-based ZIP skill requires a paid/API key path and is not part of the zero-cost default.
- If no permitted free feed is available, ask the user to provide a calendar export or report that calendar data is unavailable.

## Workflow
1. Record source, retrieval time and source timezone.
2. Convert event timestamps to UTC and display local time with timezone label.
3. Identify currency/currencies affected, event category and importance as provided by source.
4. Distinguish forecast, previous and actual values; never invent missing values.
5. Mark events as scheduled, released or revised.
6. Produce configurable no-new-trade windows around high-impact events only if the deterministic strategy policy defines them.

## Output
Event table + source notes + missing data + uncertainty. No order execution.
