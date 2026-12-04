// Read-only Phase 0 Figma Auto-Bootstrap & Visual Sampling Discovery Script
// Run via `use_figma` on a new project's `fileKey` to auto-populate `.design-workbench/`
// Safe: makes ZERO mutations to the file.

// Dynamic-page-access files lazily load page contents. Loading all pages is
// read-only and lets discovery find representative screens beyond page 0.
let allPagesLoaded = true;
let pageLoadError = null;
if (typeof figma.loadAllPagesAsync === "function") {
  try {
    await figma.loadAllPagesAsync();
  } catch (error) {
    // Continue with the current page instead of failing the whole bootstrap.
    allPagesLoaded = false;
    pageLoadError = String(error);
  }
}

const pageNodes = figma.root.children;
const scannablePageNodes = allPagesLoaded ? pageNodes : [figma.currentPage];
const pages = pageNodes.map((p, idx) => ({
  index: idx,
  id: p.id,
  name: p.name
}));

const compPageRe = /component|组件|规范|design\s*system|ui\s*kit|library|token/i;
const sandboxPageRe = /ai|draft|sandbox|试稿|尝试|探索|wip/i;

const detectedComponentPages = pages.filter(p => compPageRe.test(p.name));
const detectedSandboxPages = pages.filter(p => sandboxPageRe.test(p.name));
const candidateProductionPages = pages.filter(
  p => !compPageRe.test(p.name) && !sandboxPageRe.test(p.name)
);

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

const rawPaintStyles = await figma.getLocalPaintStylesAsync();
const localPaintStyles = rawPaintStyles.slice(0, 120).map(s => ({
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

function colorToHex(value) {
  if (!value || typeof value !== "object") return null;
  if (!["r", "g", "b"].every(k => typeof value[k] === "number")) return null;
  const channels = [value.r, value.g, value.b]
    .map(v => Math.round(Math.max(0, Math.min(1, v)) * 255).toString(16).padStart(2, "0"));
  if (typeof value.a === "number" && value.a < 1) {
    channels.push(Math.round(Math.max(0, Math.min(1, value.a)) * 255).toString(16).padStart(2, "0"));
  }
  return "#" + channels.join("").toUpperCase();
}

function serializeVariableValue(value) {
  if (value && typeof value === "object" && value.type === "VARIABLE_ALIAS") {
    return { type: "VARIABLE_ALIAS", id: value.id };
  }
  const hex = colorToHex(value);
  if (hex) return { type: "COLOR", hex, value };
  return value;
}

let variableCollections = [];
let localVariables = [];
let rawLocalVariableCount = 0;
let variableReadError = null;
try {
  const cols = await figma.variables.getLocalVariableCollectionsAsync();
  const collectionById = new Map(cols.map(c => [c.id, c]));
  variableCollections = cols.map(c => ({
    id: c.id,
    name: c.name,
    modes: c.modes,
    variableCount: c.variableIds.length
  }));
  const vars = await figma.variables.getLocalVariablesAsync();
  rawLocalVariableCount = vars.length;
  localVariables = vars.slice(0, 300).map(v => {
    const collection = collectionById.get(v.variableCollectionId);
    const modeNameById = new Map((collection?.modes || []).map(m => [m.modeId, m.name]));
    const valuesByMode = Object.fromEntries(
      Object.entries(v.valuesByMode || {}).map(([modeId, value]) => [
        modeNameById.get(modeId) || modeId,
        serializeVariableValue(value)
      ])
    );
    return {
      id: v.id,
      name: v.name,
      collectionId: v.variableCollectionId,
      collectionName: collection?.name || "",
      resolvedType: v.resolvedType,
      scopes: v.scopes,
      codeSyntax: v.codeSyntax,
      valuesByMode
    };
  });
} catch (error) {
  // File may not use local variables or the host may expose an older API.
  variableReadError = String(error);
}

// Inspect every page's top-level frames/sections/components for visual DNA sampling.
const allTopNodes = scannablePageNodes.flatMap(page => page.children.map(n => ({
  pageId: page.id,
  pageName: page.name,
  id: n.id,
  name: n.name,
  type: n.type,
  x: Math.round(n.x),
  y: Math.round(n.y),
  w: Math.round(n.width),
  h: Math.round(n.height)
})));

const currentPageTopNodes = allTopNodes.filter(n => n.pageId === figma.currentPage.id);

function pickCandidates(regex) {
  return allTopNodes
    .filter(n => (n.type === "FRAME" || n.type === "COMPONENT" || n.type === "SECTION") && regex.test(n.name))
    .slice(0, 8)
    .map(({ pageId, pageName, id, name, type, w, h }) => ({
      pageId, pageName, id, name, type, w, h
    }));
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
  allPagesLoaded,
  pageLoadError,
  hasLocalTextStyles: localTextStyles.length > 0,
  pages,
  detectedComponentPages,
  detectedSandboxPages,
  candidateProductionPages,
  localTextStyleCount: localTextStyles.length,
  localTextStyles,
  localPaintStyleCount: rawPaintStyles.length,
  localPaintStylesTruncated: rawPaintStyles.length > localPaintStyles.length,
  localPaintStyles,
  variableCollections,
  localVariableCount: rawLocalVariableCount,
  localVariablesTruncated: rawLocalVariableCount > localVariables.length,
  localVariables,
  variableReadError,
  suggestedVisualSamples,
  page0TopLevelPreview: currentPageTopNodes.slice(0, 40),
  allPageTopLevelPreview: allTopNodes.slice(0, 120),
  allPageTopLevelCount: allTopNodes.length
};
