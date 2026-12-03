# Project Golden Eval Cases & Visual Audit Rubric

Use these baseline scenarios whenever adding new rules to `rules.md` to ensure
improvements fix targeted problems without causing regressions elsewhere.

## 5-Point Visual Audit Rubric (Score 1–5 each)
1. **Business Landing Fidelity**: Preserves all production fields, safety areas, and navigation contracts (`UNIV-001`, `UNIV-005`).
2. **Typography & Token Compliance**: Reuses real local Text Styles / `tokens.json` and meets readability baseline (`UNIV-002`).
3. **Priority & Visual Restraint**: Visual investment accurately matches Tier 1 / 2 / 3 priority (`UNIV-003`).
4. **Style-Profile Homogeneity**: Visual medium (photo/3D/vector/line/type), empty-state pattern, density, and localization strictly match `style-profile.md` (`UNIV-004`).
5. **Pixel & Engineering Execution**: Zero clipping, zero overlap, zero blending seams, clean Auto Layout / Flexbox structure (`UNIV-005`).

## Golden Regression Scenarios
| Eval ID | Page / Flow | Must-Pass Assertions |
| :--- | :--- | :--- |
| `EVAL-01` | _Add your first key flow here_ | _Must-pass visual, style-profile & business assertions_ |
