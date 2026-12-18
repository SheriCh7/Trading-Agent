# Trading-Agent

A local-first Forex research and demo-trading agent for Windows 10/11, designed around an Intel Core i5, 16 GB RAM and no dedicated GPU.

## Current status
**Research + skill specification stage. Not yet a working trading bot.** No implemented MT5 adapter, strategy engine, backtester, risk engine, UI or CI pipeline exists yet.

## Safety and cost goals
- Free/local-first: no paid LLM, paid API, subscription data or VPS required by design.
- Demo trading first; live trading disabled until separately reviewed and explicitly approved.
- Deterministic Python strategy and risk gates; local LLM optional and advisory only.
- Never promise profits. Broker spreads, commissions, swaps, slippage, internet and hardware may still cost money.

## Documentation
- [Build plan](BUILD_PLAN.md)
- [Expanded public repository audit](PUBLIC_REPO_AUDIT.md)
- [Public skill sources](PUBLIC_SKILL_SOURCES.md)
- [ZIP skill audit](ZIP_SKILL_AUDIT.md)
- [Skill selection report](SKILL_SELECTION_REPORT.md)
- [Skills catalogue](skills/README.md)

## Skills
Project-authored Forex workflow specifications are under [skills/](skills/). They are not executable trading modules and cannot place orders.

## Suggested next implementation milestones
1. Confirm exact Python/Windows/MT5 compatibility and create isolated environment.
2. Add read-only MT5 demo data adapter and data validation tests.
3. Add historical data importer and reproducible dataset manifest.
4. Implement deterministic strategy contracts and event-driven backtest.
5. Implement independent risk engine and exhaustive unit tests.
6. Add demo-only execution adapter with kill switch and reconciliation.
7. Add local dashboard and optional small local LLM only after core works.
