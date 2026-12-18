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
