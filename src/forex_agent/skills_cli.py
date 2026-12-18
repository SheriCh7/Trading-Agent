"""Command-line interface for local Forex skill discovery."""
from __future__ import annotations

import argparse
from pathlib import Path

from .skill_engine import SkillEngine


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect local Forex workflow skills")
    parser.add_argument("--skills-dir", default="skills")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="List installed skills")
    show = sub.add_parser("show", help="Print one skill's Markdown instructions")
    show.add_argument("name")
    suggest = sub.add_parser("suggest", help="Suggest workflows using keyword matching")
    suggest.add_argument("task")
    args = parser.parse_args()
    engine = SkillEngine(Path(args.skills_dir))
    if args.command == "list":
        for skill in engine.discover():
            print(f"{skill.name}: {skill.description}")
    elif args.command == "show":
        context = engine.load(args.name)
        print(context.instructions)
        for name, body in context.references.items():
            print(f"\n\n--- Reference: {name} ---\n{body}")
    else:
        matches = engine.suggest(args.task)
        print("\n".join(matches) if matches else "No matching skill. Abstain or route manually.")


if __name__ == "__main__":
    main()
