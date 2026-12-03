# Design Workbench — 通用 AI-Native 设计工作台 Skill

一套**零项目硬编码、跨 Agent 通用、可随团队持续进化**的 UI/UX 设计工作台 Skill。
灵感来自 TaoDesign 知识工程范式：通过 **「通用技能引擎 + 项目级 `.design-workbench/` 知识包」** 解耦架构，让任何设计师/产品/研发在自己的电脑、任意 Figma 文件或代码仓库中 1 分钟开箱即用。

---

## 核心特性

- **Phase 0 自动冷启动**：首次在陌生项目运行时，只需贴一条 Figma 链接，自动扫描提取项目的 Local Text Styles、颜色变量、页面结构与母版组件，自动生成 `<project>/.design-workbench/` 知识包。
- **内置 7 条实战沉淀的通用设计红线（`UNIV-001` ~ `UNIV-007`）**：
  - 永不破坏生产页，永远克隆出稿到独立试稿页
  - 100% 绑定文件本地 Text Styles + `≥12px` HIG 可读性底线（带代码级自检）
  - 视觉优先级分层（Tier 1 高优主视觉 / Tier 2 中优入口 / Tier 3 克制工具模块）
  - 反「AI 味」红线：禁用手写 SVG 充当主视觉与复杂插画
  - 缺省页强制统一原 APP 插画体系
  - 活动/频道头图优先风格化 3D UI 质感元素，慎用传统重棚拍静物图
  - Tier 1 强运营弹窗必含「现代轻质感破形」方案（禁用老式红金框与黑底爆炸射线）
- **闭环自进化（Human-in-the-Loop）**：每次设计评审纠偏，都可通过零依赖 Python CLI 沉淀到项目仓库的 `.design-workbench/rules.md`，随 Git 提交供整个团队共享。

---

## 目录结构

```text
design-workbench/
├── SKILL.md                         # 通用 6 阶段工作流（含 Phase 0 自动冷启动）
├── README.md                        # 本说明文档
├── references/
│   ├── universal-rules.md           # 7 条跨项目通用黄金设计红线
│   ├── figma-sync-checklist.md      # Figma Plugin API 避坑与视觉走查清单
│   ├── bootstrap-script.js          # Figma 只读自动探测脚本（一键提取字阶/变量/页面）
│   └── templates/                   # 新项目 `.design-workbench/` 标准初始化模板
│       ├── project.config.json
│       ├── tokens.json
│       ├── components.md
│       ├── rules.md
│       └── eval-cases.md
└── scripts/
    └── distill_rule.py              # 跨平台零依赖 CLI（init / add / list）
```

---

## 1 分钟安装（支持主流 Agent）

将整个 `design-workbench/` 文件夹复制（或软链接）到你使用的 Agent 对应目录即可：

| Agent / 工具 | 全局 Skills 目录 |
| :--- | :--- |
| **跨 Agent 通用（Antigravity / Codex / Cursor）** | `~/.agents/skills/design-workbench` |
| **Antigravity 专属全局目录** | `~/.gemini/config/skills/design-workbench` |
| **Claude Code** | `~/.claude/skills/design-workbench` |
| **单项目随仓库共享** | `<your-project>/.agents/skills/design-workbench` |

> **可选依赖**：如需直接读写 Figma 画布、生成 3D 视觉图并截图走查，请在你的 Agent 中配置官方 **Figma MCP** 并登录有编辑权限的 Figma 账号。无 Figma 时也可直接用于设计评审与 HTML/React 高保真原型生成。

---

## 快速上手

1. **首次初始化新项目**：
   > 用 `design-workbench` 初始化我的项目，Figma 链接是 `https://www.figma.com/design/xxxxxx/...`，AI 试稿请统一放到「AI Drafts」页面。
2. **日常出稿**：
   > 用 `design-workbench` 给首页加一个大促领券弹窗，或者给商详页加一个「会员立省」模块。
3. **沉淀团队专属规范**：
   > 记住这条规则：我们 APP 所有价格数字主色用品牌绿，优惠券卡片不要加粗描边，沉淀进项目规则库。

---

## CLI 快捷命令（Python 3，零第三方依赖）

```bash
# 1. 手动为当前项目初始化 .design-workbench/ 模板
python scripts/distill_rule.py init --project-dir /path/to/your-project

# 2. 查看当前生效的通用规则 + 项目专属规则
python scripts/distill_rule.py list --project-dir /path/to/your-project

# 3. 写入一条项目专属规则（自动编号 PROJ-001...）
python scripts/distill_rule.py add \
  --project-dir /path/to/your-project \
  --priority P0 --scope "PDP,Mobile" \
  --title "商品主图禁止叠加多角标" \
  --cause "多角标遮挡商品主体并造成视觉噪点" \
  --do "保持主图区域纯净，促销信息统一收纳到标题上方或价格区" \
  --dont "禁止在商品缩略图四角叠加营销贴纸"

# 4. 写入一条跨项目通用规则（自动编号 UNIV-008...）
python scripts/distill_rule.py add --global \
  --priority P1 --scope "All" \
  --title "..." --cause "..." --do "..." --dont "..."
```
