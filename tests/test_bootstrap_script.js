const assert = require("assert");
const fs = require("fs");
const path = require("path");

const scriptPath = path.join(__dirname, "..", "references", "bootstrap-script.js");
const source = fs.readFileSync(scriptPath, "utf8");
const runBootstrap = new Function("figma", `return (async () => {${source}})()`);

function frame(id, name, width = 375, height = 812) {
  return { id, name, type: "FRAME", x: 0, y: 0, width, height };
}

async function main() {
  let loadedAllPages = false;
  const pages = [
    { id: "0:1", name: "Foundations", children: [frame("1:1", "Color tokens")] },
    { id: "0:2", name: "Product", children: [
      frame("2:1", "Home Dashboard"),
      frame("2:2", "Checkout Empty State")
    ] },
    { id: "0:3", name: "AI Drafts", children: [] }
  ];
  const figma = {
    root: { name: "Demo", children: pages },
    currentPage: pages[0],
    loadAllPagesAsync: async () => { loadedAllPages = true; },
    getLocalTextStylesAsync: async () => [{
      id: "S:1", name: "Body", fontName: { family: "Inter", style: "Regular" },
      fontSize: 14, lineHeight: { unit: "PIXELS", value: 20 }
    }],
    getLocalPaintStylesAsync: async () => [{
      id: "P:1", name: "Brand/Primary",
      paints: [{ type: "SOLID", color: { r: 1, g: 0.2, b: 0 }, opacity: 1 }]
    }],
    variables: {
      getLocalVariableCollectionsAsync: async () => [{
        id: "VC:1", name: "Theme", modes: [{ modeId: "M:1", name: "Light" }],
        variableIds: ["V:1"]
      }],
      getLocalVariablesAsync: async () => [{
        id: "V:1", name: "color/brand", variableCollectionId: "VC:1",
        resolvedType: "COLOR", scopes: ["ALL_FILLS"], codeSyntax: {},
        valuesByMode: { "M:1": { r: 1, g: 0.2, b: 0, a: 0.5 } }
      }]
    }
  };

  const result = await runBootstrap(figma);
  assert.equal(loadedAllPages, true);
  assert.equal(result.suggestedVisualSamples.homeCandidates[0].pageId, "0:2");
  assert.equal(result.suggestedVisualSamples.emptyCandidates[0].id, "2:2");
  assert.equal(result.localVariables[0].valuesByMode.Light.hex, "#FF330080");
  assert.equal(result.localPaintStyleCount, 1);
  assert.deepEqual(result.detectedSandboxPages.map(page => page.id), ["0:3"]);
  assert.equal(result.allPageTopLevelCount, 3);

  const fallbackResult = await runBootstrap({
    ...figma,
    currentPage: pages[0],
    loadAllPagesAsync: async () => { throw new Error("page access unavailable"); }
  });
  assert.equal(fallbackResult.allPagesLoaded, false);
  assert.match(fallbackResult.pageLoadError, /page access unavailable/);
  assert.equal(fallbackResult.allPageTopLevelCount, 1);
  console.log("bootstrap discovery test passed");
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
