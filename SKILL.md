---
name: design-workbench
description: >-
  Universal AI-native UI/UX design workbench skill for any mobile or web product
  (inspired by TaoDesign knowledge engineering). Automatically bootstraps a
  project-scoped `.design-workbench/` knowledge pack from any Figma file or
  codebase (tokens, local Text Styles, components, protected pages), enforces
  cross-project visual craft redlines (100% local Text Styles >=12px, priority
  tiering, anti-AI-slop, empty-state consistency, modern light-craft
  frame-breaking campaign modals), runs mandatory visual & programmatic Design
  Lint, syncs cleanly to a sandbox Figma page, and distills user design
  critiques into persistent Git-shareable project rules.
---

# Design Workbench (Universal AI-Native Design Skill)

A portable, self-evolving design workbench that works on **any computer, any
Figma file, any codebase, and any Agent Skills–compatible client** (Antigravity,
Cursor, Codex, Claude Code, Gemini CLI).

It cleanly separates:
1. **Universal Engine (this skill folder)**: Workflow protocol, cross-project
   craft redlines (`references/universal-rules.md`), Figma discovery script,
   templates, and rule-distillation CLI.
2. **Project Knowledge Pack (`<workspace>/.design-workbench/`)**: Project-only
   Figma `fileKey`, protected/sandbox pages, tokens, local Text Style IDs,
   component contracts, and team-specific distilled rules (committed to Git so
   the whole team shares one evolving design brain).

---

## Core Principles

1. **Knowledge Before Pixels**: Always read the project's `.design-workbench/`
   pack and `references/universal-rules.md` before designing.
2. **Zero Hardcoding & Safe Non-Destructive Output**: Never mutate production or
   master component pages. Always clone real screens onto the project's
   configured sandbox page (`sandboxPageId`).
3. **Deterministic vs. Creative Split**:
   - Small deterministic edits (copy, color token swap, spacing tweak) -> patch
     target nodes directly.
   - Layout exploration, new modules, or campaign modals -> generate **2–3
     structured variants** side by side (including at least 1 modern light-craft
     frame-breaking option for Tier 1 strong-campaign tasks per `UNIV-007`).
4. **Human-in-the-Loop Self-Evolution**: Every design critique from the user is
   a candidate rule. Propose a concise rule and persist it to the project's
   `.design-workbench/rules.md` (or global `universal-rules.md` if truly
   cross-project) after confirmation.

---

## 6-Phase Execution Protocol

### Phase 0: Project Detection & Auto-Bootstrap (First-Time Cold Start)
Before designing, check whether `<workspace>/.design-workbench/project.config.json`
exists.

- **If it EXISTS**: Proceed immediately to Phase 1 (load only what the current
  task needs).
- **If it DOES NOT EXIST**:
  1. Ask the user **one concise question**:
     - Their target **Figma file URL** (or whether this is a code-only web/app
       project without Figma) and which **sandbox/draft page** AI proposals
       should be placed on (default: create or use a dedicated `AI Drafts` page).
     - Any existing brand doc or core pages to protect (optional).
  2. Scaffold `<workspace>/.design-workbench/` by running:
     ```bash
     python <skill-dir>/scripts/distill_rule.py init --project-dir "<workspace>"
     ```
  3. **If Figma MCP is available**:
     - Load `figma-use` (mandatory prerequisite) and call `create_session` if
       supported.
     - Run the read-only discovery script [`references/bootstrap-script.js`](./references/bootstrap-script.js)
       via `use_figma` against the user's `fileKey`.
     - Populate `.design-workbench/project.config.json` (`fileKey`,
       `protectedPages`, `sandboxPageId`, `columnX`),
       `.design-workbench/tokens.json` (all Local Text Style IDs, font families,
       brand colors, color variables), and `.design-workbench/components.md`
       (discovered top-level production screens, master components, and
       empty-state illustration style).
  4. **If Code-only (no Figma)**:
     - Scan `tailwind.config.*`, CSS variables, or theme token files to populate
       `.design-workbench/tokens.json` and `.design-workbench/components.md`.
  5. Show the user a 5-line summary of the discovered tokens, protected pages,
     and output destination, then immediately proceed with their design task.

---

### Phase 1: Route, Load Knowledge & Classify Priority Tier
1. Read:
   - `<workspace>/.design-workbench/project.config.json`
   - `<workspace>/.design-workbench/tokens.json` (only relevant sections)
   - `<workspace>/.design-workbench/components.md` (matching screen/component)
   - [`references/universal-rules.md`](./references/universal-rules.md) (`UNIV-001`..`UNIV-007`)
   - `<workspace>/.design-workbench/rules.md` (project-specific distilled rules)
