---
name: design-workbench
description: >-
  Design or refine mobile and web UI from real Figma screens, code, HTML, or
  screenshots. Bootstrap project-specific tokens and visual DNA, then deliver
  non-destructive Figma sandbox proposals or interactive HTML with business
  states and Design Lint. Use for concrete UI creation, visual-system bootstrap,
  or design-rule distillation; not for generic UX advice with no artifact work.
---

# Design Workbench (Universal AI-Native Design Skill · v2.2)

A portable, domain-agnostic, self-evolving design workbench that works on
**any computer, any Figma file, any codebase, and any Agent Skills–compatible
client** (Antigravity, Cursor, Codex, Claude Code, Gemini CLI).

It cleanly separates **three layers** so nothing from one brand ever leaks into another:
1. **Universal Engine (this skill folder)**: Domain-agnostic workflow, 5 truly
   cross-project principles (`references/universal-rules.md`), Figma discovery
   & visual sampling checklist, templates, and CLI (`scripts/distill_rule.py`).
2. **Project Visual DNA & Tokens (`<workspace>/.design-workbench/`)**: Auto-bootstrapped
   per project — `style-profile.md` (captured visual medium, density, empty-state
   pattern, copy/currency), `tokens.json`, `components.md`, `project.config.json`.
3. **Project Distilled Rules (`<workspace>/.design-workbench/rules.md`)**: Team-specific
   business & UX rules evolved from real reviews and committed to Git.

---

## Core Principles

1. **Knowledge & Visual DNA Before Pixels**: Read both hard tokens (`tokens.json`)
   and soft visual DNA (`style-profile.md`) before drawing. Match the host
   product's actual visual medium — whether real photography, stylized 3D, flat
   vector, minimal line icons, or data-first typography.
2. **Zero Cross-Brand Bias**: Never force one app's style (e.g., flat cartoon
   illustrations or 3D clay assets) onto another product without confirming
   against its `style-profile.md`.
3. **Non-Destructive Real Context (`UNIV-001`)**: Never mutate production or
   master component pages. Clone real screens onto the project's `sandboxPage`.
4. **Business-First & Engineering-Ready (`UNIV-005`)**: Clarify the business
   goal, tap destination, and required states (default, empty, success, long copy)
   before generating layouts; use Auto Layout / Flexbox so engineers can build 1:1.

## Intent Routing: Finish the Requested Deliverable

Classify the request before Phase 0. Do not turn setup into an unnecessary user
checkpoint.

- **Direct Design Task (default)**: The user requests a concrete UI deliverable
  and provides enough source context plus a safe destination (a Figma draft/
  sandbox page or HTML output). Bootstrap missing project knowledge silently,
  mark the profile as `inferred`, and continue through delivery in the same run.
  The request to create the deliverable is sufficient authorization to write to
  the stated sandbox; do not ask the user to reconfirm extracted colors, fonts,
  or visual direction first.
- **Setup / Audit Only**: The user explicitly asks to initialize, extract,
  inspect, audit, or review the design system without requesting a UI
  deliverable. Stop after Phase 0, present the baseline, and invite corrections.
- **Clarification Required**: Pause only when continuing would risk changing a
  protected/production page, no safe output destination can be determined,
  required source access is unavailable, or a missing business decision would
  materially change the deliverable. Optional benchmarks and an unconfirmed but
  coherent inferred style profile are never blockers.

When the user asks how to invoke the skill, read
[`references/usage-guide.md`](./references/usage-guide.md) and provide the
smallest relevant copy-paste example.

---

## 6-Phase Execution Protocol

### Phase 0: Project Detection & Visual DNA Auto-Bootstrap (First-Time Cold Start)
Before designing, check whether `<workspace>/.design-workbench/project.config.json`
and `<workspace>/.design-workbench/style-profile.md` exist. Read
`styleProfileStatus` when present (`uninitialized`, `inferred`, or
`user-confirmed`); `styleProfileConfirmed` remains a backward-compatible alias
for `user-confirmed`.

