# Skill Integration Engine (initial safe runtime)

## What is implemented
- Discovers local `skills/<name>/SKILL.md` folders with validated frontmatter.
- Loads a skill instruction and bounded Markdown references from that skill's own references folder.
- Provides deterministic keyword suggestions for known Forex workflows.
- Includes unit tests for discovery, safe path handling, reference loading and routing.

## Deliberate limits
- Skill Python scripts are **not executed**. The ZIP contains scripts with differing dependencies and network behaviour; they require individual review and Forex-specific adaptation.
- No skill can submit, modify or close orders. The current MT5 adapter remains read-only.
- No network calls are made by this engine.
- The registry is descriptive metadata; the loader validates the actual skill folders and does not treat registry text as executable code.
- LLM output is not a source of truth for risk limits, sizing, data freshness or order authorization.

## Use
From the repository root:

```powershell
python -c "from forex_agent.skill_engine import SkillEngine; e=SkillEngine('skills'); print([(s.name, s.description) for s in e.discover()])"
python -c "from forex_agent.skill_engine import SkillEngine; e=SkillEngine('skills'); print(e.suggest('audit stale OHLC data'))"
pytest -q
```

## Next gates
1. Add deterministic FX risk calculations and tests (tick value, contract size, conversion, lot step, margin).
2. Audit and port only individual ZIP scripts with provenance, licence, dependencies and tests.
3. Add offline backtest engine with bid/ask, spread, commission, swap and slippage.
4. Keep demo monitoring separate from all future live functionality.
