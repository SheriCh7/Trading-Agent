# Forex Agent Skills

These are project-authored, local-first workflow specifications. They are designed for Windows, CPU-only operation and a 16 GB RAM machine. They do not themselves implement trading logic.

## Safety model
- Skills produce research, validation and review outputs.
- Hard risk limits live in deterministic Python code, not in prompts.
- No skill can place orders or enable live trading.
- Missing/stale data means abstain.
- Do not expose broker credentials, tokens or account secrets to an LLM.
- All results must include timestamps, source/provenance and uncertainty.

## Priority
**P0:** market data quality, position sizing review, backtest audit, economic calendar, trade journal/postmortem.
**P1:** technical analysis, macro regime, hypothesis ideation, performance review.
**P2:** FX pair statistical-arbitrage research, skill integration checks.

## Skills
- forex-market-data
- forex-risk-review
- forex-backtest-audit
- forex-economic-calendar
- forex-technical-analysis
- forex-macro-regime
- forex-pair-stat-arb
- forex-trade-hypothesis
- forex-trade-journal
- forex-performance-review
- forex-skill-integration

Each skill's SKILL.md describes scope, inputs, workflow, output and failure rules.
