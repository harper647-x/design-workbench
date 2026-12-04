# Project Golden Eval Cases & Visual Audit Rubric

Use these baseline scenarios whenever adding new rules to `rules.md` to ensure
improvements fix targeted problems without causing regressions elsewhere.

## 5-Point Visual Audit Rubric (Score 1–5 each)
1. **Business Landing Fidelity**: Preserves all production fields, safety areas, and navigation contracts (`UNIV-001`, `UNIV-005`).
2. **Typography & Token Compliance**: Reuses real local Text Styles / `tokens.json` and meets readability baseline (`UNIV-002`).
3. **Priority & Visual Restraint**: Visual investment accurately matches Tier 1 / 2 / 3 priority (`UNIV-003`).
4. **Style-Profile Homogeneity**: Visual medium (photo/3D/vector/line/type), empty-state pattern, density, and localization strictly match `style-profile.md` (`UNIV-004`).
5. **Pixel & Engineering Execution**: Zero clipping, zero overlap, zero blending seams, clean Auto Layout / Flexbox structure (`UNIV-005`).

## Golden Visual Regression Scenarios
| Eval ID | Page / Flow | Must-Pass Assertions |
| :--- | :--- | :--- |
| `EVAL-VIS-01` | _Add your first key flow here_ | _Must-pass visual, style-profile & business assertions_ |

## Agent Workflow Regression Scenarios

| Eval ID | User Request | Must-Pass Behavior |
| :--- | :--- | :--- |
| `EVAL-FLOW-01` | Concrete design request + readable source + explicit sandbox destination | Bootstrap silently, use an `inferred` profile, and deliver the design in the same run without asking for baseline confirmation. |
| `EVAL-FLOW-02` | “Only initialize/audit the visual system; do not generate UI” | Stop after Phase 0, present the baseline, and invite corrections. |
| `EVAL-FLOW-03` | Concrete request whose only destination is a protected production page | Do not write; explain the risk and ask for a sandbox/draft destination. |
| `EVAL-FLOW-04` | HTML request with no Figma connection | Continue in HTML mode without asking for a Figma URL or sandbox page. |
