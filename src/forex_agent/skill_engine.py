"""Safe, local skill discovery and context loader.

This module deliberately DOES NOT execute Python files shipped with skills.
Skills are guidance and reference material only. Deterministic application code
must own data validation, backtesting, risk checks and any future execution.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re

MAX_SKILL_BYTES = 128_000
MAX_REFERENCE_BYTES = 96_000
SAFE_NAME = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")


@dataclass(frozen=True)
class Skill:
    name: str
    description: str
    directory: Path
    instruction_file: Path


@dataclass(frozen=True)
class SkillContext:
    skill: Skill
    instructions: str
    references: dict[str, str]


def _frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---\n"):
        return "", ""
    end = text.find("\n---", 4)
    if end < 0:
        return "", ""
    header = text[4:end]
    name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", header)
    desc = re.search(r"(?m)^description:\s*(.+)$", header)
    return (name.group(1) if name else "", desc.group(1).strip().strip('"') if desc else "")


class SkillEngine:
    """Discover Markdown skills and load only bounded, in-folder Markdown."""

    def __init__(self, skills_root: str | Path = "skills") -> None:
        self.root = Path(skills_root).resolve()

    def discover(self) -> list[Skill]:
        if not self.root.is_dir():
            return []
        found: list[Skill] = []
        for instruction in sorted(self.root.glob("*/SKILL.md")):
            directory = instruction.parent.resolve()
            if directory.parent != self.root or not instruction.is_file():
                continue
            try:
                raw = instruction.read_text(encoding="utf-8")
            except (OSError, UnicodeError):
                continue
            if len(raw.encode("utf-8")) > MAX_SKILL_BYTES:
                continue
            name, description = _frontmatter(raw)
            if not name or not SAFE_NAME.fullmatch(name) or directory.name != name:
                continue
            found.append(Skill(name, description, directory, instruction))
        return found

    def get(self, name: str) -> Skill:
        if not SAFE_NAME.fullmatch(name):
            raise ValueError("Invalid skill name.")
        for skill in self.discover():
            if skill.name == name:
                return skill
        raise KeyError(f"Skill not found: {name}")

    def load(self, name: str) -> SkillContext:
        skill = self.get(name)
        instruction_text = skill.instruction_file.read_text(encoding="utf-8")
        refs: dict[str, str] = {}
        ref_root = (skill.directory / "references").resolve()
        if ref_root.is_dir():
            for path in sorted(ref_root.rglob("*.md")):
                resolved = path.resolve()
                if ref_root not in resolved.parents or not path.is_file():
                    continue
                raw = path.read_text(encoding="utf-8")
                if len(raw.encode("utf-8")) <= MAX_REFERENCE_BYTES:
                    refs[resolved.relative_to(skill.directory).as_posix()] = raw
        return SkillContext(skill, instruction_text, refs)

    def suggest(self, task: str) -> list[str]:
        """Transparent keyword routing; no model call and no trade decision."""
        text = task.casefold()
        rules = [
            (("data", "ohlc", "candle", "spread", "stale", "timestamp"), "forex-market-data"),
            (("risk", "lot size", "position size", "drawdown", "margin"), "forex-risk-review"),
            (("backtest", "overfit", "slippage", "walk-forward"), "forex-backtest-audit"),
            (("calendar", "interest rate", "cpi", "nfp", "central bank"), "forex-economic-calendar"),
            (("technical", "support", "resistance", "trend", "indicator"), "forex-technical-analysis"),
            (("macro", "regime", "risk-on", "risk-off"), "forex-macro-regime"),
            (("pair", "cointegration", "stat arb"), "forex-pair-stat-arb"),
            (("hypothesis", "strategy idea", "trade idea"), "forex-trade-hypothesis"),
            (("journal", "postmortem", "trade review"), "forex-trade-journal"),
            (("performance", "weekly", "expectancy", "profit factor"), "forex-performance-review"),
            (("skill", "workflow", "integration"), "forex-skill-integration"),
        ]
        available = {s.name for s in self.discover()}
        matched: list[str] = []
        for keywords, name in rules:
            if name in available and any(word in text for word in keywords):
                matched.append(name)
        return matched
