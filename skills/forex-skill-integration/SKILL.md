---
name: forex-skill-integration
description: Validate Forex agent skill files, frontmatter, required sections, safety rules, references and producer-consumer handoff contracts before merging.
---

# Forex Skill Integration Check

## Checks
1. Every skill directory contains SKILL.md with valid YAML frontmatter and unique name.
2. Description accurately states triggers and limitations.
3. Required sections exist: purpose, inputs, workflow, output, failure rules and safety.
4. Every referenced path exists.
5. No skill asks for secrets, arbitrary shell execution or direct live trading.
6. External services and API keys are declared; zero-cost mode is not falsely advertised.
7. Output fields match the next skill's input contract.
8. All numeric thresholds have units and provenance.
9. Skills distinguish facts, assumptions and generated hypotheses.
10. Run offline fixtures and unit tests before merge.

## Result
PASS / WARN / FAIL with file, line, issue, severity and suggested fix. This checker is a review workflow; it does not silently rewrite skills.
