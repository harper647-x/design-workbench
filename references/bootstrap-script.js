// Read-only Phase 0 Figma Auto-Bootstrap Discovery Script
// Run via `use_figma` on a new project's `fileKey` to auto-populate `.design-workbench/`
// Safe: makes ZERO mutations to the file.

const pages = figma.root.children.map((p, idx) => ({
  index: idx,
  id: p.id,
  name: p.name
}));

const localTextStyles = (await figma.getLocalTextStylesAsync()).map(s => ({
  id: s.id,
  name: s.name,
  fontFamily: s.fontName?.family,
  fontStyle: s.fontName?.style,
  fontSize: s.fontSize,
  lineHeight: s.lineHeight
}));

const localPaintStyles = (await figma.getLocalPaintStylesAsync()).slice(0, 60).map(s => ({
  id: s.id,
  name: s.name,
  paints: s.paints?.slice(0, 1).map(p => (
    p.type === "SOLID"
      ? {
          type: "SOLID",
          hex: "#" + [p.color.r, p.color.g, p.color.b]
            .map(v => Math.round(v * 255).toString(16).padStart(2, "0"))
            .join("")
            .toUpperCase(),
          opacity: p.opacity ?? 1
        }
      : { type: p.type }
  ))
}));

let variableCollections = [];
try {
  const cols = await figma.variables.getLocalVariableCollectionsAsync();
  variableCollections = cols.map(c => ({
    id: c.id,
    name: c.name,
    modes: c.modes,
    variableCount: c.variableIds.length
  }));
} catch (_) {
  // File may not use local variables
}

// Inspect top-level frames/sections on page 0 (current page) for quick reference
const page0Nodes = figma.currentPage.children.slice(0, 40).map(n => ({
  id: n.id,
  name: n.name,
  type: n.type,
  x: Math.round(n.x),
  y: Math.round(n.y),
  w: Math.round(n.width),
  h: Math.round(n.height)
}));

return {
  fileName: figma.root.name,
  pages,
  localTextStyleCount: localTextStyles.length,
  localTextStyles,
  localPaintStyleCount: localPaintStyles.length,
  localPaintStyles,
  variableCollections,
  page0TopLevelPreview: page0Nodes
};