2. **Classify Visual Priority Tier (`UNIV-003`)** before drawing:
   - **Tier 1 (High — Hero Channels, Flagship Campaigns, First-Login / Growth Popups)**:
     Invest in bespoke visual craft. Generate stylized 3D UI material visuals
     (`UNIV-006`) and include at least 1 modern light-craft frame-breaking
     variant (`UNIV-007`). Never fake hero art with crude hand-coded SVG
     (`UNIV-004`).
   - **Tier 2 (Medium — Discovery Entry Cards, Featured Modules)**:
     Restrained light surface + 1 cohesive visual anchor; never overpower
     primary conversion CTAs.
   - **Tier 3 (Low — Utility / Secondary Detail Modules, Specs, Guarantees)**:
     Clean native surface + bound local Text Styles + standard controls; zero
     decorative noise.
3. **Empty State Check (`UNIV-005`)**:
   If designing an empty/error/ended state, inspect and strictly match the host
   app's existing empty-state illustration style (never mix 3D/photo into a flat
   vector system).

---

### Phase 2: Generate Multi-Variant Proposals
Choose the delivery surface matching the user's request:
- **Figma Production Output (Default when Figma MCP is connected)**:
  - Load `figma-use` (and `figma-generate-design` for composed screens) before
    calling `use_figma`.
  - Follow [`references/figma-sync-checklist.md`](./references/figma-sync-checklist.md).
  - Always clone real production frames from protected pages onto the configured
    `sandboxPageId` inside a new neatly labeled Section positioned clear of
    existing sections (never overwrite production frames).
  - Bind **100% of newly created UI text nodes** to the file's real local Figma
    Text Styles via `await t.setTextStyleIdAsync(style.id)` with readable font
    size `>= 12px` (`UNIV-002`).
  - Clean up any temporary `generate_image` frames dropped onto page 0 after
    extracting their `imageHash`.
- **Interactive Code-as-Canvas Preview (Web / Rapid Flows)**:
  - Build a clean self-contained HTML/React preview strictly using Flexbox and
    tokens from `.design-workbench/tokens.json` so layout maps 1:1 to Figma Auto
    Layout.

---

### Phase 3: Mandatory Visual & Rule Self-Audit (Design Lint)
Before replying, run both programmatic and visual checks from
[`references/figma-sync-checklist.md`](./references/figma-sync-checklist.md):
1. **Programmatic Audit**: Verify `unboundTextStyleCount === 0`,
   `minFontSize >= 12`, and `zeroWidthTextCount === 0` across all newly created
   UI text nodes.
2. **Visual Audit**: Capture **one** high-resolution screenshot (`get_screenshot`,
   `maxDimension: 1600–2400`) of the generated Section/screens and inspect it
   visually with `read_file`.
3. Verify zero text clipping, zero overlapping elements, zero rectangular image
   blending seams, crisp contrast, and adherence to every `P0`/`P1` rule.
4. If any defect is spotted, apply one targeted polish pass and verify once.

---

### Phase 4: Deliver & Compare
- Present clickable Figma deep links (or local preview links) with a concise
  variant comparison (trade-offs + clear recommendation) and brief audit summary.

---

### Phase 5: Self-Evolution — Distill Feedback Into Rules
Trigger whenever the user corrects a visual/layout/brand mistake OR explicitly
asks to remember a design rule:
1. Draft a concise, actionable rule (`Title`, `Priority: P0|P1`, `Scope`,
   `Root Cause`, `Do`, `Don't`).
2. Confirm with the user unless they explicitly instructed you to save it.
3. Persist via `scripts/distill_rule.py`:
   - **Project-specific rule (default)** -> writes to `<workspace>/.design-workbench/rules.md`:
     ```bash
     python <skill-dir>/scripts/distill_rule.py add \
       --project-dir "<workspace>" \
       --priority P0 --scope "PDP,Mobile" \
       --title "..." --cause "..." --do "..." --dont "..."
     ```
   - **Truly cross-project universal rule** -> add `--global` to append to
     `<skill-dir>/references/universal-rules.md`.
4. Verify with:
   ```bash
   python <skill-dir>/scripts/distill_rule.py list --project-dir "<workspace>"
   ```
5. Check `<workspace>/.design-workbench/eval-cases.md` to ensure no regression
   conflicts and add a regression assertion if appropriate.
