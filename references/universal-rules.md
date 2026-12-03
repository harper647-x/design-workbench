# Universal Design Craft Rules (Cross-Project)

These 7 battle-tested rules apply to **every** mobile/web project regardless of
brand or domain. Project-specific business & brand rules live separately inside
`<workspace>/.design-workbench/rules.md`.

---

## UNIV-001 · 非破坏性真实上下文克隆（保护生产页与母版组件）
- **Priority**: `P0`
- **Scope**: `All,Figma`
- **Root Cause**: 直接在生产页或组件规范页修改节点会污染线上设计基线；凭空重画整页则会丢失真实业务字段、状态栏与导航契约。
- **Do**: 永远先克隆受保护生产页（`protectedPages`）中的真实页面到独立试稿页（`sandboxPageId`）的新建标注 Section 中，再在克隆体上做局部增量修改或叠层弹窗，保持所有原有业务字段完整。
- **Don't**: 禁止直接修改生产页与组件库页上的原始节点，禁止删除或遗漏原有业务模块。

---

## UNIV-002 · 100% 绑定文件本地 Text Styles + ≥12px HIG 可读性底线
- **Priority**: `P0`
- **Scope**: `All,Typography,Accessibility`
- **Root Cause**: 手动设置孤立字号（尤其是 9px/10px 极小字号）会导致研发无法映射设计系统字阶，且在真机移动端严重影响可读性（违背 Apple HIG / Material 最低可读标准）。
- **Do**: 所有新建 UI 文本节点必须通过 `await textNode.setTextStyleIdAsync(style.id)` 绑定当前 Figma 文件真实存在的 Local Text Styles（记录于 `.design-workbench/tokens.json`），且任意可读文案字号必须 `>= 12px`；每次脚本结束必须执行自动化自检（`unboundCount === 0 && minFontSize >= 12`）。
- **Don't**: 禁止创建未绑定 Text Style 的裸文本，禁止使用 9px/10px/11px 显示需要用户阅读的正文、标签或优惠说明。

---

## UNIV-003 · 需求视觉优先级分层（Tier 1 / Tier 2 / Tier 3）
- **Priority**: `P0`
- **Scope**: `All,Hierarchy`
- **Root Cause**: 不分场景轻重一律堆装饰会让低优功能模块喧宾夺主，而高优频道/大促/增长弹窗若只做平铺线框又缺乏商业氛围与转化力。
- **Do**: 动笔前必须先判定本次需求在整页中的优先级：
  - **Tier 1（高优：独立频道主视觉、节日大促会场、首登/增长核心弹窗）**：投入定制高质感主视觉与强氛围构图；
  - **Tier 2（中优：特色发现入口、嵌入式运营卡片）**：轻盈克制，1 个视觉焦点点睛，不抢主购买 CTA；
  - **Tier 3（低优：商详组合购、规格参数、服务保障等工具模块）**：干净原生白底 + 本地规范字阶 + 标准控件，零浮夸装饰。
- **Don't**: 禁止给 Tier 3 低优模块加厚重色块与花哨装饰；禁止给 Tier 1 核心会场/弹窗只做简陋色块平铺。

---

## UNIV-004 · 反「AI 味」材质红线：禁用手写 SVG 充当主视觉与复杂插画
- **Priority**: `P0`
- **Scope**: `All,VisualCraft,KeyVisual`
- **Root Cause**: 用基础几何 SVG 代码拼凑大尺寸主视觉或插画会产生廉价的“AI 原型味”，无法达到商业上线标准。
- **Do**: 手写矢量 SVG 仅用于 `12–24px` 功能小图标、简单分割线或纯单色几何 Logo；遇到 Tier 1 主视觉、活动配图、商品图或氛围插画，必须调用 `generate_image` 生成高质量视觉素材，或复用项目已验证的高清实拍与原生插画资产。
- **Don't**: 禁止用简单手写 SVG 图形硬充大尺寸活动头图、3D 运营配图或复杂场景插画。

---

## UNIV-005 · 缺省页强制统一原 APP 既有插画体系
- **Priority**: `P0`
- **Scope**: `EmptyState,All`
- **Root Cause**: 在个别活动或新页面的缺省页里临时改用 3D 渲染图或写实摄影，会与 APP 其余缺省页（搜索无结果、空购物车、空订单等）产生严重风格割裂。
- **Do**: 设计任何空状态/异常/活动结束页前，先核对项目 `.design-workbench/components.md` 中已登记的原生缺省页规范（尺寸、构图骨架、色阶与笔触），严格沿用同一视觉体系并封装为可复用 Component。
- **Don't**: 禁止在扁平矢量空态体系的 APP 中混入 3D 立体渲染图、写实摄影或随意画的线框圆圈图标。

---

## UNIV-006 · 活动/频道主视觉优先「风格化 3D UI 质感元素」，慎用传统重棚拍静物图
- **Priority**: `P1`
- **Scope**: `Campaign,KeyVisual`
- **Root Cause**: 传统商业写实棚拍静物照片放在移动端页面头图或弹窗里容易显得沉重、老气、难与 UI 融为一体；风格化 3D UI 材质元素（哑光软陶、磨砂玻璃、轻陶瓷、晶透微光）则更现代且易与界面底色无缝融合。
- **Do**: 移动端活动会场、频道头图、领礼弹窗优先生成风格化 3D UI 质感图标/轻材质组合，并利用纯白底 `MULTIPLY`（浅底）或纯黑底 `SCREEN`（暗底）实现零矩形接缝融合。
- **Don't**: 禁止默认用厚重传统写实棚拍静物照片充当 App 频道或运营弹窗主视觉。

---

## UNIV-007 · 强运营弹窗与活动页多方案策略：必含「现代轻质感破形」方案（禁用老式红金光爆）
- **Priority**: `P1`
- **Scope**: `Campaign,Modal,KeyVisual`
- **Root Cause**: 强运营弹窗若所有方案都拘泥于常规白底圆角矩形会缺乏视觉张力；但若错把“破形强视觉”做成厚重深红框+粗金描边+土味渐变黄按钮+黑底爆炸射线，又会沦为过时的廉价页游风。
- **Do**: 在 Tier 1 强运营弹窗或活动页的多方案探索中，除稳健规整版外，至少提供 1 版「现代轻质感破形」方案，优先组合：① 高明度奶油白/粉彩柔光浅底（品牌主色局部点睛）；② 真实物理叠层（卡套/信封抽拉露出一半券卡、无缝圆顶异形破顶、或微倾角卡片）；③ 哑光软陶/果冻/微磨砂轻 3D 主视觉（受光柔和无光污染）；④ 透气大字节奏 + 微倾白边贴纸标签；⑤ 深炭黑胶囊按钮或卡片外独立悬浮极简 CTA。
- **Don't**: 禁止用厚重深红大框+粗金边+土味渐变黄按钮+黑底爆炸射线光束充当“强视觉”；禁止大图与方框生硬上下拼接而无真实空间穿插；禁止滥用到 Tier 3 工具模块。
