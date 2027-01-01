# 视觉制作与验收

## 创作与评审

- 创作、修改、委派或评审模型、像素图、贴图和动画，即使没有自动提示也先按[视觉目标与取舍](blockbench-modeling.md#视觉目标与取舍)分别确定身份与结构可信度、Minecraft 画风和各状态的气质强度。方块化造型的繁简按题意和观看尺度决定。仅能辨认、气势不足或夸张到变了身份都必须返工。建模与绘画按[建模提示词](blockbench-modeling.md#建模提示词)取证、试形；按实际部位、阶段和动作选用[生物制作经验](blockbench-modeling.md#生物制作经验)。委派使用[分工模板](blockbench-modeling.md#分工模板)，整合后按同一目标复验。

**先找能推翻方案的操作。** 把每项关键意图写成 `谁在什么条件下看或做什么 → 必须读出的关系 → 怎样就算失败`。从真实用途挑最容易误读的条件，与常态只变一个因素对照。用实际尺度的小样先验承担该关系的最少部分，再原位恢复其余层。只隐藏辅助表现，不撤掉必要线索或改变动作逻辑。基础关系错就停在该步；叠加后才错就修干扰层。复验原操作与反例，保留已认可的部分。表现与功能质量相当再比较成本。

**按证据下结论。** 分列构建或导出、独立渲染、指定机位实机观察、玩家操作全过程，注明实际条件、预期与所见。任一反例失败即判该项不通过，未覆盖写未验证。误读必要关系立即退回；纹理先按[揭题复核](texture-review.md#先看图再给题)区分称呼差异与实际误读。分开记录可见问题与待查原因。只评来图或只交资源时不扩大[测试范围](../SKILL.md#verification-scope)。

## 容器界面

**所有 GUI 先看玩家看到或操作的是谁的槽。** 设计、实现、生成模板、委派和审查都按实际用途分区，不按页面名称、位置、读写权限或父类判断。

- **玩家物品栏必须使用目标版本 MC 原版 GUI。** 背包、快捷栏、护甲与副手等玩家槽即使只展示一部分、只读、嵌在教程页或 HUD 中也一样。只保护实际呈现的部分，不补画整张个人背包。把玩家库存改成自绘列表来选取或转移物品同样不合格。
- **混合页先保住原版。** 以对应原版容器为基础，机器槽、进度和操作靠功能分区；新增功能只使用自己的空间，不能整屏换肤、压暗或遮住玩家区。设计独立的非背包界面或功能区时按[布局与配色表](gui-palettes.md)取舍。只显示材料汇总、配方示意或快捷栏旁的倒计时，不构成玩家槽；切到实际取放页时重判。

1. **复用原版绘制。** 直接沿用原版界面或组件；需要分段时从当前资源系统解析对应原版资源，按原版逻辑尺寸组合完整底板、槽框与边缘。沿用原版前景与适用的槽位交互，同一布局对齐标题、物品、悬停和命中区域，接缝不重描。禁止仿画、复制默认位图、染色、拉伸或只复用槽内物品。
2. **确认资源来源。** 对照[分段绘制与重载](atlas-guides/render.md#5-gui滚动列表文字与提示层)核对目标标识、裁切和重载路径。个人背包、箱子和 HUD 快捷栏可能分别换肤，不能因默认外观近似而互换。组合受阻就调整自定义布局或改用完整原版界面；仍无法复用时报告具体障碍，该项不通过。

**各项须独立通过。** 只审来图就指出可见差异和修法，不推断代码、交互或换包结果。涉及实机交付按[逐关系验收](visual-evidence.md#逐关系验收)取证，逐项记参照、所见和缺口：

- **外观**：同版本、同包、同 GUI 缩放并排看原版对应区与候选，检查空槽、满栈、耐久条和边界槽；换缩放复查拼缝、裁切和标题遮挡。只看有物品的格子容易漏掉错误底板。
- **资源跟随**：默认包与明显替换目标背景的包分别对照。重载后先确认原版参照确实变化，再看候选是否同步变化，切回后复查恢复。包未覆盖目标资源或缺少对照时标未验证。包自带的深色等风格跟随原版参照，不能强行改回默认灰。
- **交互**：对可操作槽核对悬停、高亮、提示、点击、拖分和快速转移，按[领取与结算](gameplay-review.md#领取与结算)回读。布局变宽或带侧栏时分查绘制原点、槽组命中、点外丢弃和侧栏边界；配方书展开与覆盖时都试边缘、搜索和放置。缺料预览既测空槽被占，也测材料追加到别处已有堆后是否更新。

## 像素与贴图

- 交付前按[纹理独立盲审](texture-review.md)由新子代理先描述所见，揭题后分验必要关系、材质和画风；图标分项评分，分歧先复核。制作分工模板只给制作者，不能把设计答案和失败提示带进盲审。
- 指定可见材质先做[材质辨识对照](pixel-art.md#小尺寸材质的复查方法)，确认材质表现失真先返工，不进精修。
- Minecraft 像素画、物品图标、方块平铺、生物与模型贴图按内置[像素绘制与原版校准](pixel-art.md)制作，无需外部绘画技能。原创或重设计即使只给物品名、检索未命中，也必须先按[一句话起稿](pixel-art.md#一句话起稿)安排身份、体量和主题焦点，自行完成并在目标尺寸复查。局部修改锁定范围，核对同材质各段和已认可特征。平面图直接按目标网格绘制；立体贴图先读回真实展开。
- 用 Pixel Bench 新绘或改形，按[画板分层起稿](pixel-art-no-reference.md#画板分层起稿)单独提交可见形状草图，看图确认后再分批填色；委派同样执行。只换色不重画。需要脚本修几格时用[画板局部精修](pixel-art.md#画板局部精修)。

- 图标只换材质先查[原件与派生变体](pixel-art.md#原件与派生变体)。原创或改形在[草图](pixel-art-no-reference.md#先试基本形)先验证与近邻的关键差别：主体还露出多少、哪里最抢眼、部件是否对齐、整件落点是否合适。按[同版校准](pixel-art.md#先把主题画进剪影)核对状态、投影与占格。辨识度和造型美感分别成立再精修。带柄工具逐件验[工作端、轴线与接点](pixel-art.md#工具图标的轴线与接点)。批量绘制时并排检查近邻误读与系列一致性。
- 平铺材质在实际墙面看四边接续，另看错半格排列、原色和灰阶，分辨应接的砖缝与意外重复的裂纹网或斜带。有半砖、楼梯时贴回对应形态。装备按目标版本实际几何、UV、持握方向和穿戴层核对图标、槽位、饰纹和各底材，不能沿用旧尺寸猜布局。

模型贴图先按[模型 UV 分辨率偏向](styles.md#模型-uv-分辨率偏向)确定密度和锁定条件，再按[相邻面试画](blockbench-modeling.md#材质和交叉图案的试画)核对纹路与接点，透明裁切另验[裁后边缘](blockbench-modeling.md#边缘表达)。原版协调且要表现真实材质时，按[风格化写实像素纹理](blockbench-modeling.md#原版兼容的风格化写实像素纹理)在选定尺度上取舍细节，贴回模型做远近与多面验收。

## 装备与伤害

- 装填、拉弦或射出时，按[装填物与驱动](encounter-review.md#装填物与驱动)核对空载与已装、操作手与机构、离手与离弦。普通手拉弓只占一槽也要按双手校姿。
- 手持装备在第一人称使用距离检查[外露材质](pixel-art.md#小尺寸材质的复查方法)与装配。分别辨认整件和外露局部：木柄能否分清树皮、切面和纹路，叶簇能否看清着生和层次？单张截图只记可见差异，UV 或光照根因另查。
- 玩家持物动画按[手持动作与切换](encounter-review.md#手持动作与切换)从正式工程、导出轨道追到各视角真手，分查握持、机构、声音和切槽。原版玩家第三人称每臂保持单段，只绕肩旋转，禁止新增肘关节或拉伸手臂。射击与多段伤害另按[逐次击发与伤害](encounter-review.md#逐次击发与伤害)分开验证可见轨迹、视线和实际结算。只做资源时列明缺少的运行证据。

## 从玩法推导表现

在选工具、拆分委派前，按实际使用过程找出每段最能说明结果的动作或变化。以下按机制叠加，不按物品名选一条就停。优先沿用能表达意图的原版或已有表现，缺失处补做；不要给静态展示、纯逻辑或明确排除的部分加戏。

- 谁在发力？玩家持用先查[装备与伤害](#装备与伤害)，再沿角色、握点、工具工作端看传力。生物移动按支撑或[介质推进](animation-authoring.md#介质推进)，机构按驱动和行程；都要核[模型与动作](#模型与动作)及[受力阶段](animation-authoring.md#按部位和受力阶段选择运动)。
  角色持用默认先设计手臂的驱动、承托与回收，即使用户只提物品功能。按[动作阶段判主次](encounter-review.md#按动作阶段分配手臂与局部运动)：挥甩先固定握姿做主弧，投掷分离手前后，枪械分操持与机构，柔性件分柄与自由端。简单肩转可以带动整臂，不能用物品绕掌自转代替。
- 谁被带着走？按[载物与交接](gameplay-review.md#载物与交接)追踪实际物件，别让运动的支架或粒子替静止的货物通过验收。
- 哪一刻改变了局面？蓄放、撞击、脱离、破裂等先定[重音与速度](animation-authoring.md#节奏与爆发力)。有可见传播、成形或消散，再查[特效主次](vfx-review.md#判断目标与完成度)。明确首次触发、持续维持、再次触发的区别。持续阶段不重复起手，周期性驱动按真实周期判断。
- 哪些部分在发光？发光特效默认制作并验收[适量泛光](vfx-review.md#发光特效的默认泛光)，不等用户点名。先保住亮芯、色相、符纹间隙和玩法边界；明确禁用或非发光表现除外。
- 怎么看出成功？把预期写进[逐关系验收](visual-evidence.md#逐关系验收)，用最容易误读的一段先试。分看承担动作和反馈的主体，再按同一时间轴原速合看。功能结算、绑定正确、辅助层好看都不能代替主动作可读；先修最早丢失的关系，再扩量。

## 模型与动作

**为项目新建模型，先定格式再建模或委派。** 用户明确指定或排除的格式优先。核对目标模块的构建配置、实际解析依赖和运行时加载条件，不能只凭文件名、示例或其他模块的依赖判断。

- 用户未限定格式时，项目已有可用的 GeckoLib 就优先用 GeckoLib，静态模型也一样；没有就做适合该对象的 Java 版原生模型，不新增 GeckoLib。要求动画或原版画风不算指定格式。
- 用户明确要求项目使用 GeckoLib 模型时，复用已有依赖；缺少时按[项目基线](agent-compat-baseline.md)选与 Minecraft 版本和加载器兼容的 GeckoLib，加入目标模块的构建依赖并补齐加载器依赖声明。遇到版本或授权冲突，说明影响并[确认](agent-decisions.md#11-clarify-decisions-that-change-the-outcome)，不得擅改项目版本或换格式。
- 仅交付独立资产时按要求导出，不改项目依赖；没有目标项目且未定后端时，按[展示用途](blockbench-modeling.md#动手前先确定成品在哪里看)选择可编辑格式。只修现有模型、贴图或动作时保留原格式，除非用户要求转换。

生物扩展、变种和同族外观先按[原型与家族辨识](blockbench-modeling.md#原型与家族辨识)查实际模型。只给「主题＋已有生物名」也要判断家族关系，不等用户补说「参考原版」。明确只借画风、机制或另创物种时按其范围处理。

建模和返工先判断[形态为什么成立](blockbench-modeling.md#形态为什么成立)。用目标与近邻的差异决定先试哪段整体关系，不从名称直接拆零件开做。委派和验收沿用同一反例。

建骨架前把[本体与随状态装卸的部件](encounter-review.md#装填物与驱动)分开。排 UV 前区分正式可见面和[只映射真手的预览臂](blockbench-modeling.md#映射臂与正式图集)，后者保留灰模与轨道，不分配正式纹素。

返工按[逐件基准](blockbench-modeling.md#返工先保住什么)分别说明问题、保留项及可观察的退步迹象。验收同时看修复效果和保留项，不跨对象套用同一技法。

灰模绑定前，凡换一面、转一个角就会改变功能的部件，先按[末端工作面与约束分工](animation-authoring.md#末端工作面与约束分工)试摆最容易错向的姿态。委派时明确实际起作用的面、边或轴，以及应保持的关系；交接时分别看落点和朝向。

按材料、截面、视差和动作选择几何与贴图，不从部件名推断厚度。用透明纹理裁轮廓且无需可见侧壁的薄盒，建盒时就按[局部法向厚度 0.01](blockbench-modeling.md#局部厚薄比例)制作，复制前连邻件掠视查[双边与空缝](blockbench-modeling.md#边缘表达)；仅花卉另查[花冠的分件判断](blockbench-modeling.md#花冠的分件判断)。加层、填缝或改裁边后，先在完整装配近看改动处和邻件，再缩看全形；[同骨相交也须逐对交代](model-audit.md#可见穿模)。已指出的缺陷按原观察方向和放大程度复验，不能拿总览代替。

造型前按[美术方向](blockbench-modeling.md#minecraft-art-direction)同时保证 Minecraft 尺度的像素块和可读焦点。薄片及收尖部位在复制前先过[局部厚薄比例](blockbench-modeling.md#局部厚薄比例)，焦点附近的可选细节先做[有无对照](blockbench-modeling.md#焦点附近的细节取舍)。Blockbench 先读[工具、UV 与显示预设](agent-integration-rules.md#blockbench-mcp-modeling-and-uv-first-texturing)。

For Blockbench resource-only tasks, follow [blockbench-modeling.md](blockbench-modeling.md) instead of running unrelated code-development steps. In mixed code/resource work, apply that workflow to every affected Blockbench asset.

- 游戏内实体动画先按[实体动画实操](entity-animation.md)选驱动和采样时钟，第一段接入就测一刻内多帧、跨刻和同帧重绘，查到实际末端再扩展整套动作。
- 动画起稿和修订先按[姿态与定拍](animation-authoring.md#姿态与定拍)试演。借鉴检索案例前，先从目标装配和状态变化确认结构、驱动和约束，再[选择运动](animation-authoring.md#按部位和受力阶段选择运动)。主动作和自行添加的次级运动都须[按意图设计曲线](animation-authoring.md#曲线从运动意图选插值)，插值和混合后做[速度与轮廓对照](animation-authoring.md#速度与轮廓对照)，灰模与最终导出都要检查[运动连续性与支撑变化](animation-authoring.md#惯性与承重检查)。
- 贴图按最终装配在各视角、状态与动作中**可能看见的面**制作，不能只画默认姿态的外表。展开前找出遮挡会变化的区域，按真实 UV 试画，交付前用最新导出逐项做[显露面验收](blockbench-modeling.md#显露面验收)。有动作时结合[完整时域回看](animation-authoring.md#动作清单与完整时域关卡)检查每段、交接和末键后保持区。只修贴图时保留已认可的动作。

立体模型按结构、比例和用途选择检查，不依赖用户逐项点名。有附属形时，样段必须包含[主体与次形的接点](blockbench-modeling.md#附着位置与过渡)，不能只验单件。修薄、改姿态、裁切或合并后重看受影响的接点，保留已认可且不受影响的设计。有活动部件先试行程和交接，按版本区分已认可与已否定的片段。展开后将主面与易漏面贴回试画，样段通过再扩展。

## 导出验收

接入项目时验证依赖解析和目标对象各显示入口能否实际加载模型。例如[方块与物品分开渲染](community/geckolib/cases.md)时，分别核对放置和背包显示，保留各入口需要的配套资源。

Apply [all seven checks](blockbench-modeling.md#completion-checks) to final model exports. Preserve authored curves. Unsupported interpolation blocks sign-off until equivalent target-backend verification.

- 生物变体回查[原型与家族辨识](blockbench-modeling.md#原型与家族辨识)，分报原型证据、保留的形和变体差异。只有主题能认出、家族认不出就退回。

- 换面或扭转会改变动作时，从最终几何和动作[复核工作面](model-audit.md#导出工作面复核)，包括保持和交接。只要求点位时按实际测点验收。
- 追加几何后重查逐面纹理绑定与有效覆盖。方块主模型查破坏粒子槽、拾取与手持结果；运动净空按同链护具等最外角和实际可见纹理帧复查，不能只看骨轴或足底。

- 对有装填或持物动作的模型，另查[状态、接触与尺寸](model-audit.md#装填与持物复核)。只看装配静帧、关键帧数或零重面会漏掉常驻弹药、无人拉弦和父骨拉伸。

- 每个模型独立审查[可见穿模](model-audit.md#可见穿模)。静态装配与动作都要查，包含零重面或无新增碰撞的模型。非设计的穿出只要在适用视角或状态可见就返工；穿入部分始终完全不可见可保留，证据不足不得按内藏放行。

- For every model, including Java blocks/items, Blockbench projects and GeckoLib assets, prevent Z-fighting. Unresolved overlaps, flicker or incomplete coverage MUST block delivery. Start read-only. For Blockbench edits and exports [check whether the session provides Blockbench MCP](blockbench-modeling.md#prioritize-the-available-blockbench-mcp). For unsupported geometry require [equivalent checks and independent rendering](model-audit.md#等效检查与独立渲染), never replace geometry for the scanner. Re-export and [scan the final assets](model-audit.md), then review blind sequences and aligned fixes. Distinguish parsing, geometry, visible evidence and actual gameplay. For core equipment or encounters, [check state feedback, reachability, timing and multiplayer recovery](encounter-review.md). Report unavailable evidence, not a pass.

- For Blockbench assets, verify the actual UV layout, texture correspondence, and correct block/weapon display preset under [blockbench-modeling.md](blockbench-modeling.md), including GUI/first-person settings and the scope of any explicit overrides. A correct-looking 3D preview alone does not prove that UV-first authoring was followed. Inspect saved data and authoring evidence. Standalone modeling alone does not authorize gameplay. For mod integration proactively apply [client verification](agent-client.md#启动测试端) within existing permissions; report unavailable checks as unverified.

- For paired asset evaluations, follow the [controlled comparison](blockbench-modeling.md#controlled-comparison) before generation and after export. Keep reference fidelity, creative preference and delivery readiness separate. A mixed-variable comparison cannot establish the effect of the Skill.
