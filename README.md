# Design Workbench (v2.0) — 通用 AI-Native 设计工作台 Skill

一套**真正跨行业通用、自动采样项目视觉 DNA、免配置痛点**的 AI-Native UI/UX 设计工作台 Skill。
灵感来自 TaoDesign 知识工程范式：通过**三层解耦架构**，让任何团队在自己的电脑、任意 Figma 文件或代码仓库中，稳定产出**风格同源、贴近真实业务、工程可落地**的设计稿。

---

## v2.0 三层架构（为什么不会“串味”）

1. **通用原则层（`references/universal-rules.md` · 仅 5 条跨行业红线）**
   - 不绑定任何行业偏好（不强行规定“必须用插画”或“必须用 3D”），只守住所有产品都成立的底线：保护生产基线（`UNIV-001`）、绑定项目设计令牌与可读性（`UNIV-002`）、需求视觉优先级分层（`UNIV-003`）、**风格同源性与反 AI 味**（`UNIV-004`）、真实业务闭环与强制视觉走查（`UNIV-005`）。
2. **项目视觉 DNA 层（`<project>/.design-workbench/style-profile.md` + `tokens.json` + `components.md`）**
   - 首次使用时（**Phase 0**），除了自动抽取项目的 Local Text Styles、颜色变量、页面结构与母版组件外，还会**自动截取原项目 2–4 个代表页面截图进行视觉采样**，为你提炼出该项目的 **`style-profile.md`**（主视觉媒介是**实拍摄影 / 风格化 3D / 扁平矢量 / 线性图标 / 纯排版**、缺省页原生范式、圆角与信息密度、语言与币种）并由你 10 秒确认。
3. **团队经验蒸馏层（`<project>/.design-workbench/rules.md`）**
   - 每次设计评审纠偏，用 CLI 沉淀成项目专属 `PROJ-XXX` 规则，随 Git 仓库提交，全团队共享同一个不断进化的设计大脑。

---

## 目录结构

```text
design-workbench/
├── SKILL.md                         # 通用 6 阶段工作流（含 Phase 0 视觉 DNA 自动冷启动）
├── README.md                        # 安装与使用说明
├── LICENSE                          # MIT License
├── references/
│   ├── universal-rules.md           # 5 条真正跨行业通用的设计原则 (UNIV-001..005)
│   ├── figma-sync-checklist.md      # Figma Plugin API 避坑与强制视觉走查清单
│   ├── bootstrap-script.js          # Phase 0 只读探测脚本（提取字阶/变量/代表屏候选）
│   └── templates/                   # 新项目 .design-workbench/ 标准初始化模板
│       ├── project.config.json      # fileKey / 保护页 / 输出页 / 业务背景 / 确认门禁
│       ├── style-profile.md         # 项目视觉风格与主视觉方向档案
│       ├── tokens.json              # 设计令牌与 Local Text Style ID 映射
│       ├── components.md            # 代表屏、母版组件与业务流契约
│       ├── rules.md                 # 项目专属规则模板
│       └── eval-cases.md            # 视觉走查评分与回归测试基线
└── scripts/
    └── distill_rule.py              # 零依赖 Python CLI（init / add / list / doctor）
```

---

## 1 分钟快速安装（任选一种）

### 方式一：用 Git 一行安装（推荐，支持随手更新）

```bash
# Antigravity / Codex / Cursor（跨 Agent 通用目录）
git clone https://github.com/harper647-x/design-workbench.git ~/.agents/skills/design-workbench

# 如果你使用的是 Claude Code：
git clone https://github.com/harper647-x/design-workbench.git ~/.claude/skills/design-workbench
```

### 方式二：免装 Git，一行命令直接下载安装

- **Windows（PowerShell 一行安装）**：
  ```powershell
  $d="$HOME\.agents\skills"; $z="$env:TEMP\dw.zip"; New-Item -ItemType Directory -Force -Path $d | Out-Null; Invoke-WebRequest "https://github.com/harper647-x/design-workbench/archive/refs/heads/main.zip" -OutFile $z; Expand-Archive $z $env:TEMP -Force; if(Test-Path "$d\design-workbench"){Remove-Item -Recurse -Force "$d\design-workbench"}; Move-Item "$env:TEMP\design-workbench-main" "$d\design-workbench"; Remove-Item $z
  ```

- **macOS / Linux（Terminal 一行安装）**：
  ```bash
  mkdir -p ~/.agents/skills && curl -fsSL https://github.com/harper647-x/design-workbench/archive/refs/heads/main.zip -o /tmp/dw.zip && unzip -q /tmp/dw.zip -d /tmp && rm -rf ~/.agents/skills/design-workbench && mv /tmp/design-workbench-main ~/.agents/skills/design-workbench && rm /tmp/dw.zip
  ```

### 方式三：直接让你的 AI 助手帮你装
把下面这句话直接发给你的 Agent（Cursor / Antigravity / Claude Code / Codex）：
> 请帮我把 `https://github.com/harper647-x/design-workbench` 安装到我的本地 skills 目录（如 `~/.agents/skills/design-workbench`），然后运行里面的 `scripts/distill_rule.py doctor` 验证安装状态。

---

## 安装后自检（Doctor）

运行下面命令即可确认本地 Skill 文件完整且 Python 环境正常（无需任何第三方库）：

```bash
python ~/.agents/skills/design-workbench/scripts/distill_rule.py doctor
```

> **可选能力**：如果需要让 AI **直接读写 Figma 画布、生成配图并截图走查**，请在你的 Agent 中配置官方 **Figma MCP** 并登录有编辑权限的账号；纯代码项目（React / Tailwind / CSS）无需 Figma 也可直接开箱使用。

---

## 日常使用 3 步曲

1. **首次冷启动（Phase 0 自动建模）**：
   > 用 `design-workbench` 初始化我的项目，Figma 链接是 `https://www.figma.com/design/xxxxxx/...`，AI 试稿请放到「AI Drafts」页面。我们是做跨境 B2B / 企业 SaaS / 内容社区的。
   - Agent 会自动提取你的字阶与色板，并截取 2–4 张真实界面图自动总结出 **`style-profile.md`**，向你做一次 10 秒确认。
2. **日常真实业务出稿**：
   > 用 `design-workbench` 在商详页增加一个「阶梯批发价」模块（或给首页做一个周年庆领券弹窗），注意处理好长标题和空状态。
3. **沉淀团队规则 & 日常更新 Skill**：
   - 评审时说一句：*“记住：我们 APP 所有价格必须左对齐且用主色高亮，沉淀到项目规则库”* -> 自动写入 `<your-project>/.design-workbench/rules.md`。
   - 更新 Skill 到最新版：`cd ~/.agents/skills/design-workbench && git pull`。
