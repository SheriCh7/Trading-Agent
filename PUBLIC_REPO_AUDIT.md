# Public Repository Audit — Forex Agent (Expanded)

Updated: 2026-12-18. Research shortlist only, not a security certification. Re-check exact source revision, licence, dependencies, issues, releases and Windows compatibility before importing code.

## Best-fit shortlist

| Repository | Focus | Research finding | Decision |
|---|---|---|---|
| https://github.com/PauloHAndrade93/mt5-trading-framework | Modular MT5 | Typed, test-oriented, pluggable strategy/risk design; bundled strategy is described as a toy | Study first; inspect code/tests/licence. |
| https://github.com/marticastany/pyeventbt | Event-driven MT5 | Apache-2.0; PyPI metadata reports Python >=3.12 and alpha status; docs describe BarEvent → Strategy → Sizing → Risk → Order → Fill pipeline | High-priority architecture evaluation, but test on Python 3.12+ separately; do not assume it's ready for live. |
| https://github.com/syedsajjadaskari/mt5-engine | MT5-style bar backtest | Describes regression tests and accounting for equity, margin, commission, swap and slippage; explicitly pre-v1 and rejects tick/latency parity | Study accounting tests only; it uses a remote data API source. |
| https://github.com/MegaJoctan/StrategyTester5 | MT5 tester | Adds backtesting, simulation and optimization around MT5 API | Evaluate later; verify licence, Windows compatibility and local-only operation. |
| https://github.com/Ichinga-Samuel/aiomql | Async MT5 | MIT shown; current PyPI metadata says Python >=3.13 and pandas >=3.0.1 | Not initial baseline: conflicts with Python 3.11 plan and may increase compatibility burden. |
| https://github.com/tomas-charvat/Dukascopy_downloader | Historical data | MIT; docs describe tick/M1/H1/D1 bid/ask, UTC timestamps, resumable downloads, Parquet/CSV and default rate limiting; Python >=3.10 | Top data candidate for a controlled pilot; drop/flag flat zero-volume candles and follow provider terms. |
| https://github.com/saleem-latif/duka-data | Historical ticks | Describes Dukascopy tick decoding into M5/H1/H4/D1 with bid/ask spread; no API key | Second data candidate; verify licence, tests and provenance. |
| https://github.com/nguyentd01/duka_dl | Historical data | MIT stated; CSV/Parquet and BID/ASK selection documented | Alternative downloader; test rate limits and completeness. |
| https://github.com/mosiiisom/jforex-ticker-downloader | Incremental ticks | Bid/ask tick download and hourly Parquet updates | Optional; continuous Docker loop unnecessary initially; verify licence. |
| https://github.com/joshyattridge/smart-money-concepts | SMC | MIT reported earlier; FVG, swings, OB, BOS/CHoCH | Indicator reference only; test confirmation and look-ahead. |
| https://github.com/ml4t/backtest | Backtesting | MIT reported earlier; bid/ask execution modelling candidate | Alternative; test FX financing semantics. |
| https://github.com/lucidcog/openbacktesting | Backtesting | Apache-2.0 reported earlier | Compare; confirm FX fill model. |
| https://github.com/flegardev/ai-bot | Modular bot/risk | Describes MT5/Binance adapters, spread/slippage gates, drawdown and kill switch | Study safety architecture; Python 3.13 and multi-adapter complexity may not fit first build. |

## Previously reviewed / hold
- https://github.com/yllvar/fx-historical-data — verify provenance and redistribution rights.
- https://github.com/quantumalgo-official/smart-money-concepts-indicator — Pine Script reference; verify licence and do not assume Python runtime compatibility.
- https://github.com/mementum/backtrader — GPL-3.0; obligations apply when distributing derivative/combined work.
- https://github.com/EA31337/EA31337-Libre — GPL-3.0; study only unless obligations accepted.
- https://github.com/mhallsmoore/qsforex — older/alpha architecture reference, not production foundation.
- https://github.com/TheSnowGuru/PyTrader-python-mt4-mt5-trading-api-connector-drag-n-drop — licence not verified; hold.
- https://github.com/abbasi0abolfazl/forexfactory-scraper — licence mismatch reported; hold.
- https://github.com/Ezee-Kits/ForexFactory-Economic-Calendar-Scraper — licence/maintenance ambiguity; hold.
- https://github.com/ProsusAI/finBERT — code licence differs from model-weight/data terms; not needed for local core.

## User-supplied repositories
- https://github.com/HKUDS/Vibe-Trading — MIT reported checked. Study tool/skill registry, research artifacts and role separation. Not a drop-in MT5 engine; external providers may require credentials. No unrestricted generated-code execution.
- https://github.com/msitarzewski/agency-agents — MIT reported checked. Use specialist role, handoff and review-gate patterns only.
- https://github.com/SheriCh7/Indicator — only partial inspection; README appeared minimal and LICENSE not found at checked path. Do not copy until full source/licence review.

## Zero-cost data policy
- Historical research: pilot one Dukascopy downloader on one symbol and a short date range; compare BID/ASK, timestamps, gaps, spreads and disk size.
- Demo feed: user's MT5 broker demo feed; availability and conditions vary.
- Calendar: prefer official central-bank/statistical releases or permitted broker calendar. Do not assume scraping Forex Factory is permitted. FMP-dependent ZIP skill is not zero-cost by default.
- No paid API, hosted LLM, subscription data or VPS required by intended architecture. Internet is still needed for downloads and broker demo connection.

## Evaluation order
1. Compare mt5-trading-framework and pyeventbt source/tests.
2. Pilot Dukascopy_downloader and validate data.
3. Compare mt5-engine accounting with MT5 tester on deterministic fixtures.
4. Keep custom deterministic risk engine independent of frameworks.
5. No live execution until demo mode and safety tests pass.

## Reuse gate
Verify exact LICENSE, copyright headers, dependency licences, Python version, Windows support, tests, network calls, subprocess/file access, credential handling and vulnerabilities. Keep GPL projects isolated unless obligations are deliberately accepted.


## Fresh source checks (2026-12-18)
- PyEventBT repository and PyPI listing describe an event-driven MT5 framework with an MT5 API mock and independent signal/sizing/risk blocks; PyPI currently lists Python >=3.12 and alpha development status. Sources: https://github.com/marticastany/pyeventbt and https://pypi.org/project/pyeventbt/.
- PyEventBT documentation describes chronological event flow (bar → strategy → sizing → risk → order → fill) as a design goal to prevent look-ahead; this must still be tested in our own fixtures. Source: https://pyeventbt.com/reference/events/.
- Dukascopy_downloader currently documents BID/ASK candles and ticks, UTC timestamps, resumable downloads, rate limiting, Parquet/CSV export and zero-volume flat inactive candles; its README states MIT. Source: https://github.com/tomas-charvat/Dukascopy_downloader.
- MT5-engine explicitly describes itself as pre-v1, bar-based and not universal tick-for-tick parity; it states that its built-in data source is an external HTTP API. Source: https://github.com/syedsajjadaskari/mt5-engine.

