#!/usr/bin/env python3
"""
design-workbench CLI — Zero-dependency, cross-platform utility for:
  1. `init`: Scaffold `<project>/.design-workbench/` from templates (safe, non-destructive).
  2. `add`:  Persist a distilled design rule into project `.design-workbench/rules.md` (PROJ-XXX)
             or global `references/universal-rules.md` (UNIV-XXX with `--global`).
  3. `list`: Display active universal rules and project-specific rules.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = SKILL_ROOT / "references" / "templates"
UNIVERSAL_RULES_FILE = SKILL_ROOT / "references" / "universal-rules.md"


def resolve_project_pack(project_dir: str) -> Path:
    return Path(project_dir).expanduser().resolve() / ".design-workbench"


def parse_rules(md_path: Path) -> list[tuple[str, str, str]]:
    """Return list of (rule_id, title, priority) parsed from a rules markdown file."""
    if not md_path.exists():
        return []
    text = md_path.read_text(encoding="utf-8")
    pattern = re.compile(
        r"^##\s+((?:UNIV|PROJ|RULE)-\d+)\s*·\s*(.+?)\n(?:- \*\*Priority\*\*:\s*`([^`]+)`)",
        re.MULTILINE,
    )
    return [(m.group(1), m.group(2).strip(), m.group(3).strip()) for m in pattern.finditer(text)]


def next_rule_id(md_path: Path, prefix: str) -> str:
    if not md_path.exists():
        return f"{prefix}-001"
    text = md_path.read_text(encoding="utf-8")
    nums = [int(n) for n in re.findall(rf"{re.escape(prefix)}-(\d+)", text)]
    nxt = (max(nums) + 1) if nums else 1
    return f"{prefix}-{nxt:03d}"


def cmd_init(args: argparse.Namespace) -> int:
    pack_dir = resolve_project_pack(args.project_dir)
    pack_dir.mkdir(parents=True, exist_ok=True)
    created: list[str] = []
    skipped: list[str] = []

    for tmpl in sorted(TEMPLATES_DIR.iterdir()):
        if not tmpl.is_file():
            continue
        dest = pack_dir / tmpl.name
        if dest.exists() and not args.force:
            skipped.append(tmpl.name)
        else:
            shutil.copyfile(tmpl, dest)
            created.append(tmpl.name)

    print(f"Project pack directory: {pack_dir}")
    if created:
        print(f"Created ({len(created)}): {', '.join(created)}")
    if skipped:
        print(f"Kept existing ({len(skipped)}): {', '.join(skipped)}")
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    if args.is_global:
        target_file = UNIVERSAL_RULES_FILE
        prefix = "UNIV"
    else:
        pack_dir = resolve_project_pack(args.project_dir)
        target_file = pack_dir / "rules.md"
        if not target_file.exists():
            pack_dir.mkdir(parents=True, exist_ok=True)
            tmpl = TEMPLATES_DIR / "rules.md"
            shutil.copyfile(tmpl, target_file)
        prefix = "PROJ"

    rule_id = next_rule_id(target_file, prefix)
    today = dt.date.today().isoformat()

    block = (
        f"\n---\n\n"
        f"## {rule_id} · {args.title.strip()}\n"
        f"- **Priority**: `{args.priority}`\n"
        f"- **Scope**: `{args.scope.strip()}`\n"
        f"- **Distilled On**: `{today}`\n"
        f"- **Root Cause**: {args.cause.strip()}\n"
        f"- **Do**: {args.do_rule.strip()}\n"
        f"- **Don't**: {args.dont_rule.strip()}\n"
    )

    existing = target_file.read_text(encoding="utf-8") if target_file.exists() else ""
    if existing and not existing.endswith("\n"):
        block = "\n" + block
    target_file.write_text(existing + block, encoding="utf-8")

    print(f"Added {rule_id} · {args.title.strip()} -> {target_file}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    univ = parse_rules(UNIVERSAL_RULES_FILE)
    print(f"=== Universal Rules ({len(univ)}) [{UNIVERSAL_RULES_FILE}] ===")
    for rid, title, prio in univ:
        print(f"  [{prio}] {rid} · {title}")

    pack_rules_file = resolve_project_pack(args.project_dir) / "rules.md"
    proj = parse_rules(pack_rules_file)
    print(f"\n=== Project Rules ({len(proj)}) [{pack_rules_file}] ===")
    if not proj:
        print("  (none yet — run `init` or `add` to distill project-specific rules)")
    else:
        for rid, title, prio in proj:
            print(f"  [{prio}] {rid} · {title}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="distill_rule.py",
        description="Manage .design-workbench project packs and distilled design rules.",
    )
    sub = p.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize .design-workbench/ templates in a project")
    p_init.add_argument("--project-dir", default=".", help="Target workspace root (default: .)")
    p_init.add_argument("--force", action="store_true", help="Overwrite existing template files")
    p_init.set_defaults(func=cmd_init)

    p_add = sub.add_parser("add", help="Append a new distilled rule (project-scoped by default)")
    p_add.add_argument("--project-dir", default=".", help="Target workspace root (default: .)")
    p_add.add_argument("--global", dest="is_global", action="store_true", help="Write to universal-rules.md instead of project rules.md")
    p_add.add_argument("--priority", choices=["P0", "P1", "P2"], default="P1")
    p_add.add_argument("--scope", required=True, help="Comma-separated scopes, e.g. 'Home,Modal'")
    p_add.add_argument("--title", required=True, help="Short descriptive rule title")
    p_add.add_argument("--cause", required=True, help="Root cause of the issue")
    p_add.add_argument("--do", dest="do_rule", required=True, help="Concrete positive guidance")
    p_add.add_argument("--dont", dest="dont_rule", required=True, help="Concrete anti-pattern to avoid")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="List universal and project-specific rules")
    p_list.add_argument("--project-dir", default=".", help="Target workspace root (default: .)")
    p_list.set_defaults(func=cmd_list)

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
