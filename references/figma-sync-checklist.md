# Figma Sync & Design Lint Checklist (Universal)

Run this checklist on every Figma delivery before presenting work to the user.

---

## 1. Critical Figma Plugin API Gotchas
1. **Bootstrap Is Read-Only**: During Phase 0, use discovery and
   `get_screenshot` only. Do not create temporary capture frames, screenshot
   boards, or placeholder drafts in the sandbox. Canvas mutations begin only
   when building the requested Phase 2 deliverable.
2. **Load Skills First**: Load `figma-use` (and `figma-generate-design` when
   composing screens) and pass `skillNames` on mutating `use_figma` calls.
3. **Single Page Switch per Call**: Page context resets to page 0 at the start
   of every `use_figma` call. Extract hashes or clone frames on page 0 first,
   then call `await figma.setCurrentPageAsync(targetPage)` **at most once**.
4. **Append Before `FILL`**: Always `parent.appendChild(child)` BEFORE setting
   `child.layoutSizingHorizontal = "FILL"` or `layoutSizingVertical = "FILL"`.
5. **Resize Before `AUTO` / Multi-line Text Order**:
   - Call `frame.resize(w, h)` BEFORE setting `primaryAxisSizingMode = "AUTO"`
     (`resize()` silently resets sizing modes to `"FIXED"` and causes clipping).
   - For wrapping text: load font -> `await t.setTextStyleIdAsync(style.id)` ->
     `t.resize(width, 10)` -> `t.textAutoResize = "HEIGHT"` -> `t.characters = ...`.
6. **Color Format**: RGB values are `0–1` (never `0–255`), `{r, g, b}` only (no
   `a` inside `color`; opacity lives on the paint object).
7. **Cleanup Temp `generate_image` Nodes**: Calling `generate_image` without
   `nodeId` drops a temporary frame onto page 0. Always extract its `imageHash`
   and call `.remove()` on that temporary node inside your `use_figma` script.
8. **Seamless Image Blending**:
   - On bright/cream/white surfaces: generate on pure `#FFFFFF` white and apply
     `blendMode = "MULTIPLY"` (zero rectangular edge!).
   - On dark spotlight surfaces: generate on pure `#000000` black, place a soft
     dark radial focal vignette behind it so background text doesn't bleed
     through, and apply `blendMode = "SCREEN"`.
9. **Vertical Dashed Dividers**: Prefer a crisp `VectorNode` path
   (`M 0 0 L 0 36`) with `dashPattern: [3, 3]` rather than rotating a `LineNode`
   (rotating a line around its top-left origin shifts it out of alignment).

---

## 2. Programmatic Audit (Run at End of Every `use_figma` Build Script)
Include this check on all newly created UI text nodes and return the summary:

```js
let unboundCount = 0;
let minFontSize = 999;
let zeroWidthTexts = 0;
for (const t of createdTexts) {
  if (!t.textStyleId || t.textStyleId === "") unboundCount++;
  const fs = typeof t.fontSize === "number" ? t.fontSize : 0;
  if (fs < minFontSize) minFontSize = fs;
  if (t.width <= 0 || t.height <= 0) zeroWidthTexts++;
}
// Must pass: unboundCount === 0 && minFontSize >= 12 && zeroWidthTexts === 0
```

---

## 3. Mandatory Visual Lint (Screenshot Inspection)
1. Capture **one** high-resolution screenshot (`get_screenshot`,
   `maxDimension: 1600–2400`) of the newly created Section or updated frames.
2. Download and visually inspect the PNG via `read_file`.
3. Check every item:
   - [ ] Zero clipped or truncated text
   - [ ] Zero overlapping icons, tags, or labels
   - [ ] Zero visible rectangular image seam around 3D/generated visuals
   - [ ] Balanced optical centering & breathing room inside viewport
   - [ ] Crisp contrast on buttons, badges, and close icons (`×`) over scrims
   - [ ] All applicable `UNIV-*` and project `PROJ-*` rules respected
4. If any defect is spotted, apply **one** targeted polish script and verify
   once with a final screenshot before replying.
