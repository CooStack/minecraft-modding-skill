# Blockbench MCP Modeling And UV-First Texturing

Use this reference when creating or modifying Minecraft models, UVs, textures, or display transforms in Blockbench. These requirements are hard constraints, including for generated examples and assets. They supplement the resource-isolation and entity-texture rules in `SKILL.md` rather than relaxing them.

## Zero flickering faces

Every model must pass the [surface audit](model-audit.md) before delivery. Check the saved project and final exports, including assembled variants and motion. Use offline `--fix` on a new copy first for authorized repairs, even without MCP. Only handle unresolved cases manually. Re-export and rescan. Never sign off on flicker, unresolved risks or missing coverage.

## Prioritize The Available Blockbench MCP

- Inspect the Blockbench MCP tools actually exposed in the current session, their descriptions, and input schemas before invoking them. Confirm the target project/model and supported model format from available evidence. Do not infer a callable tool from configuration alone or invent operation names, parameters, or capabilities.
- Use Blockbench MCP first for supported modeling, UV, texture, display-preset, inspection, and export operations. Do not bypass a working, applicable MCP operation merely to generate model JSON with a script or automate the GUI instead.
- For on-demand tools, load the exact operation through the host's `load_tools` before calling it. On `unknown tool`, refresh the current tool list and reload the operation once. Check the project and any prior write before retrying. If still unavailable, report the missing operation.
- If MCP is unavailable or lacks a required operation, report the specific limitation and use only an available, authorized alternative. Never silently claim MCP was used, install a bridge as an unstated prerequisite, or waive UV unwrapping because the preferred tool cannot perform it. If no available path can meet the UV requirement, report the blocker rather than substitute palette-based mapping.

### Texture creation

Start `create_texture` with only the fields the task needs. For a plain filled bitmap use `{"name":"atlas.png","width":128,"height":128,"fill_color":"#161329"}`. For image input use `data` instead of `fill_color`. Omit unused fields entirely. Only pass `group` for an existing target group and `pbr_channel` for a verified PBR material in a PBR-capable format.

`width` and `height` specify bitmap pixels. Preserve the current logical UV canvas by default. Only supply `uv_width` and `uv_height` together for an intentional override when `get_capabilities` confirms `per_texture_uv_size` is true for the active format. For false or unknown support omit both keys, even if the schema lists them. If the project canvas itself must change, use the authorized native project workflow and verify `texture_width` and `texture_height` with `get_project_info` before unwrapping. If unavailable, report the pending resize. Never resize the project just to create a bitmap.

On `project-wide UV dimensions`, check `list_textures` for an existing result before retrying once without both UV keys if the project canvas is suitable. Do not bypass validation with `risky_eval`. Read back `bitmap_size` and `uv_size` independently before painting.

## Minecraft Art Direction

For every asset with authored motion, use the [animation authoring guide](animation-authoring.md) to design and build the motion before applying the existing visual and surface audits. Review at least one related case for its transferable motion relationship; do not copy its timing, pose values, or curve preset without checking the target rig and runtime.

涉及取舍时，从[视听经验](experience/media.md)按观察距离、运动关系或触发条件选证据。若现有参考的约束不同，保留目标作品的设计意图，改用符合当前条件的方案；不要拼接案例里的装饰清单。

先按[跨来源取证](agent-lookup-guide.md)提取可迁移的关系，再选表现方式。对每个参与运动的对象，先确定谁驱动谁、谁受约束、谁跟随，以及哪个事件改变这种关系。区分必须同时发生、必须先后发生、可以重叠和绝不能重叠的动作。每次交接写清前置条件、空间锚点、接管时刻、结束状态和中断去向；下一动作从实际结束姿态、速度和持有状态开始。视觉与音效跟随真实事件而不是固定帧号。静态特征按功能、材质与观察距离选择，不能把案例的图案、颜色、字形或部件清单提升为全局默认。

用变化验证动作关系：改变目标位置、速度、负载或进入相位之一，检查接触前后是否滑动、跳变、穿插、重复触发或漏停声音；再在交接前中断，检查尚未发生的结果是否被错误播放。刚性连接要保持相对变换，柔性跟随要能解释滞后，脱离后不应继续被原锚点牵引。先修关系和时序，再调曲线；没有该关系的题材不要硬套接触、停顿或回弹。下面的案例均不替代此检查。

### 建模提示词

建模前明确实际功能、生长阶段、结构组成、材料属性、运动方式和预期观察距离。现实对象要对照同类结构、生物力学、运动规律和材料特性，方块化时保留关键的受力、连接和活动关系。幻想生物结合世界观与现实原型推断结构。用户指定的特殊形态、幼体、夸张风格和超自然机制优先。

#### 参考驱动的结构辨识与灰盒关卡

用户没有提供参考图时，建模或绘画前主动搜索适合当前目标的视觉参考，并记下可回看的来源以及它具体帮助判断的轮廓、结构、材料、像素组织或运动特征。优先选能观察到相关特征的实物、示意图或可信创作样例；不要只因名称相似就把无关图当依据。用户已提供参考时，以用户指定的图作为目标基准；搜索仅用于补足图中看不清且会影响判断的角度或结构。