- **If the project pack exists and its profile is `inferred` or
  `user-confirmed`**: Proceed directly to Phase 1 for sandbox/HTML work.
- **If the pack is missing or `uninitialized`**:
  1. Reuse information already present in the user's request. Ask **one concise
     onboarding question only if a blocking input is missing**: the source
     Figma/file context, a safe Figma sandbox/draft destination (for Figma
     output), or enough product context to choose the correct business pattern.
     Benchmark apps are optional and must not block work. If Figma is absent,
     automatically use standalone HTML mode.
  2. Scaffold `<workspace>/.design-workbench/` by running:
     ```bash
     python <skill-dir>/scripts/distill_rule.py init --project-dir "<workspace>"
     ```
  3. **If Figma MCP is connected AND user provides a Figma URL**:
     - Load `figma-use` (mandatory prerequisite) and call `create_session` if supported.
     - Run the read-only discovery script [`references/bootstrap-script.js`](./references/bootstrap-script.js)
       via `use_figma` against the user's `fileKey`.
     - Keep Phase 0 read-only inside Figma. Capture representative nodes with
       `get_screenshot`; do not create, paste, or label temporary "capture
       drafts" on the canvas. The first canvas mutation must belong to the
       requested Phase 2 deliverable on the confirmed sandbox page.
     - Review `candidateProductionPages` before marking protected pages; never
       assume every non-library page is production. Populate `project.config.json`
       (`fileKey`, confirmed `protectedPages`, `componentLibraryPages`,
       `sandboxPage`), `tokens.json` (Local Text Style IDs, paint styles, and
       exact `localVariables` values by collection/mode), and `components.md`
       (`suggestedVisualSamples`, including each sample's `pageId`).
     - **Visual DNA Sampling (Critical)**: Pick **2–4 representative frames**
       from `suggestedVisualSamples` (typically Home/Dashboard, Core Detail,
       Native Modal, and Empty State), call `get_screenshot` on them, and
       visually inspect them with `read_file` to synthesize `.design-workbench/style-profile.md`
       (visual medium for Tier 1/2/3, empty-state style, corner radius, density,
       icon style, UI language & currency).
  4. **If No Figma / No Figma MCP Connected (HTML Mode)**:
     - Set `"outputMode": "html"` (or keep `"auto"`) in `project.config.json`.
     - Scan any codebase style files (`tailwind.config.*`, CSS variables,
       theme tokens, UI components) AND inspect any screenshots/references the
       user shared via `read_file` to populate `tokens.json`, `components.md`,
       and `style-profile.md` (if starting from scratch with only a product
       description, propose a clean `style-profile.md` aligned with the domain).
  5. Set `styleProfileStatus` according to evidence:
     - `inferred`: synthesized from real screens/code and safe to use for the
       current sandbox or HTML task without pausing.
     - `user-confirmed`: the user explicitly approved or corrected the profile.
     Keep `styleProfileConfirmed` synchronized for backward compatibility.
  6. **Continue or Stop by Intent**:
     - Direct Design Task: continue immediately to Phase 1. Include a short
       baseline summary in the final delivery; never claim a temporary capture
       or discovery screenshot is the requested design.
     - Setup / Audit Only: present protected pages vs. sandbox, typography and
       brand tokens, and the Visual Direction Matrix, then ask for corrections.
     - Clarification Required: state the exact risk or missing decision and ask
       only the question needed to unblock it.

---

### Phase 1: Business Brief, Priority Tier & Progressive Load
1. Read `<workspace>/.design-workbench/project.config.json`, `style-profile.md`,
   relevant slices of `tokens.json` & `components.md`,
   [`references/universal-rules.md`](./references/universal-rules.md) (`UNIV-001`..`UNIV-005`),
   and `<workspace>/.design-workbench/rules.md`.
2. **Form a Concise Business & State Brief** before drawing:
   - **Business Goal & Tap Destination**: What action drives value and where does each CTA navigate?
   - **Priority Tier (`UNIV-003`)**:
     - **Tier 1 (High — Hero / Campaign / Onboarding or Growth Popup)**: Invest
       in bespoke visual craft using the **exact visual medium specified in `style-profile.md`**
       (e.g., real lifestyle photography, stylized 3D, or bold editorial typography).
       For high-energy operational campaigns/modals where brand tone allows,
       include at least 1 high-impact/frame-breaking option alongside clean options.
     - **Tier 2 (Medium — Discovery Entry / Embedded Module)**: Light container,
       1 clear focal element, subordinate to primary purchase/conversion CTA.
     - **Tier 3 (Low — Utility / Specs / Settings / Secondary Modules)**: Clean
       native surface, bound local Text Styles, standard controls, zero clutter.
   - **Key States & Localization**: Cover necessary companion states (e.g.,
     claimable -> claimed, empty/ended state matching `style-profile.md`,
     long-copy wrap boundary) using authentic domain copy, currency, and entities.
   - Ask 1–2 quick questions only if critical business logic is genuinely
     ambiguous and materially changes the result. Otherwise make a reversible
     assumption, record it in the delivery, and keep working.

---

### Phase 1.5: Silent Visual & Pattern Research (Conditional)
Perform fast, silent competitive benchmarking without interrupting the user:
1. **When to Trigger**:
   - Automatically run for **`Tier 1` high-impact tasks** (flagship campaigns,
     new hero channels, growth/onboarding popups, major landing pages); OR
   - Whenever the user explicitly asks to benchmark peers or uploads reference images.
   - **Skip** for `Tier 2` minor updates, `Tier 3` utility modules, and small edits.
2. **3-Tier Graceful Source Strategy (Never Block)**:
   - *Tier A — User-supplied reference images* (highest priority): inspect directly via `read_file`.
   - *Tier B — Public web / UI pattern lookup*: search peer products listed in
     `project.config.json` (`businessContext.benchmarkProducts`) or leading apps
     in the same `businessContext.industry` via `search_web` / accessible public
     previews (strictly follow platform rules — never bypass login walls,
     CAPTCHAs, or anti-bot gates).
   - *Tier C — Offline / restricted fallback*: if search is unavailable or
     sources are gated, draw on established domain interaction patterns and
     proceed without blocking.
3. **Extract -> Filter -> Translate Firewall (`UNIV-004`)**:
   - **Extract**: layout skeleton, visual hierarchy, spatial layering / frame-breaking
     mechanics, conversion hooks, and whitespace rhythm.
   - **Filter**: discard any palette, material, or decorative trope that conflicts
     with `.design-workbench/style-profile.md`.
   - **Translate**: rebuild the selected pattern 100% using the host project's
     `tokens.json` (local Text Styles, brand palette, radii, copy/currency).
4. **Silent Output Rule**:
   - Do **NOT** output a standalone research report or pause to ask for
     approval on research conclusions. Feed the conclusions straight into Phase 2
     and deliver the finished UI proposals directly.

---

### Phase 2: Generate Multi-Variant Proposals
- **Deterministic small edits** (copy/token/padding tweak): Patch target nodes or
  code directly.
- **New layouts, modules, or Tier 1 flows**: Generate **2–3 structured variants**
  (and companion states if flow-critical) side by side.
- **Select Delivery Mode (`project.config.json` -> `outputMode`)**:
  - **Mode A — Figma Output** *(when Figma MCP is connected AND `figma.fileKey` is configured, unless user explicitly asks for HTML)*:
    - Load `figma-use` (and `figma-generate-design` for composed screens) before `use_figma`.
    - Follow [`references/figma-sync-checklist.md`](./references/figma-sync-checklist.md).
    - Clone real production frames onto `sandboxPage` inside a neatly labeled Section.
    - Bind **100% of new UI text nodes** to Local Text Styles via `await t.setTextStyleIdAsync(style.id)` (when `hasLocalTextStyles === true`), respecting platform readability (`>= 12px`, `UNIV-002`).
    - Match visual medium strictly to `style-profile.md` (and never fake hero art with crude SVG blocks, `UNIV-004`).
    - Clean up temporary `generate_image` frames on page 0 after extracting `imageHash`.
  - **Mode B — Standalone Interactive HTML Output** *(automatic fallback when user has NO Figma file, NO Figma MCP connected, OR explicitly requests HTML)*:
    - Write a single **self-contained, zero-build HTML file** into
      `<workspace>/<htmlOutputDir>/<feature>-preview.html` (default
      `.design-workbench/previews/<feature>-preview.html`) that opens cleanly
      directly in any browser (`file://` or local static server).
    - Render all **2–3 variants** side-by-side in authentic viewport frames
      (`defaultViewport` from `project.config.json`, e.g., `375×812` mobile
      mockups or responsive desktop switcher for Web apps), topped by a concise
      comparison header.
    - Include working **vanilla JS interactive state controls** (e.g., modal
      trigger/dismiss, claimable -> claimed state, empty/default toggle, tab
      switches) with zero external build tools.
    - Define `:root` CSS variables mapped **1:1** from `.design-workbench/tokens.json`,
      build strictly with **Flexbox & CSS Grid** (ready for engineering handoff
      or later Figma porting), enforce `>= 12px` readable typography (`UNIV-002`),
      and honor `.design-workbench/style-profile.md` (`UNIV-004` — use generated/real
      images or clean CSS/HTML layout rather than crude hand-coded SVG hero art).

---

### Phase 3: Mandatory Visual & Rule Self-Audit (Design Lint)
Run the checks matching your output mode:
1. **Figma Mode** (per [`references/figma-sync-checklist.md`](./references/figma-sync-checklist.md)):
   - Programmatic check: `unboundCount === 0` (when file has Local Text Styles),
     `minFontSize >= 12`, `zeroWidthTexts === 0`.
   - Visual check: capture **one** high-res screenshot (`get_screenshot`,
     `maxDimension: 1600–2400`) and inspect via `read_file` for zero clipping,
     zero overlap, zero blending seams, crisp contrast, authentic business copy,
     and 100% alignment with `style-profile.md`.
2. **HTML Mode**:
   - Inspect generated HTML/CSS to confirm `tokens.json` CSS variable mapping,
     `font-size >= 12px` on all readable text, responsive Flexbox/Grid overflow
     safety (`overflow-wrap`, zero horizontal clipping), and valid local/inline
     assets (no broken image paths).
   - When a browser preview/screenshot tool is available in the client, capture a
     screenshot of the rendered HTML page and visually inspect it via `read_file`.
3. If any defect appears, run one targeted fix pass and verify once.
4. Run `python <skill-dir>/scripts/distill_rule.py doctor --project-dir
   "<workspace>"`. Treat `UNHEALTHY` as blocking. An `inferred` style profile is
   a non-blocking warning for sandbox/HTML output; require explicit confirmation
   only before reclassifying a page as protected/production or performing a
   production-facing design-system update.

---

### Phase 4: Deliver & Compare
- Deliver clickable Figma deep links **or** clickable local `.html` file links
  (`file:///...`), along with a concise comparison table (variant intent,
  trade-offs, recommendation, and key audit checks). If in HTML mode, remind the
  user they can open the `.html` file directly in any browser to click through
  the variants and interactive states.

---

### Phase 5: Self-Evolution — Distill Feedback Into Project Knowledge
Whenever the user corrects a visual/business/UX issue or asks to remember a norm:
- **Visual Direction / Medium adjustment** (e.g., "use real photography here, not 3D")
  -> update `<workspace>/.design-workbench/style-profile.md`.
- **Project UX / Business / Layout Rule**
  -> persist via `scripts/distill_rule.py add --project-dir "<workspace>" ...`
  into `<workspace>/.design-workbench/rules.md` (`PROJ-XXX`).
- **Truly cross-project process/craft principle** (rare, domain-agnostic only)
  -> persist via `--global` into `references/universal-rules.md` (`UNIV-XXX`).
- Verify rules with `python <skill-dir>/scripts/distill_rule.py list --project-dir "<workspace>"`
  and update `.design-workbench/eval-cases.md` when appropriate.
