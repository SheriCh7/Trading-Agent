# Skill Selection Report — Local Forex Agent

## Selected skills

| Skill | Priority | Why selected | Allowed authority |
|---|---:|---|---|
| forex-market-data | P0 | Bad/stale data can invalidate every downstream decision | Validate and reject data; no trading |
| forex-risk-review | P0 | Independent risk checks are essential before any demo order | Approve/reject candidate under fixed rules; cannot change limits |
| forex-backtest-audit | P0 | Prevents misleading results from leakage and unrealistic costs | Audit experiments; no execution |
| forex-smc-confirmation | P1 | Supports structured market-structure analysis | Explain confirmed structure; cannot place orders |
| forex-local-agent-coordination | P1 | Keeps agent roles, evidence and handoffs organized | Route tasks and reports; no privileged execution |

## Agent roles
1. **Market Analyst:** summarize market state, timeframe alignment and data quality. Read-only.
2. **Strategy Researcher:** propose testable hypotheses and parameter ranges. Cannot deploy a strategy.
3. **Risk Reviewer:** inspect candidate trades and enforce configured limits. Must be deterministic for hard gates.
4. **Backtest Auditor:** inspect data splits, costs, leakage, robustness and reports.
5. **Execution Monitor:** observe demo account state, order acknowledgements and position reconciliation. It does not invent or approve trades.

## Skill contract
Every skill must:
- State its purpose and scope.
- Declare permitted input data and tools.
- Produce timestamped, evidence-linked outputs.
- State uncertainty and missing information.
- Fail closed when required data is absent.
- Never ask for or expose passwords, API keys or account secrets.
- Never override hard-coded risk limits.
- Never directly place live orders.
- Keep a reproducible audit trail.

## Priority implementation sequence
1. Build market-data validation and deterministic risk review first.
2. Build backtest audit checks before strategy optimization.
3. Add SMC confirmation after timestamp/causality tests pass.
4. Add multi-agent coordination last; it is orchestration, not a prerequisite for safe execution.

## Rejected or deferred capabilities
- Autonomous live order placement by an LLM.
- Arbitrary shell/code execution from agent-generated plans.
- Unverified economic-calendar scraping.
- Cloud model calls or paid APIs.
- Large multi-agent frameworks that exceed the 16 GB CPU-only machine budget.
- Strategy optimization before a trustworthy baseline and out-of-sample evaluation.

## Definition of done
A skill is accepted only when it has test cases, a stable input/output format, explicit failure behavior, a review owner and evidence that it cannot bypass the independent risk engine.
