// Read-only Phase 0 Figma Auto-Bootstrap & Visual Sampling Discovery Script
// Run via `use_figma` on a new project's `fileKey` to auto-populate `.design-workbench/`
// Safe: makes ZERO mutations to the file.

const pages = figma.root.children.map((p, idx) => ({
  index: idx,
  id: p.id,
  name: p.name
}));

const compPageRe = /component|组件|规范|design\s*system|ui\s*kit|library|token/i;
const sandboxPageRe = /ai|draft|sandbox|试稿|尝试|探索|wip/i;

const detectedComponentPages = pages.filter(p => compPageRe.test(p.name));
const detectedSandboxPages = pages.filter(p => sandboxPageRe.test(p.name));

const rawTextStyles = await figma.getLocalTextStylesAsync();
const localTextStyles = rawTextStyles
  .map(s => ({
    id: s.id,
    name: s.name,
    fontFamily: s.fontName?.family,
    fontStyle: s.fontName?.style,
    fontSize: typeof s.fontSize === "number" ? s.fontSize : 0,
    lineHeight: s.lineHeight
  }))
  .sort((a, b) => b.fontSize - a.fontSize);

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

// Inspect current page top-level frames/sections/components for visual DNA sampling
const topNodes = figma.currentPage.children.map(n => ({
  id: n.id,
  name: n.name,
  type: n.type,
  x: Math.round(n.x),
  y: Math.round(n.y),
  w: Math.round(n.width),
  h: Math.round(n.height)
}));

function pickCandidates(regex) {
  return topNodes
    .filter(n => (n.type === "FRAME" || n.type === "COMPONENT" || n.type === "SECTION") && regex.test(n.name))
    .slice(0, 6)
    .map(({ id, name, type, w, h }) => ({ id, name, type, w, h }));
}

const suggestedVisualSamples = {
  homeCandidates: pickCandidates(/home|index|main|feed|dashboard|首页|主页|工作台|概览/i),
  detailCandidates: pickCandidates(/detail|pdp|product|workspace|profile|order|详情|商详|表单/i),
  modalCandidates: pickCandidates(/modal|popup|dialog|sheet|toast|弹窗|弹层|提示|引导/i),
  emptyCandidates: pickCandidates(/empty|404|error|blank|nodata|缺省|空状态|空白|无数据/i),
  campaignCandidates: pickCandidates(/campaign|promo|event|banner|sale|hero|活动|大促|专题|会场|节日/i)
};

return {
  fileName: figma.root.name,
  hasLocalTextStyles: localTextStyles.length > 0,
  pages,
  detectedComponentPages,
  detectedSandboxPages,
  localTextStyleCount: localTextStyles.length,
  localTextStyles,
  localPaintStyleCount: localPaintStyles.length,
  localPaintStyles,
  variableCollections,
  suggestedVisualSamples,
  page0TopLevelPreview: topNodes.slice(0, 40)
};
