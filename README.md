# Design Workbench

AI-Native UI/UX 设计工作台 Skill，适用于 Antigravity、Cursor、Codex、Claude Code 等支持 Agent Skills 的客户端。

## 功能说明

- **自动建模项目规范**：首次接入时跨 Figma 页面扫描（或扫描前端代码库），提取字阶、Paint Styles、按 Collection/Mode 展开的颜色变量与母版组件，并采样原项目真实页面生成视觉风格档案（`style-profile.md`）。
- **双模式交付（Figma / 独立 HTML）**：连接了 Figma MCP 时直接在独立试稿页出稿；若没有 Figma 或未配置 Figma MCP，自动降级输出零构建、可直接在浏览器打开交互的多方案 HTML 预览页。
- **风格同源的多方案出稿**：不改动生产页面，在真实业务上下文中生成设计方案；高优核心需求会自动静默调研同类产品视觉结构，结合本项目 `style-profile.md` 与 `tokens.json` 直接输出风格同源的 UI 方案。
- **出稿强制走查（Design Lint）**：自动校验本地 Text Styles 绑定与可读字号，并在交付前截取高清图片完成视觉排错。
- **团队规则沉淀**：将评审修改意见蒸馏为项目级规则文件（`.design-workbench/rules.md`），随 Git 仓库共享复用。

## 30 秒上手

最稳妥的提示词包含四项：**参考来源、具体需求、安全输出位置、关键状态**。

```text
使用 $design-workbench，根据这个源页面：[Figma/文件/截图]
完成：[具体页面或功能，以及业务目标]
输出到：[Figma AI 试稿页/目标节点，或说明输出 HTML]
覆盖：[默认、空态、成功、售罄、长文案等关键状态]
直接完成设计与走查，不需要在视觉基线提取后停下来确认。
```

只要输出位置是明确的试稿区，Skill 会在首次扫描后继续出稿，不会因为
`style-profile.md` 尚未由用户确认而中断。只有生产页风险、源文件无法访问、
输出位置不明确或关键业务决策缺失时才会提问。

更多场景可直接复制 [完整使用指南](references/usage-guide.md)。

## 目录结构

```text
design-workbench/
├── SKILL.md                         # 6 阶段设计工作流
├── README.md
├── LICENSE
├── agents/
│   └── openai.yaml                  # Skill 列表展示与默认调用提示
├── references/
│   ├── universal-rules.md           # 通用设计原则 (UNIV-001..005)
│   ├── figma-sync-checklist.md      # Figma 规范与走查清单
│   ├── bootstrap-script.js          # Figma 只读初始化脚本
│   ├── usage-guide.md               # 用户可复制的调用示例
│   └── templates/                   # .design-workbench/ 项目模板
│       ├── project.config.json
│       ├── style-profile.md
│       ├── tokens.json
│       ├── components.md
│       ├── rules.md
│       └── eval-cases.md
└── scripts/
    └── distill_rule.py              # CLI (init / add / list / doctor)
```

## 安装

### 方式一：Git 安装

```bash
# Antigravity / Codex / Cursor
git clone https://github.com/harper647-x/design-workbench.git ~/.agents/skills/design-workbench

# Claude Code
git clone https://github.com/harper647-x/design-workbench.git ~/.claude/skills/design-workbench
```

### 方式二：免 Git 安装（自动备份旧版本）

**Windows (PowerShell)**

```powershell
$skillsDir = "$HOME\.agents\skills"
$target = "$skillsDir\design-workbench"
$scratch = Join-Path $env:TEMP ("design-workbench-" + [guid]::NewGuid())
$archive = "$scratch.zip"
New-Item -ItemType Directory -Force -Path $skillsDir, $scratch | Out-Null
Invoke-WebRequest "https://github.com/harper647-x/design-workbench/archive/refs/heads/main.zip" -OutFile $archive
Expand-Archive $archive $scratch -Force
if (Test-Path $target) {
  Move-Item $target "$target.backup-$(Get-Date -Format yyyyMMddHHmmss)"
}
Move-Item "$scratch\design-workbench-main" $target
Remove-Item -LiteralPath $archive
Remove-Item -LiteralPath $scratch
```

**macOS / Linux**

```bash
skills_dir="$HOME/.agents/skills"
target="$skills_dir/design-workbench"
scratch="$(mktemp -d)"
trap 'rm -rf -- "$scratch"' EXIT
mkdir -p "$skills_dir"
curl -fsSL https://github.com/harper647-x/design-workbench/archive/refs/heads/main.zip -o "$scratch/design-workbench.zip"
unzip -q "$scratch/design-workbench.zip" -d "$scratch"
if [ -e "$target" ]; then
  mv "$target" "${target}.backup-$(date +%Y%m%d%H%M%S)"
fi
mv "$scratch/design-workbench-main" "$target"
```

### 方式三：由 AI Agent 安装

```text
请帮我把 https://github.com/harper647-x/design-workbench 安装到本地 skills 目录（~/.agents/skills/design-workbench），并运行 scripts/distill_rule.py doctor 检查安装状态。
```

## 环境自检

```bash
python ~/.agents/skills/design-workbench/scripts/distill_rule.py doctor
```

> 如需直接写入 Figma 画布与截图走查，请在客户端配置官方 Figma MCP；未连接 Figma MCP 时默认自动输出单文件交互式 HTML 预览页。
>
> `doctor` 会对已初始化项目的必需文件、JSON、输出模式和 Viewport
> 执行严格校验；发现损坏配置时返回非零退出码。`inferred` 视觉档案可以安全
> 用于试稿页或 HTML，只有生产级设计系统修改才需要先人工确认。

## 常用调用方式

1. **直接根据 Figma 出设计稿**

   ```text
   使用 $design-workbench，根据这个源页面：[Figma 链接]，设计[具体需求]；
   输出到：[AI 试稿页/目标节点]，覆盖[关键状态]，直接完成设计和走查。
   ```

2. **没有 Figma，直接输出 HTML**

   ```text
   使用 $design-workbench，为[产品与用户]设计[页面/功能]，目标是[业务目标]；
   没有 Figma，请输出 2–3 个可交互 HTML 方案并推荐一个。
   ```

3. **只初始化规范，不生成界面**

   ```text
   使用 $design-workbench，只扫描并初始化这个项目的视觉基线：[链接/路径]；
   先不要生成新界面，完成后把视觉方向发给我确认。
   ```

4. **沉淀项目规则**

   ```text
   使用 $design-workbench 记住这条规范：所有价格数字使用品牌主色左对齐，
   并沉淀到当前项目规则库。
   ```

## CLI 命令

```bash
python scripts/distill_rule.py init --project-dir /path/to/project
python scripts/distill_rule.py list --project-dir /path/to/project
python scripts/distill_rule.py add --project-dir /path/to/project --priority P0 --scope "Home" --title "..." --cause "..." --do "..." --dont "..."
python scripts/distill_rule.py doctor --project-dir /path/to/project
```

CLI 会主动将标准输出切换为 UTF-8，因此中文规则标题在 Windows 的旧代码页
终端中也能正常使用。

## 开发与测试

```bash
python -m unittest discover -s tests -v
node tests/test_bootstrap_script.js
```

GitHub Actions 会在 Windows、macOS、Linux 以及 Python 3.8/3.13 上运行同一套测试。

## 更新

```bash
cd ~/.agents/skills/design-workbench && git pull
```