对现实中可辨识的物件，或制作者对类别结构、比例和运动不确定的设计，必须对照多角度参考；至少一个角度能看清主要侧影，另一个能确认厚度、遮挡或连接关系。把类别标志部件、相对位置/尺寸和不可被装饰替代的功能结构写成短清单。对抽象或独创设计，搜索结果可以是相近的结构、材料、表面或动作参考，只用来回答当前的不确定点，不得用相似题材替换用户设定或限定最终造型。若搜索不到适用参考且这个缺口会改变类别辨识或结构判断，再向用户索取参考；不得以瞎猜补齐。

随后只做低成本剪影或灰盒，以目标模型尺度、展示方向和关键部件验证该清单。与参考对齐主要轮廓、部件顺序、比例关系和活动空间；例如机械物件应先看机构本身能否被认出，再加奇幻纹样。此关未通过时停止扩充几何、UV、贴图和动画，先修灰盒并在同镜位复核。抽象幻想设计按用户设定验证，不强制套用现实物件参考。

分工前共享所用参考与角度、模型坐标/前向/上向约定、骨骼父子与枢轴约定、完整动作清单、贴图审查标准和唯一整合负责人。每阶段冻结当前通过的源文件及证据；后续任一修改都使受影响的检查失效，须对最新工程和导出重做。相同根因反复返工时暂停继续盲改，先交付失败时刻/视图、已试修改及结果，再决定下一步。

#### 生物制作经验

收到“做一只生物”“配一套基础动画”或多阶段委托，先从用途定出要保留的轮廓标志、材质、发育阶段和实际动作。用下表逐项对照自己的方案，新增部件或片段也要补做对应样段。每行给出制作顺序和返工条件。只做涉及的内容，不要求用户预先列出风险、审批小样或补写提示词。仅做静态模型时只检查相应造型和材质。

