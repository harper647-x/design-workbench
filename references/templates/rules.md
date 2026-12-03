# Project-Specific Distilled Design Rules

Rules in this file are specific to **this project's** business logic, visual
identity, and team review preferences. They stack on top of the skill's
`universal-rules.md` (`UNIV-001`..`UNIV-007`).

Add new rules via:
```bash
python <skill-dir>/scripts/distill_rule.py add --project-dir . --priority P0 --scope "Home,Mobile" --title "..." --cause "..." --do "..." --dont "..."
```
