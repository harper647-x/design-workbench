# Design Workbench

AI-Native UI/UX 设计工作台 Skill，适用于 Antigravity、Cursor、Codex、Claude Code 等支持 Agent Skills 的客户端。

## 功能说明

- **自动建模项目规范**：首次接入时自动扫描 Figma（或前端代码库），提取字阶、颜色变量、母版组件，并采样原项目真实页面生成视觉风格档案（`style-profile.md`）。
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

### 方式二：免 Git 一行安装

**Windows (PowerShell)**

```powershell
$d="$HOME\.agents\skills"; $z="$env:TEMP\dw.zip"; New-Item -ItemType Directory -Force -Path $d | Out-Null; Invoke-WebRequest "https://github.com/harper647-x/design-workbench/archive/refs/heads/main.zip" -OutFile $z; Expand-Archive $z $env:TEMP -Force; if(Test-Path "$d\design-workbench"){Remove-Item -Recurse -Force "$d\design-workbench"}; Move-Item "$env:TEMP\design-workbench-main" "$d\design-workbench"; Remove-Item $z
```

**macOS / Linux**

```bash
mkdir -p ~/.agents/skills && curl -fsSL https://github.com/harper647-x/design-workbench/archive/refs/heads/main.zip -o /tmp/dw.zip && unzip -q /tmp/dw.zip -d /tmp && rm -rf ~/.agents/skills/design-workbench && mv /tmp/design-workbench-main ~/.agents/skills/design-workbench && rm /tmp/dw.zip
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

## 更新

```bash
cd ~/.agents/skills/design-workbench && git pull
```
