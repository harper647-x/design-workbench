# Universal Design Principles (Truly Cross-Project)

Only rules that hold true across **every** product category (Consumer E-commerce,
B2B SaaS, Fintech, Content/Social, Enterprise Tools, Mobile & Web) belong here.

Project-specific aesthetic choices — such as whether empty states use flat
illustrations or minimal line icons, whether campaign headers use real
photography or stylized 3D, or whether modals stay restrained or frame-breaking
— MUST live in `<workspace>/.design-workbench/style-profile.md` and `rules.md`,
NEVER hardcoded here.

---

## UNIV-001 · 非破坏性真实上下文设计（保护生产基线）
- **Priority**: `P0`
- **Scope**: `All,Figma`
- **Root Cause**: 直接修改线上生产页或母版组件会破坏团队基线；脱离原页面凭空重画则会遗漏真实导航、状态栏、安全区与业务字段，导致无法落地。
- **Do**: 永远保护 `project.config.json` 中登记的生产页与组件库页。设计新模块或弹窗时，先克隆真实线上页面到独立试稿页（`sandboxPage`），在保留原有业务字段、导航与安全区的前提下做增量设计。
- **Don't**: 禁止直接改动生产页或母版组件页；禁止擅自删减原有业务信息或无视安全区与底部导航占位。

---

## UNIV-002 · 100% 复用项目既有设计令牌与人机可读性底线
- **Priority**: `P0`
- **Scope**: `All,Typography,Accessibility`
- **Root Cause**: 随意手填孤立字号与色值会让研发无法映射设计系统变量；过小字号（如 9–10px 正文）在真机上严重损害可读性。
- **Do**: 优先绑定项目 Figma 文件中真实存在的 Local Text Styles（`await textNode.setTextStyleIdAsync(style.id)`）与 Color Variables；若项目尚未建立本地样式，则严格复用 `.design-workbench/tokens.json` 定义的规范字阶与色板。遵守平台人机交互可读性基线（通常可读文案 `>= 12px`，仅在项目规范明确豁免的微徽标场景例外），并在出稿后执行代码级自检。
- **Don't**: 禁止在已有本地 Text Styles 的文件中输出大量未绑定的裸文本；禁止随意发明脱离色板的“脏灰”或无规范字号。

---

## UNIV-003 · 需求视觉优先级分层（Tier 1 / Tier 2 / Tier 3）
- **Priority**: `P0`
- **Scope**: `All,Hierarchy`
- **Root Cause**: 不分需求轻重一律堆砌装饰会让低优工具模块喧宾夺主，而高优核心转化/运营场景若只做平铺线框又缺乏吸引力与转化效率。
- **Do**: 动笔前先判定本次需求在整页中的业务优先级：
  - **Tier 1（高优：首屏主视觉、大促会场、核心增长/引导弹窗、品牌落地页）**：按项目 `style-profile.md` 投入高完成度主视觉与强焦点构图；若属强运营且项目气质允许，可在多方案中提供 1 版高张力/破形视觉探索（材质与色彩仍服从项目 `style-profile.md`）。
  - **Tier 2（中优：发现入口卡、嵌入式运营/推荐模块）**：轻盈克制，保留 1 个明确视觉焦点，不压过主转化 CTA。
  - **Tier 3（低优：参数说明、组合购、表单设置、服务保障等工具模块）**：干净原生、零冗余装饰，专注信息扫描效率。
- **Don't**: 禁止给 Tier 3 模块强加厚重底色与浮夸装饰；禁止在未评估优先级前套用统一视觉模板。

---

## UNIV-004 · 视觉风格同源性与反「AI 味」材质底线
- **Priority**: `P0`
- **Scope**: `All,VisualCraft,Consistency`
- **Root Cause**: 盲目套用其他产品的风格（例如给写实品牌强塞 3D 卡通、给极简线性空态强塞大插画、或用粗陋手写 SVG 几何块硬充主视觉）会导致页面与原产品严重割裂，充满廉价“AI 味”。
- **Do**: 所有主视觉媒介（实拍摄影 / 风格化 3D / 扁平插画 / 线性图标 / 纯排版）、缺省页范式、圆角密度与品牌情绪，必须严格对齐本项目 `.design-workbench/style-profile.md`。手写矢量 SVG 仅用于小尺寸功能图标（`12–24px`）、分割线或极简单色几何图形；需要摄影/3D/复杂插画时，必须复用项目已验证素材或调用图像生成工具并确保与底色无缝融合（零矩形接缝）。
- **Don't**: 禁止违背原项目 `style-profile.md` 擅自切换画风；禁止用简单手写 SVG 拼凑大尺寸主视觉或复杂插画；禁止在缺省页混用与原项目冲突的视觉体系。

---

## UNIV-005 · 真实业务闭环、工程可还原性与强制视觉走查（Design Lint）
- **Priority**: `P0`
- **Scope**: `All,Business,Engineering,QA`
- **Root Cause**: 只画“理想态概念图”而忽略真实业务数据、交互状态与 Auto Layout 结构，会导致评审难通过、研发难还原，或出现文字截断/遮挡等低级瑕疵。
- **Do**: 设计前先明确核心业务目标、用户点击去向与关键状态（正常态、长文案边界、必要时的空态/成功态），使用真实贴合业务的文案与币种（禁用无意义 Lorem Ipsum）；在 Figma 中规范使用 Auto Layout（对应前端 Flexbox），交付前必须截取高分辨率整图并人工级视觉走查，确认零截断、零重叠、零融图接缝、对比度达标后再交付。
- **Don't**: 禁止交付未经截图走查的设计稿；禁止用脱离业务的假文案或研发无法还原的随意绝对定位堆叠代替规范布局。
