# Public GitHub Repository Audit — Forex Agent

This is a preliminary architecture/reuse audit based on the repositories and source details reviewed in this project. It is not a security certification. Before copying code, re-check the current default branch, exact LICENSE file, dependencies, release status, tests and Windows compatibility.

## Recommended candidates

| Repository | Area | Observed licence/status | Suggested use | Cautions |
|---|---|---|---|---|
| https://github.com/Ichinga-Samuel/aiomql | MT5 Python framework | MIT reported in audit | Evaluate as an MT5 integration candidate | Confirm Python version and Windows/terminal compatibility |
| https://github.com/PauloHAndrade93/mt5-trading-framework | MT5 framework | MIT reported in audit | Study typed modular design and health checks | Example strategy is not proof of profitability |
| https://github.com/tomas-charvat/Dukascopy_downloader | Historical data | MIT reported in audit | Candidate historical-data downloader | Verify current provider terms and data redistribution rights |
| https://github.com/saleem-latif/duka-data | Historical data | Licence needs current verification | Study tick decoding and candle construction | Verify provenance and licence before reuse |
| https://github.com/yllvar/fx-historical-data | Historical datasets | Licence/provenance require verification | Research data coverage | Verify redistribution rights and data quality |
| https://github.com/joshyattridge/smart-money-concepts | SMC indicators | MIT reported in audit | Study FVG, swings, OB, BOS/CHoCH calculations | Must test confirmed-time semantics and look-ahead bias |
| https://github.com/quantumalgo-official/smart-money-concepts-indicator | Pine Script SMC | MIT reported in audit | Reference indicator logic | Pine code is not a Python/MT5 execution engine |
| https://github.com/lucidcog/openbacktesting | Backtesting | Apache-2.0 reported in audit | Evaluate event/bar-by-bar backtest concepts | Confirm supported Python versions and Windows setup |
| https://github.com/ml4t/backtest | Backtesting | MIT reported in audit | Evaluate event-driven backtesting and bid/ask support | Confirm current dependency and Python compatibility |
| https://github.com/mementum/backtrader | Backtesting | GPL-3.0 | Study mature backtesting architecture | GPL obligations matter if distributing derivative/combined software |
| https://github.com/HasibVortex369/riskkit | Risk utilities | MIT reported in audit | Inspect sizing/drawdown/pre-trade validation ideas | Review implementation and tests before adopting |
| https://github.com/ProsusAI/finBERT | Financial NLP | Code Apache-2.0; model/data terms separate | Optional offline text classification research | Model weights and datasets may have separate terms and resource needs |
| https://github.com/mhallsmoore/qsforex | Forex framework | MIT reported in audit | Historical architecture reference only | Older/alpha project; do not use as production foundation |

## Additional repositories reviewed / hold pending checks
- https://github.com/TheSnowGuru/PyTrader-python-mt4-mt5-trading-api-connector-drag-n-drop — licence not verified; hold.
- https://github.com/zanisimone/sz-mt5stream — stream/candle/timezone ideas; verify maintenance and licence.
- https://github.com/sinavali/MT5-Python-SDK-Restfull — REST/WebSocket bridge; assess whether a bridge is needed at all.
- https://github.com/huy-bui-tech/mt5_api — socket bridge; inspect security and operational complexity.
- https://github.com/PTHAICAP/mt5-python-bridge — retries/reconnect/history sync ideas; small project, inspect carefully.
- https://github.com/cranties/dukascopy — older project; dependency freshness concern.
- https://github.com/aymanfouda/dukascopy-data-downloader — inspect current state/licence.
- https://github.com/Pin8al/dukascopy-downloader — inspect current state/licence.
- https://github.com/Ghosal-Quants/GhosalQuant — event-driven research candidate; confirm scope and maintenance.
- https://github.com/nikkisora/PolarBT — backtest candidate; inspect tests/licence.
- https://github.com/pmorissette/bt — portfolio backtesting, not a complete MT5 Forex execution system.
- https://github.com/EA31337/EA31337 — MT4/MT5 EA ecosystem; inspect licence and integration boundaries.
- https://github.com/EA31337/EA31337-Libre — GPL-3.0; study only unless licence obligations are accepted.
- https://github.com/EA31337/EA-Tester — test automation candidate; compatibility and licence need checking.
- https://github.com/flegardev/ai-bot — risk controls/kill-switch ideas; inspect code and tests.
- https://github.com/LtAkmal/trading-bot — EMA pullback example; educational, not a proven strategy.
- https://github.com/fizahkhalid/forex_factory_calendar_news_scraper — calendar scraper; verify terms and maintenance.
- https://github.com/kjpou1/news_factory — calendar/news data candidate; verify terms.
- https://github.com/abbasi0abolfazl/forexfactory-scraper — licence mismatch reported between badge and README; hold until authoritative LICENSE is checked.
- https://github.com/Ezee-Kits/ForexFactory-Economic-Calendar-Scraper — low activity/licence ambiguity; hold.
- https://github.com/Pugnola/finance-news-sentiment — MIT reported, but low commits and data provenance caution.
- https://github.com/Ezee-Kits/FOREX-TRADING-BOT — LightGBM/Optuna/SHAP/MT5; MIT reported but few commits/no tests, educational only.
- https://github.com/Ezee-Kits/ADVANCED-AI-FOREX-TRADING-BOT — inspect current code/licence before use.

## User-supplied repos
### HKUDS/Vibe-Trading — https://github.com/HKUDS/Vibe-Trading
- MIT licence was checked during the audit.
- Useful architecture ideas: tool registry, skill loader, persistent research notes, research roles, data loaders, backtest workflow, run artifacts and paper-trading separation.
- FX/macro desk and technical-analysis concepts are relevant.
- Not a drop-in MT5 execution engine. Some connectors, data routes or model providers may require credentials or external services.
- Generated code should not receive unrestricted execution privileges.
- Decision: reuse design ideas selectively; implement a smaller local Python subset.

### msitarzewski/agency-agents — https://github.com/msitarzewski/agency-agents
- MIT licence was checked during the audit.
- Useful patterns: specialist role definitions, explicit deliverables, workflow handoffs and review gates.
- Decision: use only the small set of Forex-relevant roles; do not import the entire persona library.

### SheriCh7/Indicator — https://github.com/SheriCh7/Indicator
- Repository source inspected only partially in this audit; README appeared minimal and LICENSE was not found at the checked path.
- Decision: do not copy or redistribute code until full source and licence are verified.

### SheriCh7/Trading-Agent — https://github.com/SheriCh7/Trading-Agent
- Destination repository for this project.
- Earlier README inspection appeared minimal and LICENSE was not found at the checked path.
- This audit document is research/planning content, not a claim that the destination repo already contains a working bot.

## Reuse policy
1. Prefer small, tested components over cloning a large agent framework.
2. Verify the exact LICENSE file at the revision being used. A README badge is not sufficient.
3. Preserve copyright and licence notices.
4. Keep GPL components isolated unless GPL obligations are intentionally accepted.
5. Do not assume model weights, datasets or broker data share the source-code licence.
6. Pin dependencies and run security, unit and compatibility checks.
7. Treat every trading strategy as unproven until independently tested with realistic costs and out-of-sample data.