| 设计中出现的内容 | 起手怎么做 | 看到什么要先改再继续 |
|---|---|---|
| 成幼体或变形阶段 | 先共用吻部、眼位、肩带等识别标志。实尺并排定体量，再按同一躯干长度并排看幼体的头眼、爪、翼梁、关节块和露出的膜面。 | 若幼翼看起来像几根粗杆，拆开看梁厚与跨度、关节体积和膜面积，先调遮膜或挤占活动空间的那一处。保留有承重理由的大爪与幼态表情。 |
| [脊刺、鳍条、羽列或甲片](#设计重复结构) | 先在一个转折处做相邻单元。沿附着面定根宽和倾斜，借主体起伏安排主峰、过渡和收尾。骨刺做出厚根与收尖，鳍膜的峰谷跟随支撑条。 | 灰模侧面只见并排短棍、根部像插上去、转折断开时先修轮廓。恢复翼等遮挡物后再按玩家视距复看。 |
| [基材上带热区、亮纹或磨损](#材质和交叉图案的试画) | 试画必须覆盖最终会批量复制的真实单元，连同侧面、尖端封面和邻面。先画出连续的骨质或角质，再从实际热源向外画亮核、过渡和冷边。 | 试画中用占位色跳过该部位无效。若尖端变成平齐色帽或亮处断成无缘由的暗洞，把端面像素对应回实体，修正分区后再铺开。 |
| [遮挡随视角或姿态变化](#显露面验收) | 在弯折处和开口内各选实际存在的风险面，摆到最容易看清的位置，与常露的邻面一起试画。 | 关节伸展后纹路断成色带、张开后内腔像平板，先按实际露出的范围补画，不收小动作遮丑。 |
| [行走或奔跑](animation-authoring.md#地面接触) | 先画一根前进箭头和地线，定每只脚落地、承重、蹬离、前摆的落点，再反推关节。普通前进时脚踩地向身后走，抬起后向前送。 | 带地标试播一整步。贴地前送先改相位或坐标转换。方向正确仍滑再配步长、时间与实体速度。两个年龄的走和跑分别验证。 |
| [主动扑翼或游动](animation-authoring.md#介质推进) | 从用力面定姿态。以下扑供力为例，先收翼准备，展开推压，卸力回收，再让外翼、胸肩和尾响应。 | 同高度对照去回程。翼尖原路折返、推压中途无故刹停或反向时先修中间姿态和速度。正常速度连看几圈再调细节。 |
| [孵化、开裂或脱离](animation-authoring.md#可等待的破损和脱离状态) | 在灰模上先选每块的接触边。裂纹可以先只改变表面，裂口绕尚连接的边打开，完全脱离后再飞散落地。 | 单独循环孵育、停住开裂，永不触发下一段。整组离座或任一块无依据悬停时，先恢复承托或做出落稳姿态，再同步下一段起点。 |
| [眼神、呼吸及其他微动作](animation-authoring.md#微动作与状态) | 用同一张脸先做出可区分的状态。例如待机偶尔眨眼，苏醒先睁眼再复眨，入睡后闭眼。无眼睑时用视线、耳须或姿势。 | 睡眠还在睁眼或所有部位同拍时，检查谁接管轨道以及中断后的复位。修正其他比例时复看已认可的表情。 |

先用代表样段验证每种机制。把通过的做法用于同类部件，最终检查每个导出版本。缺少具体做法时从技能根运行 `python -X utf8 scripts/mc_ideas.py "<当前涉及的关系>" -v experience --limit 2`，只补查有疑问的部分。

#### 灰模与发育对照

灰模阶段从多角度核对主体比例、承力结构、关节位置、活动空间、重心和负空间。沿支撑点追踪载荷，在极限姿态检查部件间隙和轮廓。比例妨碍功能时优先修改几何，再复查同一姿态。局部修改保留未受影响的结构。

- **生物体型。** 题意指向成熟的大型个体时默认按成年体设计，如未另作说明的巨龙。幼体、特定品种、夸张风格和明确的超自然机制按设定处理。选运动方式相近的现实生物核对承重、关节行程与重心，再用游戏参照检查方块化后是否仍有相应体量感。奔跑看支撑足与躯干，游动看推进面与躯干弯曲的联系。
- **发育对照。** 按发育、负载、能力和熟练度分别判断。实际尺度与归一化尺度各输出一组同屏灰模。参照量选可比的解剖结构，变态发育按新旧功能分别检查。区分可见骨质、动画骨、枢轴和控制层级。
- **靠翼飞行。** 在同尺度俯视和侧视下比较充分展开、收拢和下扑极限。记录翼展相对躯干长度、翼根宽度和有效翼面相对躯干投影的关系，尾饰单列。检查翼面能否在肩部传力，扫过身体和地面时是否有空间。若厚重躯干配短窄翼却要持续飞行，先试加大翼面、改变翼根或减轻躯干轮廓，再看[扑翼过程](animation-authoring.md#从运动机制检查过程)。参照物的比例不能直接充当通用阈值。缺少质量、速度和气动数据时只评价视觉可信度。
- **设备结构。** 用工件、工作行程和承载方式确定立柱、导轨与滑块的截面。从常用斜视角检查近端、远端和最低工作位，确认工具尖端、接触面和成品轮廓可见。遮挡时试移柱、分离承力框与细导轨或调整截面。重载设备保留必要厚度。

#### 分工模板

> 主体与用途 / 须保留的辨识特征 / 共享的解剖或机械标志及允许变化的比例 / 材质辨识点 / 实际前进方向、负载和代表动作 / 玩家视距与相机 / 哪些面何时露出、需要和哪一面比 / 最早能推翻方案的灰模、局部试画或动作样段 / 交回的成品与待验证项。

主代理按[生物制作经验](#生物制作经验)或实际机构填写适用项，把做法、失败信号和专项段落链接直接写入每份委派。自动提示可能只给主会话。分做成体、幼体和蛋时，两位生物制作者按共同参照交灰模，主代理合并两种尺度复看后再定稿。各自的走跑、飞行按实际动作交样段，蛋的制作者另交孵育和开裂独立保持。主代理直接复看样段，记录输入版本、镜位或采样条件与缺口。缺少某项就补该项，不能凭其他样段或“审计通过”放行。

### 设计重复结构

先标附着处、传力方向、根部、主体与末端。沿主体走势安排主次、间隔、倾向、转折和收口。秩序明确的结构可规律重复，有变化时交代结构原因。先做包含根尖、邻件和一次转折的小段，遮掉纹理看轮廓，再恢复正常遮挡和玩家视距。若部位像一排随机插上的短条，先改附着、轮廓或节奏，再上细节。

从侧视和斜视核对厚度、遮挡与活动空间。厚度和运动决定外轮廓时用几何，支持裁切的薄片可用透明缺口表达膜缘，表面明暗与磨损交给纹理。局部对照先固定几何改变材质，再固定材质逻辑改变几何，最后检查组合。几何变化须重新核对实际 UV，保留未涉及的身份和造型。

### 先选表现方式

先看[同类资源如何被加载](community/index.md#asset-trace)。[Blockbench 的 Minecraft 风格指南](https://blockbench.net/wiki/guides/minecraft-style-guide/)提供原版尺度与简化轮廓的参考。下面的造型、配色和运动举例是选择依据，不是每个项目都要套用的风格。用户指定的风格、交付格式和工程实际能力决定取舍；UV 先行、显示预设、资源隔离和验收要求仍按专节执行。

| 玩家看到什么 | 先试什么 | 何时改方案 |
|---|---|---|
| 背包里的食材 | 在目标像素网格画独立图标；先看单色剪影，再用明度区分果肉与叶片 | 缩小时认不出，先改外轮廓和留白。仅做平面图标不用虚构立体工程或展开步骤。 |
| 连续铺设的砖、木板 | 把同一面横竖平铺并检查转角，比较相邻块的缝宽、颜色和纹理方向 | 远处出现棋盘或重复亮斑，先修边缘与高对比簇。只有需要真实凹进、侧影或遮挡时才增加几何。 |
| 花叶、网格等薄片 | 目标渲染层支持裁切时，比较带透明缺口的面和实体方盒 | 从侧后方看穿帮、背面消失或缩小后断裂，核实剔除、透明模式与采样，再决定是否补厚。避免共面叠片。 |
| 会动的设备或生物 | 围绕运动轴或关节拆件，先检查静止、极限姿态与负空间 | 若只是亮灭或换花纹，先比较状态变体或动画纹理；若改变轮廓、抓取位置或遮挡，再核实骨骼或独立部件变换。 |

### 先做能推翻方案的小样

把目标拆成玩家一眼要认出的功能、参考作品中可测的特征、可自由探索的造型和必须验证的风险。以指定参考优先，不把上一个项目的配色、复杂度或曲线当成风格定义。轮廓或运动路线有争议时，用差异明显的小样检验选择理由；方向已确定就直接验证风险最大的部位，不为凑方案数重复制作。小样是继续投入的关卡：记录通过条件、观察角度和证据；失败先返工此阶段，不在错误轮廓或路线基础上精雕。局部修订只比较受影响部分，不重做无关设计。

先完成一个能验证关键判断的组合，例如转轴、臂杆与抓取端：参考/需求 → 灰盒轮廓与负空间 → 代表动作及极限姿态 → 实际 UV 与代表面试画 → 玩家距离、近景和多角度 → 试导出并回读。每一关通过后才扩展到同类部件或完整资源。轮廓不清改比例，动作漂移改枢轴或时序，字形破碎改笔画与 UV；不靠增加纹理分辨率掩盖几何或运动问题。只在授权范围内预览；没有证据不得编造观察。

### Controlled comparison

对比技能或创作方法前，先固定同一目标尺寸、占格、姿态、参考、必要字样、逻辑 UV 宽高、位图宽高、两轴纹素密度与例外区域，给两组完全相同的输入。固定投影、相机、画面占比、光照、纹理过滤、背景、导出后端和取样时刻；动作另锁定负载、路径端点、接触时刻、周期和播放速度，不锁死中间姿态或插值。只改变待测变量。若专测分辨率，单独开组，不冒充技能对照。

导出后从技能根运行 `python -X utf8 scripts/model_density.py A.json B.json --texture-a A.png --texture-b B.png`。输入实际对应的静态单图方盒，需 Pillow、NumPy、Shapely。0 表示逻辑画布、位图和启用面等权 U/V 联合密度分布一致；1 表示条件不同；2 表示不可测。非零时修正共同条件再测。即使同分布也可能交换了重点部位的密度，仍须核对对应焦点、遮挡和显示比例。多材质按已核实的材质分开比，不可拆分则明确缺证。不要把工具对等同于审美对等。

隐藏组名后先看完整循环和玩家距离，再看原像素裁片与接触帧。按预先约定的权重分别评轮廓与结构、材质与像素组织、功能与动势；明确哪些来自文件、画面、用户反馈或推断。偏好、参考接近度和交付门槛分列。缺少同条件证据允许给主观排序，不做因果结论；闪烁等阻断项不能用高分抵消。

### 动手前：先确定成品在哪里看

- Minecraft 方块按目标游戏资源设计，不能把通用体素摆件当成默认成品。先查项目同类资产、加载方式、占格与动画要求。以 16 模型单位为一格，分别标出静态占地、高度和运动包络；“两格高”只确定高度基准为 32，不自动确定底面积、碰撞或渲染器。
- 区分静态方块、带骨骼动画的方块和纯展示稿。遇到开关机、持续旋转等独立运动，先核实目标导出链能保留哪些几何、枢轴、轨道、透明与发光效果。未指定库不等于已选 GeckoLib。独立建模且未定后端时，用可分骨的立方体和普通贴图做可读主体，单独保留表现层，说明适配未验证；若要求直接接入且缺少决定格式的信息，按 §11 澄清。不得把 `free` 工程、预览发光或分组名称当成运行时支持的证据。
- 除用户指定其他风格外，以原版为基线，衔接项目已有画风。按主技能的图集流程各找一个材质或功能相近的原版和社区实例。看实际可用的贴图与模型，提取一条可应用的规律，例如炉口如何由暗槽包住亮面、铜板接缝如何跨面收口。只有路径或槽位时明确缺图，不臆测像素；只借规律，不复制素材。
- 先在常用玩家视角决定远看轮廓、中看功能焦点、近看材质细节。若核心是视觉重点，检查环带运动中是否持续遮挡它。按设计检查有意揭示的时刻。

### 展开时定尺度，展开后画材质

- 每轴密度 = 该轴 UV 跨度 × 位图该轴像素数 ÷ 逻辑画布该轴长度 ÷ 对应的模型边长，90°/270° 面旋转交换对应边。例：[Create 动力臂上臂](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/resources/assets/create/models/block/mechanical_arm/upper_body.json#L9-L16) 的东面为 6×6，Java UV 跨 3×3，32×32 位图、16×16 逻辑画布，实际为 1×1 纹素/单位。用这种局部测量选基准，不能用全图尺寸判定精细度。
- 铭牌先在目标像素格上定义统一字高、基线、笔宽、字距与留白，重复字形复用同一掩码。在最终 UV 朝向逐字核对原文和镜像；例如 `1` 保留可辨的短起笔、直干与底脚，不挤成折钩或与 `I` 混淆。位置不够先调整铭牌或构图，不擅改指定文字。旋转关节的定位线应有意指向刻度或停在内圈，逐件检查断头、孤点、邻岛串色和跨缝相位。分别检查原图、最近邻近景与缩小画面，区分原图杂点、采样闪动和几何重面；不能一律归因于分辨率。

- 原版常规方块默认一格宽对应 16 个可见像素。按实际面宽和 UV 在位图上的跨度核算两轴，不按整张图集尺寸判断。两格连续立面基准为 16×32；若 16 单位宽的面横跨 64 个独立纹素，密度就是基准的四倍。仅因打包需要扩大图集时保持面密度；项目或指定风格另有尺度时沿用并说明。小于一个像素的结构先合并、加粗或转成相邻面上的图案，不压扁 UV。
- 先铺有留白的主色块，再沿凹槽、搭接、受力边组织连续的明暗像素簇，最后放少量有含义的单点。机械件以中心线配对孔位、条纹和灯位，检查奇偶宽度、镜像方向与跨面相位；只让偏磨、热流等有原因的区域打破对称。自然表面按生长、流动或断裂方向聚簇，不强制镜像。禁止逐像素随机撒点、全图平铺抖动或给每个小面重复同一套亮框、四角钉和斜高光。
- 用不同的明暗形状区分材质，而非只换色。例：铸铁保留大块中间调，在压接处落暗；铜箍只在转折处断续提亮；陶瓷面收窄色差；发热体让亮核连成片、暖色边缘有缺口。不要把六面都画成自带高光的圆滑倒角。先完成一个代表面及其邻面，按实际显示尺度确认材质与接缝，再铺开同类部件。

### 材质和交叉图案的试画

原创像素贴图优先配合 `pixel-art-studio`。完成几何并读回真实 UV 展开后，按各部件的材质、表面处理和使用环境，在原尺寸逐岛设计色阶、像素簇、磨损、接缝及明暗。先试画代表面和相邻面，贴回模型观察、修订并复看，再扩展到其他部件。工具不可用时沿用同样的目检流程。分别看原像素、最近邻整数倍近景、游戏/物品实际显示尺寸和更大近景，并从能暴露遮挡、厚度、镜像或接缝的多个角度复看。记录“哪个部件、哪个观察尺度/角度、哪种形状或材料现在更容易辨认”；“贴图通过”或“风格自然”不构成证据。

贴图审查是视觉放行关卡，不能由 UV 无重叠、像素已填满、色板统一、透明比例、脚本成功或静态审计通过替代。明确寻找无依据的规则网格、十字纹、重复亮框、随机碎点、缩小后糊成噪声、材质读错，以及让翼面或其他薄结构读成整块方块/平板的情况。若表面图案在假装结构，或画风与用户要求/Minecraft 像素组织不符，退回代表面试片并在成品模型上复看；不要把装饰网格铺在整块不透明矩形上冒充薄膜轮廓。

薄片的缺口可以来自轮廓几何，也可以来自目标渲染层支持的透明裁切。沿实际边缘检查哪里应该透出背景、哪里必须连成受力面；透明占比不能证明轮廓正确，连续的硬壳也不需要凿出缺口。

让着色方向跟随实际表面的位置、结构和材料。跨面根尖纹、棱线、热源或受磨区可将 UV 像素回投到局部三维位置后再分区。检查端面、背面、镜像与转折，禁止假定每块 UV 的上方就是部件末端。若需同时读出骨质与火，先留连续基材与生长纹，再沿热源组织亮核、过渡带和冷边。区分贴图亮色、环境反光与运行时发光。暗像素可指裂隙、冷壳或遮挡。无依据的暗洞要追到具体面与绘制规则，修后再看。用同镜位对照灰模、无光照贴图与正常光照。隐去名称后应能看出从何处长出、由什么构成、为何发亮。

同光照下并排检查材质差异。布料用受拉方向和折痕组织明暗，塑料可用连续柔亮面表现成型外壳，橡胶以低反差哑光和接触磨痕表现抓握区，玻璃用边缘反光和透过的背景交代厚度。覆漆金属按漆面光泽处理，仅在有磨损依据的部位露出底金属。交叉图案还须核对设计要求的对称性及有意的不对称。

先分清基材、表面处理和磨损位置。裸木沿构件组织木纹，张紧蒙皮在支撑处显出轻微起伏，完整覆漆可遮住底材。光洁金属导轨沿轴向安排窄亮带、紧邻的暗带与较宽中间调，在滑块接触处收暗。与涂漆外壳并排缩看，若都像等宽亮边包住的塑料，先改明暗带的宽度与走向。粗糙金属按表面状态减弱反差。手绘高光只表达材质印象。

相交图案先确定主线、辅线与实际遮挡。用独立掩码处理交点，保留主线的可追踪路径，让辅线在交点减弱、留边或有意收口。沿两条线从交点向四侧检查宽度、方向和跨岛衔接，再缩小复看。若真实覆涂或压条应当截断底纹，保留有依据的遮挡。检查镜像侧与转角，避免绘制顺序意外抹掉整条标线。

### 显露面验收

**按成品中可能看见的范围画，不按默认姿态分正面和废面。** 每个部件都要考虑只露一条边、只露半个面或只在两键之间露出的情况。只要能看见，就要达到相邻成品面的材质完成度；不要求每面都有同样多的花纹。

1. **找出会露出的面。** 展开前绕看完整装配，补看低处仰视、高处俯视和斜穿缝隙的视角。沿搭接边两侧追踪。遮挡物移走后露出什么？它自己的背面、端面和内缘又朝向哪里？有运动或变体时，先用灰盒摆姿，再随最终片段和交接复查从遮住、初露、露出最多到再次遮住的过程。最大开度不一定露得最多。只有能证明在全部目标视角和状态中始终封闭的接触面，才可省略不可见细节。无法确定时按可能可见处理。静态件只查实际视角与装配。
2. **对照邻面试画。** 读回部件、面向、材质槽和真实 UV，在图上找到显露区与实体相邻边，核对旋转和镜像。先把风险最高的一处连同邻面画完并贴回。按活动范围画足被遮住的余量，避免沿某一帧的遮挡线截断图案或画死接触阴影。

   | 表面关系 | 试画与退回条件 |
   |---|---|
   | 同一层表皮跨过转角或分段 | 顺实体追一条纹路，比较方向、间距、像素尺度和明暗层次。固定转角要接上；活动搭接各自画足一层，在结构边自然收口，不强求所有姿态逐像素对齐。相邻面有层叠纹，转到端面却只剩拉直的底色条，须补画转折和重叠边。 |
   | 开口、内衬或断面换了材料 | 先分出外缘、厚度、内壁与深处，再按材质决定明暗和纹理。张口时沿颌缘看口腔和舌面，检查根部到尖端的形状、遮挡和亮区；即使设计为发亮，也不能只留贯穿全长的等宽色带代替体积。不要把外皮纹样铺进内腔。 |
   | 设计上连续的素面 | 对照参考与邻面确认轮廓、边界和深浅读得清即可。不能因色数少、像素行重复就判错，也不能靠噪点或统一描边证明画过。 |

3. **带回成品。** 从试画扩展到所有同类接合处，含镜像侧和后加部件。用最终装配对照原像素、最近邻局部和玩家距离；有动作时先正常速度看，再停在显露最清楚和最容易穿帮的过渡帧。记录 `部件/面与 UV → 视角、状态或片段秒数 → 对照邻面 → 通过、返工或缺证`。可以隔离部件定位，但不能用拆件图替代装配结果。漏画、无依据的断纹或占位色带阻断贴图放行。修后同镜位、同姿态复看，并扫过开合全程；仅贴图问题不改已认可的轨道、几何和有效展开。缺少对应画面时标未验证。

### 贴图哪里出了问题

把原图、模型对应面和最终显示尺度放在一起看。先定位哪一步开始不对，修改后用同样的镜位复查。

- 原图就读不清：临时去色看明度分组。例如红果与绿叶同亮时，先改变叶片轮廓或交界处的明暗，不靠更饱和的红绿硬分。用深浅两种背景检查透明边缘；检查不是改写原图。
- 原图正确，贴到模型上才歪：在预览副本上标出岛的方向和一对相邻边，检查旋转、镜像、UV 缩放及实际材质槽。先纠正映射再补跨缝笔画，不把镜像文字反画进共享区域。
- 近看正确，远看才有脏边：分别对比透明区边缘颜色、相邻岛和缩小采样；核实实际图集拼接、过滤与 mipmap。仅在确认串色且有空隙时扩边，不覆盖邻岛，不以关闭全局过滤代替修图。
- 静止正常，运动时闪烁：先区分轮廓细节跳动、透明排序与几何重面。用[模型审计](model-audit.md)查同屏几何，同时对照启停帧的可见性和材质；几何通过不能证明采样正确。

贴图放行记录须附原图、最近邻近景、目标观察距离和[显露面](#显露面验收)的装配画面，标出保留、返工或未验证的像素簇、材料与轮廓。进行方法对照时也要保留反例画面，验证没有把网格或透明度强加给硬壳、图标等无关结构。

### 精细度来自可读的变化

运动先定末端在什么时刻到哪里，再反推关节和速度。区分匀速传动、蓄力、加速、制动、接触保持、释放与回程；只选择机制需要的阶段。比较动作前后速度、转向连续性、持物稳定、相邻关节相位及中途打断。独立关节不能无依据地全程同步直线插值；有刚性传动或恒速依据时保留线性。可用多段关键姿态、非线性缓动、约束或程序驱动，不按关键帧数、曲线数打分，不给全部轨道套同一种缓动。

例：[Create 6.0.10 运动实现](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/kinetics/mechanicalArm/ArmBlockEntity.java#L195-L220) 让底座全程转向，臂段前半回到休息姿态、后半伸向目标，段内仍用线性插值。可借鉴的是动作分工，不是固定分半。核对完整动作及接触前后，不能只看首尾。扫描器不认识的曲线要保留原轨道，用目标后端核实并扩展验证或提供等效证据，不能为过检删曲线、改匀速或跳过片段；未覆盖仍阻断。

为有动态表现的主体设计一个能从轮廓或明暗读出的标志动作，再决定是否需要从属运动。刚性联动可以同步；独立机构则按动力来源和负载决定相位。效果必须服从目标格式，不能以“原版风格”为由直接删掉表现层。

例如微缩太阳：用阶梯状亮核定体积，断续外缘暗示光晕，偏轴弧带形成日冕，局部向外伸出再回落的弧钩表现耀斑。让机械环从前后错开穿过视线。若不能导出加色或透明层，用有间隙的实色亮弧和明度分层保留轮廓，不叠整球透明壳。这里示范的是层次，不是所有机器都要套用的零件表。

若要求四态，关机待机要能看出停机；开机让动力从底座传到主体；运行保留稳定主节奏与局部变化；关机体现能量消退和机构归位。逐对比对停机→开机→运行→关机→停机的边界姿态、可见性与两段循环首尾。若运行可从任意相位停下，还要检查非零相位切出，不能只对齐第零帧。

## Mandatory Authoring Order

动手前按[建模提示词](#建模提示词)选出最早要试做的部件和动作。第 2 至 5 步先在这些真实部件上走通，确认运动空间、轮廓和材质后再扩展。

先完成参考清单与剪影/灰盒比对并记录放行条件，再进入下列几何和贴图步骤；用户没给图时先搜索合适参考。未通过时不得用后续细节掩盖结构缺失。抽象设计仍按用户设定过同一灰盒关卡，但参考只用于补充其结构、材料、表面或运动依据，不要求现实原型。

1. Inspect the model format, geometry, existing textures, UV data, and target bitmap and logical UV resolutions. Follow [Texture creation](#texture-creation) for new textures. Preserve valid UVs and unaffected artwork. Do not repack the whole atlas merely to edit one part.
2. Establish the affected geometry and [identify surfaces exposed in use](#显露面验收). Unwrap every face that requires texturing before painting it. Cube/box UV or per-face UV may be used when supported by the format; each region needs usable area and a clear correspondence to the model. Preserve valid existing unwraps.
3. Inspect the actual UV layout before painting. Use a UV template/overlay when available, or read the face coordinates and texture dimensions to construct an equivalent drawing guide. Identify which UV region belongs to each affected part/face, including its orientation and boundaries. Do not substitute an imagined layout, another model's UVs, or a generic swatch sheet.
4. Paint the model-specific texture against that guide. Place base colors, material boundaries, and any requested surface details inside the corresponding UV regions, respecting face orientation and seams. A face intended to be uniformly colored may remain flat-colored, but must still have a properly unwrapped region painted for that face; this is not permission to collapse it onto a palette texel.
5. If geometry, texture dimensions, or UV placement changes during iteration, update the affected UV layout and its corresponding artwork together, then repeat the relevant correspondence checks. Never move UVs to arbitrary existing color patches merely to avoid repainting.
6. Apply the required display preset and any explicitly requested overrides under Default Display Presets below. Save the editable model and its texture dependencies, and export only the asset formats the task requires. Keep saved UV coordinates, texture dimensions, assignments, display transforms, and exported resource references consistent. Verify from read-back data rather than treating a successful write response as proof of correctness.

## Forbidden Palette-First Shortcut

Never create a palette/swatch texture first and then move, stack, shrink, or collapse model UVs onto its color patches as the texturing workflow. Giving that image a model-specific filename, enlarging the swatches, or calling it an atlas does not satisfy the UV-first requirement. Automatic color-to-face assignment is not a substitute for unwrapping and drawing against the resulting layout.

A palette may be used as a color-selection aid while painting the actual unwrapped regions. Deliberate mirrored or shared regions are not automatically forbidden, but must reflect the intended surface correspondence; they must not disguise palette sampling, replace the unwrap, or bypass `SKILL.md` resource-isolation rules. Do not add artificial detail solely to prove that a texture was painted.

## Default Display Presets

Unless the user explicitly specifies a different presentation, the preset selection is mandatory:

| Asset category | Required display baseline |
| --- | --- |
| Block | The default block preset |
| Weapon | The weapon preset |

- Apply the corresponding baseline when creating the asset's display settings and when modifying GUI, first-person, or other display contexts. A request that merely mentions GUI or first-person rendering does not authorize arbitrary custom rotation, translation, or scale.
- If the user explicitly requests a custom display change, override only the specified contexts/settings and retain the matching preset for the rest, together with any existing user-specified overrides. Do not reset intentional custom settings while making an unrelated geometry or UV edit.
- Inspect the presets actually available in the current Blockbench environment and verify which corresponds to the required category. Use the exposed, documented MCP operation when available. Never guess a preset name/ID or reconstruct preset values from memory; do not substitute a block or generic item preset for the required weapon preset. If the required preset cannot be identified or applied, report the limitation instead of inventing display values.
- Treat these presets as display-transform baselines, not permission to reshape the geometry or remap UVs to compensate for an incorrect display pose. Other asset categories are outside this two-category rule; follow their actual requirements rather than silently assigning them a block or weapon preset.
- Read back the saved display settings and required exports. Verify that they retain the selected preset or its verified equivalent through the target format's supported inheritance, and that every custom deviation is backed by an explicit user requirement. Include GUI and applicable first-person contexts in this check; check other contexts that were changed as well.

## Completion Checks

逐项记录证据与结论，区分通过、未通过、未验证和不适用。说明不适用的原因，缺少画面或播放证据的项目标为未验证。各项独立验收，技术检查通过后仍须用最终导出资源复看视觉表现，修订后复验受影响项。

1. 主体身份、生命周期与整体比例是否符合设定？
2. 支撑、传力、关节行程与运动机制是否可信？
3. 各材质在原像素和缩看时能否通过像素簇和明暗组织区分？
4. 图案在交点、镜像侧与跨面接缝是否连续？[显露面](#显露面验收)与邻面的材质是否衔接或合理收口，局部细节是否保留？
5. 正常速度下能否读出动作功能、重量感和完成状态？中断时进度是否正确？
6. 在玩家实际观察距离和常用视角下，轮廓、功能焦点和状态变化是否清楚？
7. 回读保存工程及导出资源，核对 UV 与贴图对应、几何、骨骼层级与枢轴、动画绑定与播放、格式和资源引用是否正确。

- 从最终工程和导出文件再逐项核对实际部件、阶段和片段，包括制作途中新增的内容。对照[生物制作经验](#生物制作经验)复查适用项的样段与失败信号。正常速度先隐藏标签盲看，再用同镜位、慢放、轨迹或局部裁片定位。已发现的错色、反向步态、无故刹停、悬空或表情冲突必须修正并复验后才能通过。复验只重采受影响证据，最终覆盖要求仍按本节执行。

- 分开验收画风与表现力。先在原尺寸 UV 面上检查像素簇、成对结构和跨面接缝，再按同镜位、同尺度对比玩家视角下的静止与运动。遮掉特效仍须认得主体与材质；恢复特效后应能指出焦点、前后层次和状态差别。缩小后若只剩碎点，先合并色簇；像塑料则先打断统一亮边；主体被遮则先调间隙与相位。修后同条件复查，不用其中一项的优点抵消另一项的缺陷。缺少画面时分别标明未验证项。几何数量、活动骨骼和透明重叠仅是成本线索，不能据此宣称实测性能。

- 按[动作反馈的适用范围](animation-authoring.md#动作反馈的适用范围)区分版本和评价维度。已认可的运动不替贴图过关，局部材质缺陷也不推翻已经成立的动作设计。

- Check spatial overlap separately from UVs. For final GeckoLib cube exports run the [model and motion audit](model-audit.md) on the packaged geometry, animation and texture. Where supported and authorized, inspect the [blind sequence and same-camera comparison](animation-sheet.md) before accepting the asset. Include rest, maximum reach, actual hit, recovery, phase change, fall and loop seam where applicable. Check the usual low player angle in addition to front, side and rear. Report skipped tracks, uncovered frames and remaining visual or in-game checks explicitly.

- Confirm that the affected textured faces have valid, non-degenerate UV regions within their assigned texture bounds, with intended orientation and no accidental overlap or stretching. Check the actual model format and saved data rather than assuming one universal UV representation.
- Compare the UV layout/template with the resulting texture: each affected part must map to its intended painted surface region, and the work must not reduce to mapping arbitrary faces onto a prepainted palette. Retain available authoring evidence of the UV-before-paint order; final pixels or a visually acceptable preview alone do not establish how the asset was authored.
- Check texture dimensions, assignments, file references, and consistency between the editable model and required exports. After UV or geometry edits, confirm that no affected face still uses stale artwork or coordinates.
- Check that blocks use the default block preset and weapons use the weapon preset, including the saved/exported GUI and applicable first-person transforms. Verify the scope of explicit overrides; a correct UV layout does not establish correct display settings.
- Inspect available model previews and UV/texture views for seams, unintended mirroring, bleeding, or misplaced detail. Respect `SKILL.md` Verification Scope: a modeling request does not itself delegate client launching or interactive testing. Use permitted saved-data checks and already available evidence; leave undelegated client tests to the user and explicitly report missing visual evidence.
- Report the MCP operations actually used or the fallback limitation, the saved model/texture locations, the selected display preset and explicit overrides, and which UV, texture, display, export, and visual checks were verified. Do not mark the asset complete when its required unwrap, UV-guided texture, or required display preset is missing.
