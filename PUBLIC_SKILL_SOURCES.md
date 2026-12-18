# Public Skill Sources — Forex Agent

## Purpose
Collect reusable workflow patterns and public skill references for a local Forex research agent. A skill is an instruction/workflow document, not an autonomous trading authority. Skills must not override deterministic strategy code or the risk engine.

## Reviewed public sources

### 1. HKUDS/Vibe-Trading
Repository: https://github.com/HKUDS/Vibe-Trading

Relevant paths identified during review:
- `agent/src/skills/technical-basic/SKILL.md`
- `agent/src/skills/strategy-generate/SKILL.md`
- `agent/src/skills/research-goal/SKILL.md`
- `guides/capabilities.md` (mentions macro/rates/FX desk, quant strategy desk and technical analysis panel)

Useful patterns:
- Structured technical analysis.
- Explicit strategy-generation workflow.
- Research goal decomposition.
- Tool/skill registry and research artifacts.

Reuse approach: adapt the workflow concepts and write project-specific skill files. Do not blindly import external instructions or allow skills to execute arbitrary generated code.

### 2. msitarzewski/agency-agents
Repository: https://github.com/msitarzewski/agency-agents

Useful patterns:
- Specialist roles with clear responsibilities.
- Defined deliverables and handoffs.
- Review gates between research and implementation.
- Role-specific checklists.

Reuse approach: create a compact Forex team rather than importing a large general-purpose agent catalogue.

### 3. Public SMC indicator library
Repository: https://github.com/joshyattridge/smart-money-concepts

Relevant concepts:
- Swing highs/lows.
- Fair Value Gaps.
- Order Blocks.
- Break of Structure and Change of Character.

Reuse approach: use as a reference for deterministic indicator calculations only after testing confirmation timing, repainting and look-ahead behavior. Indicator output is not a trade recommendation.

## Project-authored skill set
These are the intended local skills for this project. They are original workflow specifications informed by the public patterns above; they are not copies of upstream skill files.

1. **forex-market-data** — validate feed freshness, timestamps, gaps, bid/ask and symbol metadata.
2. **forex-smc-confirmation** — describe SMC structure using only confirmed candles and timestamped evidence.
3. **forex-risk-review** — independently review sizing, stop distance, exposure, margin and daily limits.
4. **forex-backtest-audit** — check chronological splits, costs, leakage, robustness and reproducibility.
5. **forex-local-agent-coordination** — coordinate analyst/research/risk/audit roles with explicit handoffs and least privilege.

## Source and licence caution
- Vibe-Trading and agency-agents were reported MIT in the project audit; re-check current LICENSE files before copying any source.
- The SMC library was reported MIT in the audit; re-check the exact revision and preserve its notice if code is reused.
- Public skills and model prompts can have separate repository terms; inspect the file and parent repository licence.
- No third-party skill should be treated as permission to trade, bypass risk checks, access secrets or execute arbitrary code.

## Implementation rule
Store adapted skill documents under a project-controlled `skills/` directory. Each skill should define: purpose, allowed inputs, prohibited actions, required evidence, output schema, failure conditions and review owner.


## 4. Attached ZIP: Downloads-plugin-compatible.zip
Inventory: 62 skill directories and 515 archive entries. We reviewed skill descriptions and selected relevant workflows; we did not execute the scripts or perform a full security audit.

### Adapted into this repository
- `data-quality-checker` → `skills/forex-market-data/SKILL.md`
- `position-sizer` → `skills/forex-risk-review/SKILL.md` (FX-specific tick value, contract size, conversion and lot-step requirements)
- `backtest-expert` → `skills/forex-backtest-audit/SKILL.md`
- `economic-calendar-fetcher` → `skills/forex-economic-calendar/SKILL.md` (FMP dependency removed from free default)
- `technical-analyst` → `skills/forex-technical-analysis/SKILL.md`
- `macro-regime-detector` + `market-environment-analysis` → `skills/forex-macro-regime/SKILL.md`
- `pair-trade-screener` → `skills/forex-pair-stat-arb/SKILL.md`
- `trade-hypothesis-ideator` → `skills/forex-trade-hypothesis/SKILL.md`
- `trader-memory-core` + `signal-postmortem` → `skills/forex-trade-journal/SKILL.md`
- `weekly-performance-digest` + `trade-performance-coach` → `skills/forex-performance-review/SKILL.md`
- `skill-integration-tester` → `skills/forex-skill-integration/SKILL.md`

### Deferred or excluded
Stock-only tools (VCP, CANSLIM, PEAD, Stockbee, dividends, earnings, sector/theme/breadth, 13F, US equity bubble/top and equity portfolio workflows) do not map directly to spot Forex. Options advisor and Alpaca/borrow/SSR equity adapters are excluded. Developer-only skill-designer/idea-miner tools are optional and not part of the trading runtime.

### Dependency and safety notes
FMP, FINVIZ Elite and Alpaca workflows are not zero-cost/local defaults. Scrapers require current terms/robots/rate-limit review. ZIP scripts were not executed; inspect network calls, subprocesses, filesystem writes, environment-variable/secret access, dependency licences and tests before any code import. The project-authored skills are workflow specifications, not copies of the source scripts.
