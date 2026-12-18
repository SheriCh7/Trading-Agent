from pathlib import Path

import pytest

from forex_agent.skill_engine import SkillEngine


def make_skill(root: Path, name: str, body: str = "# test") -> None:
    folder = root / name
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text(
        f'---\nname: {name}\ndescription: Test skill\n---\n{body}', encoding="utf-8"
    )


def test_discovers_valid_skill_and_loads_markdown_refs(tmp_path):
    make_skill(tmp_path, "forex-market-data")
    ref = tmp_path / "forex-market-data" / "references"
    ref.mkdir()
    (ref / "checks.md").write_text("UTC and OHLC", encoding="utf-8")
    engine = SkillEngine(tmp_path)
    assert [s.name for s in engine.discover()] == ["forex-market-data"]
    context = engine.load("forex-market-data")
    assert "UTC and OHLC" in context.references["references/checks.md"]


def test_rejects_path_traversal(tmp_path):
    engine = SkillEngine(tmp_path)
    with pytest.raises(ValueError):
        engine.get("../outside")


def test_suggest_routes_only_to_installed_skills(tmp_path):
    make_skill(tmp_path, "forex-market-data")
    engine = SkillEngine(tmp_path)
    assert engine.suggest("check stale OHLC candles") == ["forex-market-data"]
    assert engine.suggest("unknown task") == []


def test_ignores_mismatched_frontmatter_name(tmp_path):
    folder = tmp_path / "forex-market-data"
    folder.mkdir()
    (folder / "SKILL.md").write_text("---\nname: other-skill\ndescription: no\n---\n", encoding="utf-8")
    assert SkillEngine(tmp_path).discover() == []
