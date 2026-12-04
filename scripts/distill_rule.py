#!/usr/bin/env python3
"""
design-workbench CLI — Zero-dependency, cross-platform utility for:
  1. `init`:   Scaffold `<project>/.design-workbench/` from templates (safe, non-destructive).
  2. `add`:    Persist a distilled design rule into project `.design-workbench/rules.md` (PROJ-XXX)
               or global `references/universal-rules.md` (UNIV-XXX with `--global`).
  3. `list`:   Display active universal rules and project-specific rules.
  4. `doctor`: Verify skill integrity, Python runtime, and target project pack status.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = SKILL_ROOT / "references" / "templates"
UNIVERSAL_RULES_FILE = SKILL_ROOT / "references" / "universal-rules.md"
REQUIRED_SKILL_FILES = [
    "SKILL.md",
    "references/universal-rules.md",
    "references/bootstrap-script.js",
    "references/figma-sync-checklist.md",
    "references/usage-guide.md",
    "agents/openai.yaml",
    "references/templates/project.config.json",
    "references/templates/tokens.json",
    "references/templates/components.md",
    "references/templates/style-profile.md",
    "references/templates/rules.md",
    "references/templates/eval-cases.md",
]
REQUIRED_PROJECT_FILES = [
    "project.config.json",
    "tokens.json",
    "components.md",
    "style-profile.md",
    "rules.md",
    "eval-cases.md",
]


def configure_utf8_stdio() -> None:
    """Make mixed Chinese/English CLI output reliable on Windows consoles."""
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (LookupError, OSError):
                # Embedded hosts may expose a stream that cannot be reconfigured.
                pass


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


def cmd_doctor(args: argparse.Namespace) -> int:
    """Verify skill installation, Python runtime, and optional project pack status."""
    py_ver = sys.version_info
    py_ok = py_ver >= (3, 8)
    print(f"=== Design Workbench Doctor ===")
    print(f"Skill Root   : {SKILL_ROOT}")
    print(f"Python       : {py_ver.major}.{py_ver.minor}.{py_ver.micro} ({'OK' if py_ok else 'ERROR: require >= 3.8'})")
    print(f"Git (opt.)   : {shutil.which('git') or 'not found in PATH (optional — no-git install works fine)'}")

    missing = [rel for rel in REQUIRED_SKILL_FILES if not (SKILL_ROOT / rel).exists()]
    univ_rules = parse_rules(UNIVERSAL_RULES_FILE)
    print(f"Skill Files  : {len(REQUIRED_SKILL_FILES) - len(missing)}/{len(REQUIRED_SKILL_FILES)} present")
    if missing:
        for rel in missing:
            print(f"  [MISSING] {rel}")
    print(f"Universal    : {len(univ_rules)} rules loaded from universal-rules.md")

    project_errors: list[str] = []
    project_warnings: list[str] = []
    pack_dir = resolve_project_pack(args.project_dir)
    print(f"\nProject Pack : {pack_dir}")
    if not pack_dir.exists():
        print("  Status     : Not initialized in this workspace yet (run `init` or ask AI to run Phase 0).")
        project_warnings.append("project pack is not initialized")
    else:
        missing_pack_files = [name for name in REQUIRED_PROJECT_FILES if not (pack_dir / name).exists()]
        for name in missing_pack_files:
            project_errors.append(f"missing project file: {name}")

        cfg_file = pack_dir / "project.config.json"
        tokens_file = pack_dir / "tokens.json"
        style_file = pack_dir / "style-profile.md"
        rules_file = pack_dir / "rules.md"
        print(f"  style-profile.md : {'present' if style_file.exists() else 'missing'}")
        if cfg_file.exists():
            try:
                cfg = json.loads(cfg_file.read_text(encoding="utf-8"))
                if not isinstance(cfg, dict):
                    raise ValueError("root value must be a JSON object")
                fig = cfg.get("figma", {})
                if not isinstance(fig, dict):
                    project_errors.append("project.config.json: `figma` must be an object")
                    fig = {}
                output_mode = cfg.get("outputMode", "auto")
                if output_mode not in {"auto", "figma", "html"}:
                    project_errors.append("project.config.json: `outputMode` must be auto, figma, or html")
                html_output_dir = cfg.get("htmlOutputDir")
                if not isinstance(html_output_dir, str) or not html_output_dir.strip():
                    project_errors.append("project.config.json: `htmlOutputDir` must be a non-empty string")
                file_key = fig.get("fileKey") or "(unset)"
                sandbox_page = fig.get("sandboxPage") or {}
                if not isinstance(sandbox_page, dict):
                    project_errors.append("project.config.json: `figma.sandboxPage` must be an object")
                    sandbox_page = {}
                sandbox_id = sandbox_page.get("id") or "(unset)"
                confirmed = cfg.get("styleProfileConfirmed", False)
                if not isinstance(confirmed, bool):
                    project_errors.append("project.config.json: `styleProfileConfirmed` must be a boolean")
                    confirmed = False
                profile_status = cfg.get("styleProfileStatus")
                if profile_status is None:
                    profile_status = "user-confirmed" if confirmed else "uninitialized"
                if profile_status not in {"uninitialized", "inferred", "user-confirmed"}:
                    project_errors.append(
                        "project.config.json: `styleProfileStatus` must be uninitialized, inferred, or user-confirmed"
                    )
                if confirmed and profile_status != "user-confirmed":
                    project_errors.append(
                        "project.config.json: confirmed profiles must use `styleProfileStatus: user-confirmed`"
                    )
                if profile_status == "user-confirmed" and not confirmed:
                    project_errors.append(
                        "project.config.json: `styleProfileConfirmed` must be true when status is user-confirmed"
                    )
                viewport = cfg.get("defaultViewport", {})
                if not isinstance(viewport, dict) or not all(
                    isinstance(viewport.get(axis), (int, float)) and viewport.get(axis) > 0
                    for axis in ("width", "height")
                ):
                    project_errors.append("project.config.json: defaultViewport width/height must be positive numbers")
                if profile_status == "uninitialized":
                    project_warnings.append("style profile is uninitialized")
                elif profile_status == "inferred":
                    project_warnings.append(
                        "style profile is inferred (safe for sandbox/HTML; confirm before production design-system changes)"
                    )
                print(f"  Output mode      : {output_mode}")
                print(f"  Figma fileKey    : {file_key}")
                print(f"  Sandbox page ID  : {sandbox_id}")
                print(f"  Style status     : {profile_status}")
                print(f"  Style confirmed  : {confirmed}")
            except (json.JSONDecodeError, ValueError) as exc:
                print(f"  project.config.json : INVALID ({exc})")
                project_errors.append(f"invalid project.config.json: {exc}")
        else:
            print("  project.config.json : missing")

        if tokens_file.exists():
            try:
                tokens = json.loads(tokens_file.read_text(encoding="utf-8"))
                if not isinstance(tokens, dict):
                    raise ValueError("root value must be a JSON object")
            except (json.JSONDecodeError, ValueError) as exc:
                print(f"  tokens.json         : INVALID JSON ({exc})")
                project_errors.append(f"invalid tokens.json: {exc}")

        proj_rules = parse_rules(rules_file)
        print(f"  Project rules    : {len(proj_rules)} rules")

        if missing_pack_files:
            print(f"  Missing files    : {', '.join(missing_pack_files)}")

    if project_warnings:
        print("\nWarnings:")
        for warning in project_warnings:
            print(f"  [WARN] {warning}")
    if project_errors:
        print("\nProject errors:")
        for error in project_errors:
            print(f"  [ERROR] {error}")

    healthy = py_ok and not missing and not project_errors
    print(f"\nOverall      : {'HEALTHY' if healthy else 'UNHEALTHY'}")
    return 0 if healthy else 1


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

    p_doc = sub.add_parser("doctor", help="Check skill installation health and workspace pack status")
    p_doc.add_argument("--project-dir", default=".", help="Target workspace root (default: .)")
    p_doc.set_defaults(func=cmd_doctor)

    return p


def main() -> int:
    configure_utf8_stdio()
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
