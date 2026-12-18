# Attached ZIP Skill Audit

## Source inventory
Uploaded archive: `Downloads-plugin-compatible.zip`.
Inventory contains 62 skill directories and 515 file entries (including scripts, references, schemas, examples and assets). This is an inventory, not a claim that all scripts were executed or security-audited.

## High-value skills for Forex adaptation
| ZIP skill | Decision | Reason / adaptation |
|---|---|---|
| technical-analyst | Adapt | General technical workflow includes Forex; add closed-candle, tick-volume and bid/ask caveats |
| backtest-expert | Adapt | Backtest review is essential; add FX spread/swap/slippage, point-in-time and broker fill rules |
| data-quality-checker | Adapt | Essential for tick/candle quality and UTC/session handling |
| economic-calendar-fetcher | Adapt carefully | FMP dependency means it is not zero-cost by default; adapt source-agnostic workflow |
| macro-regime-detector | Adapt | Currency policy/rates/inflation/growth differentials are relevant |
| market-environment-analysis | Adapt | Keep risk regime framing; require current dated sources |
| market-news-analyst | Adapt carefully | News research useful but needs sourced timestamps and no headline-only signals |
| position-sizer | Adapt | Rebuild for FX contract size, tick value, account-currency conversion, lot step and margin |
| signal-postmortem | Adapt | Trade journaling, MAE/MFE and false-positive review are useful |
| trade-hypothesis-ideator | Adapt | Falsifiable hypotheses, experiments and kill criteria |
| trade-performance-coach | Adapt | Process review; avoid unsupported psychological diagnosis |
| trader-memory-core | Adapt conceptually | Thesis lifecycle and append-only journal; original storage/scripts need separate code audit |
| weekly-performance-digest | Adapt | Local performance metrics can work without API if records are clean |
| pair-trade-screener | Adapt conceptually | FX pair relative-value research needs currency exposure controls and stable cointegration tests |
| skill-integration-tester | Adapt | Offline skill contract checks |
| skill-designer / skill-idea-miner | Optional | Developer workflow only, not trading edge |

## Not selected for the initial Forex build
US-stock-only or equity-specific workflows: VCP, CANSLIM, PEAD, earnings trades/calendar, Stockbee 20% mover/episodic-pivot/exhaustion-hammer/momentum-burst, dividend screeners, US stock analysis, Finviz screener, sector/theme/breadth workflows, 13F institutional flow, US equity bubble/market-top/FTD/distribution-day logic, and equity portfolio tools.

Options strategy advisor is not relevant to spot Forex execution. Parabolic short planner and Alpaca-specific adapters assume equity borrow/SSR or non-MT5 APIs. They should not be copied into the Forex runtime.

## Paid/external dependency warnings
- FMP-based skills require an API key and may depend on paid tiers; exclude from zero-cost core.
- FINVIZ Elite and Alpaca integrations are not free/local defaults.
- Playwright-based Forex Factory scrapers may break and must be checked against current site terms/robots/rate limits.
- Data sources and model weights have separate terms from code licences.
- Any scripts that fetch network data, read environment variables, write files or invoke subprocesses require source review before use.

## Code safety status
No ZIP script has been executed as part of this inventory. Do not import bundled scripts wholesale. Review each dependency, network call, file write, subprocess use, credential path, licence and test coverage before adoption.
