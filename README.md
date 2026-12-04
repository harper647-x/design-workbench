# Design Workbench

AI-Native UI/UX 设计工作台 Skill，适用于 Antigravity、Cursor、Codex、Claude Code 等支持 Agent Skills 的客户端。

## 功能说明

- **自动建模项目规范**：首次接入时跨 Figma 页面扫描（或扫描前端代码库），提取字阶、Paint Styles、按 Collection/Mode 展开的颜色变量与母版组件，并采样原项目真实页面生成视觉风格档案（`style-profile.md`）。
- **双模式交付（Figma / 独立 HTML）**：连接了 Figma MCP 时直接在独立试稿页出稿；若没有 Figma 或未配置 Figma MCP，自动降级输出零构建、可直接在浏览器打开交互的多方案 HTML 预览页。
- **风格同源的多方案出稿**：不改动生产页面，在真实业务上下文中生成设计方案；高优核心需求会自动静默调研同类产品视觉结构，结合本项目 `style-profile.md` 与 `tokens.json` 直接输出风格同源的 UI 方案。
- **出稿强制走查（Design Lint）**：自动校验本地 Text Styles 绑定与可读字号，并在交付前截取高清图片完成视觉排错。
- **团队规则沉淀**：将评审修改意见蒸馏为项目级规则文件（`.design-workbench/rules.md`），随 Git 仓库共享复用。

## 目录结构

```text
design-workbench/
├── SKILL.md                         # 6 阶段设计工作流
├── README.md
├── LICENSE
├── references/
│   ├── universal-rules.md           # 通用设计原则 (UNIV-001..005)
│   ├── figma-sync-checklist.md      # Figma 规范与走查清单
│   ├── bootstrap-script.js          # Figma 只读初始化脚本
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
> 执行严格校验；发现损坏配置时返回非零退出码。未初始化项目仅提示警告。

## 使用

1. **初始化项目（Figma 或无 Figma 均可）**

   ```text
   # 有 Figma：
   用 design-workbench 初始化项目，Figma 链接：https://www.figma.com/design/xxxxxx/...，试稿输出到「AI Drafts」页面。

   # 无 Figma / 未连 Figma MCP（自动输出 HTML）：
   我没有 Figma，用 design-workbench 扫描当前项目样式（或参考截图）初始化规范，并输出 HTML 多方案预览。
   ```

2. **生成设计稿**

   ```text
   用 design-workbench 在商详页增加一个「阶梯批发价」模块（或给首页新增活动弹窗）。
   ```

3. **沉淀项目规则**

   ```text
   记住这条规范：所有价格数字使用品牌主色左对齐，沉淀到项目规则库。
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
