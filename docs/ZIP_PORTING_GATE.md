# ZIP source review and porting gate

## Source archive reviewed
Input: `Downloads-plugin-compatible.zip` (515 archive entries). The archive was inspected by filename and selected source text. This is a triage review, **not** a complete security audit of all 258 Python scripts.

## Selected source triage

| Original skill | Forex adaptation | Current decision |
|---|---|---|
| technical-analyst | forex-technical-analysis | Guidance adapted; original script not copied. Original SKILL.md references `requests`; review network/data assumptions before porting. |
| backtest-expert | forex-backtest-audit | Guidance adapted. Script appears offline by token scan; still requires dependency and behavioural tests. |
| data-quality-checker | forex-market-data | Guidance adapted. Original checker is for market-analysis documents, not FX OHLC validation; do not reuse as a candle validator. |
| economic-calendar-fetcher | forex-economic-calendar | Guidance adapted. Original fetcher depends on FMP and urllib; excluded from zero-paid-API default. |
| macro-regime-detector | forex-macro-regime | Guidance adapted. Original workflow is cross-asset/equity-centric and includes an FMP client; not directly suitable for FX-only local use. |
| market-environment-analysis | forex-macro-regime | Reference only; verify data provenance and instrument availability before porting. |
| position-sizer | forex-risk-review | Stock share sizing only; must be rewritten for FX contract size, tick value, account-currency conversion, volume step, min/max lot and margin. |
| signal-postmortem + trader-memory-core | forex-trade-journal | Workflow adapted. Original postmortem includes network-related code; trader memory has a subprocess launcher and an FMP price adapter. No scripts imported. |
| trade-hypothesis-ideator | forex-trade-hypothesis | Guidance adapted; pipeline files require schema and dependency audit before porting. |
| weekly-performance-digest + trade-performance-coach | forex-performance-review | Guidance adapted. Digest is local-calculation oriented; test assumptions against FX swap, commission and partial-fill records. |
| pair-trade-screener | forex-pair-stat-arb | Guidance adapted, but original is stock-pair oriented and scripts reference requests. FX adaptation needs synchronized bid/ask series and robust cointegration tests. |
| skill-integration-tester | forex-skill-integration | Guidance adapted; original script may be useful after schema/security review. |

## Automated triage caveat
A source-token scan looked for common network/process markers such as `requests`, `urllib`, `socket`, `subprocess`, `os.system`, `eval` and `exec`. A clean scan is **not proof of safety**: indirect imports, dynamic calls, dependency behaviour and file writes still need manual review. No archive scripts were executed.

## Runtime policy
The current integration engine only discovers `SKILL.md` and loads bounded Markdown references. It never executes skill scripts, makes network calls, accesses broker credentials, or submits orders. Do not change this policy until each candidate script has a recorded licence, provenance, dependency review, input/output contract, tests and an explicit allowlist entry.
