# Skill Selection Report — Expanded Forex Agent

## Skills selected from ZIP analysis
The attached ZIP contains 62 skill directories and 515 archive entries. Skill descriptions were reviewed for relevance; this was not a full security audit or execution of every script.

| Project skill | ZIP source pattern | Priority | Rationale |
|---|---|---:|---|
| forex-market-data | data-quality-checker | P0 | Timestamps, OHLC, gaps, spreads and provenance |
| forex-risk-review | position-sizer | P0 | FX tick value, contract size, conversion, lot step and margin |
| forex-backtest-audit | backtest-expert | P0 | Leakage and realistic FX costs |
| forex-economic-calendar | economic-calendar-fetcher | P1 | Event risk; FMP path excluded from free default |
| forex-technical-analysis | technical-analyst | P1 | Multi-timeframe price structure |
| forex-macro-regime | macro-regime-detector + market-environment-analysis | P1 | Relative central-bank and macro drivers |
| forex-pair-stat-arb | pair-trade-screener | P2 | Cointegration research with shared-currency controls |
| forex-trade-hypothesis | trade-hypothesis-ideator | P1 | Falsifiable hypotheses and kill criteria |
| forex-trade-journal | trader-memory-core + signal-postmortem | P0 | Trade lifecycle and postmortems |
| forex-performance-review | weekly-performance-digest + trade-performance-coach | P1 | Expectancy, MAE/MFE, costs and process review |
| forex-skill-integration | skill-integration-tester | P1 | Offline skill and handoff checks |

## Roles
Market Analyst (read-only), Strategy Researcher (hypothesis only), Risk Reviewer (deterministic hard gates), Backtest Auditor (independent review), Execution Monitor (demo observation only).

## Deferred ZIP skills
Equity-specific VCP, CANSLIM, PEAD, earnings, Stockbee, dividend, sector/theme/breadth and 13F tools are not directly suitable for spot Forex. Options advisor and Alpaca/borrow/SSR equity adapters are excluded. Skill designer and skill idea miner are optional developer utilities, not trading capabilities.

## Safety contract
No skill may request secrets, invoke unrestricted shell, bypass deterministic risk, or place live orders. Skills cite timestamped inputs, distinguish facts from hypotheses and fail closed on missing data. FMP/FINVIZ Elite/Alpaca integrations are not part of the free/local core.
