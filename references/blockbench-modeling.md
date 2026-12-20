# Blockbench MCP Modeling And UV-First Texturing

Use this reference when creating or modifying Minecraft models, UVs, textures, or display transforms in Blockbench. These requirements are hard constraints, including for generated examples and assets. They supplement the resource-isolation and entity-texture rules in `SKILL.md` rather than relaxing them.

## Zero flickering faces

Every model must pass the [surface audit](model-audit.md) before delivery. Check the saved project and final exports, including assembled variants and motion. Start read-only, repair in the native editor and rescan the exports. Only try `--fix` on a new copy when authorized and the environment permits it. For unsupported geometry use [equivalent checks and independent rendering](model-audit.md#等效检查与独立渲染). Do not change topology or thickness to satisfy a scanner. Never sign off on flicker, unresolved risks or missing coverage.

## Prioritize The Available Blockbench MCP

- Inspect the Blockbench MCP tools actually exposed in the current session, their descriptions, and input schemas before invoking them. Confirm the target project/model and supported model format from available evidence. Do not infer a callable tool from configuration alone or invent operation names, parameters, or capabilities.
- Use Blockbench MCP first for supported modeling, UV, texture, display-preset, inspection, and export operations. Do not bypass a working, applicable MCP operation merely to generate model JSON with a script or automate the GUI instead.
- For on-demand tools, load the exact operation through the host's `load_tools` before calling it. On `unknown tool`, refresh the current tool list and reload the operation once. Check the project and any prior write before retrying. If still unavailable, report the missing operation.
- If MCP is unavailable or lacks a required operation, report the specific limitation and use only an available, authorized alternative. Never silently claim MCP was used, install a bridge as an unstated prerequisite, or waive UV unwrapping because the preferred tool cannot perform it. If no available path can meet the UV requirement, report the blocker rather than substitute palette-based mapping.

### Texture creation

先查当前桥接工具的创建、列举、替换与回读能力，不能把另一套接口的操作名或参数当成前置条件。使用 `bb_*` 时，新建可用 `bb_create` 的 `plan.texture`，已有工程按当前 revision 用 `bb_edit` 的 `texture`；按契约传 `name`、`width`、`height` 和需要的 `fill`。灰模可用临时纯色，[正式图集](#灰模转正式贴图)从透明底开始。替换已有贴图先查 `bb_catalog` 的 `replace_texture` 契约。

位图像素尺寸与逻辑 UV 画布分开核对。保留已有画布；`bb_edit` 的 `uvSize` 仅在未放置元素时设置。只有格式和接口明确支持独立贴图 UV 尺寸才覆盖它。不要为创建位图重置项目尺寸。确需调整而接口不支持时，报告具体限制。

创建结果不明时先核回执与现有贴图，不重复创建。可按目录用 `bb_call` 的 `texture` 操作传 `list:true` 查列表，用 `bb_inspect` 查项目摘要和实际 UV，核实两种尺寸与映射后再画。禁止绕过工具校验。

## Minecraft Art Direction

For every asset with authored motion, use the [animation authoring guide](animation-authoring.md) to design and build the motion before applying the existing visual and surface audits. Review at least one related case for its transferable motion relationship; do not copy its timing, pose values, or curve preset without checking the target rig and runtime.

### 视觉目标与取舍

先读用户指定的参考、用途、画风、观看尺度和性能预算。区分明确要求与自主判断。没有气质词时从用途、设定和参考推断，标明依据。局部修改保留已认可的表现。起稿、分工和验收共用三项独立判断：

1. **真实可信：具体是什么，为什么这样构成和运动？** 先确认身份。把目标与最容易混淆的近邻对照，找出区分二者的比例、连接、受力或行为组合。现实对象以可信的结构和动作资料为准，复原有争议时区分证据与推定；虚构或夸张设计按设定自洽。真实感来自这些关系，不要求照片纹理或圆滑曲面。
2. **Minecraft 画风：用什么视觉语言表达？** 用方块化造型、像素簇、统一的视觉尺度和清楚的形体关系组织设计，允许丰富的体量转折、层叠和表面变化。原版用于校准尺度和表达方式，不规定精简程度。明确极简、原版复刻或指定参考时，以其概括程度、留白和特征为准。
3. **气质和力度：在这个状态下应有多强？** 写成可回看的短句：`视角或时刻 → 预期感受 → 产生它的可见关系 → 不足与过头分别是什么`。先用本体的姿态、体量分布、视线引导和发力节奏表达。若只能靠放大尺度、增添异类标志或把常态演成极限状态来加强气势，回退越界部分，重调本体。气势以符合目标为准，不按强弱排名；画风不能决定力度。

先守硬预算；受限时试改比例、负空间、色块分组或节奏以保住关键关系，仍无法兼得就指出具体冲突，不暗降目标或擅自超限。

按视觉作用分配细节。先定主形与焦点，再用次形交代连接、转折和前后，安静区给视线留路。对有争议的增删，固定镜位、尺度和动作相位，隐藏、合并或替换该处再对照。若改变剪影、体量、结构辨识、个性或运动读法，必须保留其作用或重新设计；若只添碎块、均匀噪声或抢焦，合并或撤回。若仍像同类通用占位物，先找缺失的关系并试出能看出差别的改法，不能因已认得就停，也不为证明精细而填满留白。

各阶段看实际结果，复用同一短句和现有预览，记录落差、责任层和同条件复查结果。**能认出但失去应有气质即未通过**；缺少对应证据为未验证。只在表现、功能和质量相当时优先较低实现成本。方块、骨骼、颜色、纹理层次、关键帧的多少都不能直接加减美术分，也不等于实测性能。

换风格、姿态或阶段后复查身份依据。偏好另一作品不等于要照搬它的身份标记。若既有参考的气质合适但结构不符，分别取证，不能把受欢迎的设计当成事实依据。

### 焦点附近的细节取舍

先让主体独自成立，再试加可选细节。固定机位、显示大小和姿态，比较不加、用贴图概括、独立造型的实际读法。若只多出几根方钉、抢走唯一亮面、堵住开口或让原本干净的轮廓破碎，且没有补充身份、功能或气质，就不加。不是每个现实部位都要单独建盒。例如花盘已交代中心时可省去外围花丝；若长蕊本就是辨识特征，则保留伸出方向、纤细比例和端头，改掉粗柱。必要的状态指示或结构件误读时重设计，不拿隐藏当修复。

### 判断运动关系

先按[跨来源取证](agent-lookup-guide.md)提取可迁移的关系，再选表现方式。对每个参与运动的对象，先确定谁驱动谁、谁受约束、谁跟随，以及哪个事件改变这种关系。区分必须同时发生、必须先后发生、可以重叠和绝不能重叠的动作。每次交接写清前置条件、空间锚点、接管时刻、结束状态和中断去向；下一动作从实际结束姿态、速度和持有状态开始。视觉与音效跟随真实事件而不是固定帧号。静态特征按功能、材质与观察距离选择，不能把案例的图案、颜色、字形或部件清单提升为全局默认。

用变化验证动作关系：改变目标位置、速度、负载或进入相位之一，检查接触前后是否滑动、跳变、穿插、重复触发或漏停声音；再在交接前中断，检查尚未发生的结果是否被错误播放。刚性连接要保持相对变换，柔性跟随要能解释滞后，脱离后不应继续被原锚点牵引。先修关系和时序，再调曲线；没有该关系的题材不要硬套接触、停顿或回弹。下面的案例均不替代此检查。

### 建模提示词

建模前明确实际功能、生长阶段、结构组成、材料属性、运动方式和预期观察距离。先判断[形态为什么成立](#形态为什么成立)。现实对象要对照同类结构、生物力学、运动规律和材料特性，方块化时保留关键的受力、连接和活动关系。幻想生物结合世界观与现实原型推断结构。用户指定的特殊形态、幼体、夸张风格和超自然机制优先。

#### 形态为什么成立

把第一眼想到的拼法当作待推翻的草案。问：**这些部件都在，也都接对了，为什么整体还可能不像？** 从参考找出决定形态的条件，比较同一对象换个处境时哪里应变、哪里不变。沿生长、受力、加工或使用留下的线索追到整体轮廓、空隙和表面，指出在使用视角能辨认的差异。先验证这条关系，再细分零件。无需编造不可见的来历，也不要求另做一套成品。

- 培育的植株与扎好插入的花束可以有同样的花。暂时遮住花头，从土面看茎叶如何利用盆口外的空间，再从侧面看是否只是整把直杆转了角度。按株性让叶、侧枝或花梗承担伸展，观察哪里让开、哪里回升或下垂。恢复花头后看轻重、朝向与开合是否顺着支撑变化；同期开花、直立主茎不必打散。俯看花心，低角度看瓣根；本该被包住的色块从侧隙漏出时，试压薄、并入贴图或重排内外层，不能用遮挡抹掉本就外伸的长蕊。
- 同一只装满的软袋，提起时重量落到提带，袋口收、底部悬垂；放下后底部摊开承重，提带可松弛。若只旋转把手，仍像同一个硬盒。换成刚性提箱，箱壳保持方正才可信，转而检查提手转轴与落地支点。

沿固定处到自由端、支点到负载或加工路径，指出哪段收窄、展开、转向或叠压，哪段应保持直、平或厚。实物关系拿不准时查能看清该处的可靠侧照或结构资料，把所见与风格取舍、用户偏好分开。

复制前连支点和两侧已有邻件做短样，从最能暴露误读的方向看灰模，必要时暂隐装饰。应变未变就回到约束处改走势、截面或分布；表面线索用材质试片验证。装回同尺度复看、换侧缩看，通过再扩展。自然不等于多折几段、加噪点或破坏对称。

#### 返工先保住什么

以用户最近的逐件评价选基准，不能默认最新一版最好，也不能因为一件退步就把整组回滚。开工前留存可恢复的基准，指出**要消除的缺陷、必须保留的优点、从哪个角度能看出损失**。把“饱满”等描述落到画面上：看外缘包住多少空间、相邻面之间露出多少背景、主体和支撑的视觉分量。明确不动的部位连同贴图和相对位置一起保护。

先只换一个影响结果的条件，装回整件比较。相同技法在另一件上成立的前提是什么？放射状薄瓣可用裁边拉出尖端；围成杯口的宽瓣若裁后露出贯通的缝，就要恢复瓣肩和前后包合。反过来，给散热格栅补满缝隙会抹掉功能特征。迁移判断方法，不迁移某次选择的形状、密度或工艺。

在同一相机、光照、显示尺度下并排查两件事：原缺陷是否解决，原优点是否保住。再看低侧、背面及放回系列的使用尺寸。若只修掉了交线，却把厚实的外壳拆成散片，退回该件基准，换接法或重排层次；不得以技术检查通过、零件更少或细节更多抵消视觉退步。没有同镜位证据时注明差异，不把换角度当作改善。

#### 参考驱动的结构辨识与灰盒关卡

用户没有提供参考图时，建模或绘画前主动搜索适合当前目标的视觉参考，并记下可回看的来源以及它具体帮助判断的轮廓、结构、材料、像素组织或运动特征。优先选能观察到相关特征的实物、示意图或可信创作样例；不要只因名称相似就把无关图当依据。用户已提供参考时，以用户指定的图作为目标基准；搜索仅用于补足图中看不清且会影响判断的角度或结构。

对现实中可辨识的物件或结构、比例、运动有疑问的设计，必须核对多角度：一个看主要侧影，另一个确认厚度、遮挡或连接。结合[视听经验](experience/media.md)，把参考中区分类别和体现个性的关系分别落实到[视觉目标](#视觉目标与取舍)：比较主次体量、疏密、方向和姿态，指出方块化后哪处要保留、夸张或改写以及原因。抽象或独创设计只借相关结构、材料或动作依据，不移植部件清单。搜索无果且缺口影响辨识或结构判断时向用户索取参考。

灰模先关掉纹理和特效，在目标尺度看剪影，再转斜面看截面、厚薄、连接、重心和负空间。对照参考或设定，问同类中另一种气质能否原样套用这个姿态和体量。若应由形体表达的差异消失，先改主形、姿态或支撑，再同镜位复查，未通过不铺开。由颜色或动作承载的特征留到色块试片或动作样段验证，不逼灰模独自承担。平面作品用轮廓与明暗稿代替灰模。

有附属形的灰模，先连着主体试一处[附着位置与过渡](#附着位置与过渡)，再复制或展开。次形不是焦点也要检查。薄片及收尖部位另验[局部厚薄比例](#局部厚薄比例)，成组或架空结构复看[体块、连线与空隙](#体块连线与空隙)。厚度、离面起伏、层间视差和独立行程由几何与枢轴承担，缺失就回改，不能用画阴影或外挂装饰补比例。面内轮廓依赖裁切时，关纹理只验载面结构，展开后保留真实遮罩验剪影与可见连接。表面分区和质感交给贴图，力的传递和意图交给动作。按[视觉目标与取舍](#视觉目标与取舍)决定保留或合并，再展开。

分工前按[分工模板](#分工模板)统一约定。每阶段冻结通过的源文件及证据；后续修改使受影响的检查失效，须对最新工程和导出重做。相同根因反复返工时先交付失败时刻/视图、已试修改及结果，再决定下一步。

#### 生物制作经验

收到“做一只生物”“配一套基础动画”或多阶段委托，先从用途定出要保留的轮廓标志、材质、发育阶段和实际动作。用下表逐项对照自己的方案，新增部件或片段也要补做对应样段。每行给出制作顺序和返工条件。只做涉及的内容，不要求用户预先列出风险、审批小样或补写提示词。仅做静态模型时只检查相应造型和材质。

先区分明确要求与自主设计。主题词可通过轮廓、材质或行为表达，不自动指定额外配件。准备重复醒目标记时，先在一处比较有无标记的效果，检查它是否有识别、构图或功能依据。保留明确要求的特征。

| 设计中出现的内容 | 起手怎么做 | 看到什么要先改再继续 |
|---|---|---|
| 成幼体或变形阶段 | 先共用吻部、眼位、肩带等识别标志。实尺并排定体量，再按同一躯干长度并排看幼体的头眼、爪、翼梁、关节块和露出的膜面。 | 若幼翼看起来像几根粗杆，拆开看梁厚与跨度、关节体积和膜面积，先调遮膜或挤占活动空间的那一处。保留有承重理由的大爪与幼态表情。 |
| [脊刺、鳍条、羽列或甲片](#设计重复结构) | 先在一个转折处做相邻单元。沿附着面定根宽和倾斜，借主体起伏安排主峰、过渡和收尾。骨刺做出厚根与收尖，鳍膜的峰谷跟随支撑条。 | 灰模侧面只见并排短棍、根部像插上去、转折断开时先修轮廓。恢复翼等遮挡物后再按玩家视距复看。 |
| [基材上带热区、亮纹或磨损](#材质和交叉图案的试画) | 试画必须覆盖最终会批量复制的真实单元，连同侧面、尖端封面和邻面。先画出连续的骨质或角质，再从实际热源向外画亮核、过渡和冷边。 | 试画中用占位色跳过该部位无效。若尖端变成平齐色帽或亮处断成无缘由的暗洞，把端面像素对应回实体，修正分区后再铺开。 |
| [遮挡随视角或姿态变化](#显露面验收) | 在弯折处和开口内各选实际存在的风险面，摆到最容易看清的位置，与常露的邻面一起试画。 | 关节伸展后纹路断成色带、张开后内腔像平板，先按实际露出的范围补画，不收小动作遮丑。 |
| [行走或奔跑](animation-authoring.md#地面接触) | 先画一根前进箭头和地线，定每只脚落地、承重、蹬离、前摆的落点，再反推关节。普通前进时脚踩地向身后走，抬起后向前送。 | 带地标试播一整步。贴地前送先改相位或坐标转换。方向正确仍滑再配步长、时间与实体速度。两个年龄的走和跑分别验证。 |
| [有翼飞行或游动](animation-authoring.md#介质推进) | 从灰模比较体量、负载、有效发力面与关节行程。按实际推进方式和目标状态，试出节奏、幅度与身体响应。 | 若换了体型或发力面仍沿用同一套节奏，先复验支撑、净空和换向。若行程不足或发生穿插，先改结构与联动再做其他片段。 |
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

> 主体用途与预算 / 参考角度、玩家视距 / 身份依据与可改比例、薄片侧影及收尖截面 / 附属形落点、连接方式与装回主体的视图 / 画风尺度、焦点与留白、可省细节 / 各状态气质的不足与越界信号 / 本工种负责的形体、材质或节奏与不可代偿的缺口 / 坐标前向和上向、骨架父子与枢轴、负载与完整动作清单 / 显露时刻及贴图邻面对照 / 交回样段、取舍前后证据、待验证项及唯一整合负责人。

分工时交代[决定整体形态的条件](#形态为什么成立)、容易误读成什么和能分辨的视角。子代理不得自行用数量上限替换视觉目标；发现缺口跨工种时交回对应镜位或时刻。整合负责人把各部分装回同一版本验收；局部合格但整体焦点、体量或节奏丢失时，退回最早偏离的一层重做。

主代理按[生物制作经验](#生物制作经验)或实际机构填写适用项，把做法、失败信号和专项段落链接直接写入每份委派。自动提示可能只给主会话。分做成体、幼体和蛋时，两位生物制作者按共同参照交灰模，主代理合并两种尺度复看后再定稿。各自的走跑、飞行按实际动作交样段，蛋的制作者另交孵育和开裂独立保持。主代理直接复看样段，记录输入版本、镜位或采样条件与缺口。缺少某项就补该项，不能凭其他样段或“审计通过”放行。

### 附着位置与过渡

**单件像、几何相交、连接可信是三个不同判断。** 从参考找一条能看清的连接，描述它在哪里起、朝哪走、如何转入下一个形体。遇到不同接法各试一处，样段保留接点两侧。若把次形沿主体移一段或换个角度也说不出差别，回查落点是否有依据；可自由布置的装饰不强求唯一位置。

- **生长或连续成形**：顺着主轴看分出的位置、根部宽窄、转向与展开顺序。有柄叶可从节位斜出，叶柄接入主脉，叶基再展开；宽叶直接横切细茎，即使薄得合适也像插片。无柄叶则看收窄、抱茎或贴生关系，不凭空添柄。鳍根沿躯干展开，不套叶柄结构。
- **缠绕**：连同被绕的主体试一段。沿藤身、绑带或绳索从前面追到侧后方，再从另一侧接回，检查绕向、进退、遮挡次序和分支落点。转到背面与持用近景，若只见两排短片或不相连的圈，先修路径，变薄、加叶或加噪点都不能补断线。随表面的绕纹可跨面画；离面、压叠或改变侧影处才需要相应结构。独立环箍不强连成螺旋。
- **装配或活动**：沿受力或运动方向反查接触范围、固定处与活动空间。例如转动的翼面看铰接轴和开合间隙，固定嵌板看槽口与贴合面。设计为直插、齐平或一体成形时允许硬转折；悬浮看间距与相对运动，不一律加底座、过渡块或紧固件。
- **成组负载先定支点再排布**：沿重力与其他受力方向，按轻重、可用空间和前后遮挡安排悬垂与疏密。逐件从负载经实际过渡截面反查支撑；直接着生、短接和长柄不能互换。不为逐件露全而均贴外壳，功能性阵列保留规律。
- **验关系，不数零件**：在使用距离先看整体，再换能错开遮挡的侧角，从次形反向追到主体。同骨不证明连接；若只能靠一个角度、同色或穿插掩盖断口，或接法与设定相反，先改落点、根部截面和方向，确有独立结构再添件。按同镜位比较修改前后；上色、透明裁切或姿态变化后，复查接点有没有被切断、遮死或滑离。只受托改纹理时指出几何问题，不越权改形。

**装回主体后另查[可见穿模](model-audit.md#可见穿模)。** 灰模先绕到接点另一侧，沿外表面找越界的尖角、碎片和交叉线，包含同一骨内相邻件。上色后带真实透明度、剔除和所有遮挡件复看；修改厚度、落点、转轴或裁边后复验。允许内藏的根部，不允许露到接缝之外的残角。

### 局部厚薄比例

**单片的肉厚、弯折的起伏、整组的体积要分开看。** 先沿参考中的自由边找能同时看到正反转折和窄边的一片。分清侧壁、倾斜露出的宽面、背后的下一片和投影。只见一个角度可判断视觉轻重，不从屏幕量出模型厚度。普通柔薄花瓣、叶面应读成舒展的面，边缘转过去只剩窄线；花托、叶脉或枝柄有体积，不代表整片跟着加厚。

1. **先量一片。** 沿局部法线量厚度 `t`，在同一截面量横跨片面的宽度 `w`，比较 `t/w` 和相邻支承件的粗细。计入膨胀、最终缩放与叠层实际外露边，不拿世界包围盒、全长或整朵直径作分母。分别查根、中段、收窄前和末端；追到新增的小盒，不能只查最大面。尖点宽度趋零时改看侧影是否收束。
2. **建盒时定厚，改用裁切时重定。** 用正反两面透明纹理裁出轮廓、无需可见侧壁的薄盒，局部法向有效厚度必须为 **0.01 模型单位**。例如宽面在 XY、无膨胀且单位缩放时，`to.z - from.z = 0.01`，不是把原厚度乘 0.01。换朝向认局部薄轴，保持宽面、接点与起伏。不能沿用 0.14，也不再压向零。复制前及导出后回读尺寸，计入膨胀和缩放；若格式取整、背面消失或闪烁，查精度、剔除与重面，不能静默加厚或判通过。

   后端可正确双面显示且无需实体时，也可用单张双面几何，不叠共面片。需要可见侧壁、传力或厚重材质时保留真实截面；其他未指定厚度的结构可固定宽面、角度和接点比较厚度，不因网格步长或纹素宽度把法向凑到 1。
3. **分开试起伏和围合。** 调厚时只改局部法向。若应有起伏，侧看同一片从根到自由边的截线：整片倾斜仍是直板，就在曲率变化处调整截面或补折面，让相邻面逐步转向。再斜看层距、开合和遮挡；直板围成方框或叠成厚圈时，分清是单片没转过去，还是层间缺少错位与空隙。刚性平板和设计硬折不强求曲率。撤去对轮廓、视差、遮挡和功能均无益的细分。
4. **装回再复制。** 正视看展开、侧视看截面、斜视看遮挡，三者须同时成立。几何轮廓看灰模，裁切轮廓看保留实际遮罩的中性色试片，不按载面外框判尖端。柔薄处出现厚墙、方帽尖或叶面与叶柄一样粗，按严重比例错误退回，不靠配色过关。特定角度消失先区分恰好侧对视线、背面剔除、采样或导出取整，仅未限定厚度的结构再考虑局部补厚。改后复查连接、UV 和显露面。

原版 Java 1.21.1 `BeeModel#createBodyLayer` 的翼面名义厚度为零，另有微小膨胀；[Create 6.0.10 的帆面与框架](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/resources/assets/create/models/block/white_sail.json#L58-L100)用不同截面。共同点是面与支撑分工，不是固定数值。肉质叶、铸造花饰、承压板或明确要求厚重的设计按各自截面校准，不能看到花形就一律压薄。

#### 边缘表达

**先选一张面该表达多大的形。** 缩看参考：若相邻单元连成完整色面，分界主要靠明暗，先用整面或分区试样，不默认一单元一盒。比如纹章的放射纹可以共面绘制，转动的风扇叶片要保留真实间隙与扭角。

先判形状来自**面内轮廓**还是**离面体积**。正看有缺口、转侧几乎没有厚度的部分，若目标渲染支持透明裁切，先在真实 UV 上试不透明像素与全透明留白。把一片、相邻片和层间搭接放在一起，与几何方案同尺度、同视角比较，再决定是否复制。窄瓣的尖、撕裂布边、羽片间隙可以裁出；卷起的布角、拱起的主脉、厚刃缺口要在侧影或遮挡中成立，保留必要的几何。两者可以并用。

**透明裁切不会沿新轮廓生成侧壁。** 裁口落在盒面内部时，外框侧壁连不到两条裁边。复制前和导出后，从近乎平行于宽面的方向缓慢换侧，盯住同一片的裁口：若正反边分成两条线、中间透出背景，就退回核对[实际厚度](#局部厚薄比例)和正反遮罩；不能拿正面正常、外框已贴图或数值达标放行。别把相邻片之间设计的留空填掉。

沿根部到末梢安排像素簇的宽窄和转折。若单片尚可、绕一圈却读成等宽方齿，先改收束长度、片间空隙和叠压，不能用更多小盒、滤镜或模糊掩盖。像素阶梯本身不是错误，刻意齿形也不磨平。

**裁后重新验连接，透明像素不算支撑。** 带最终贴图、实际透明度与剔除状态，从正反面、掠射角和接点下方追过裁边、侧壁、端盖与层缝，再缩到使用尺寸。应连处透空、孤线、露底、异色穿出或厚墙均退回。先查缺面、正反 UV 对位与遮罩，再分辨实体过厚还是邻件穿出。需要侧壁就核实裁口处确有壁面并补足映射；不需要才按[截面](#局部厚薄比例)试薄实体或双面显示。缩薄后复查导出精度、背面、闪面与支点。缺少裁切、背面或采样支持时换可用表达；编辑器效果不替运行时验证。

#### 花冠的分件判断

只用于花卉。先看整朵的轮廓、瓣间透空和侧影。侧看从瓣根经瓣腹到瓣缘的走势，再俯看层间围合；花心高度不能替代瓣面起伏。杯状包合、层间遮挡、独立翻动或近景起伏明显时，按层或按瓣保留真实几何。铸造花饰按金属截面和造型建模，不套用柔薄花瓣。

浅展且视觉上连成一片、材质支持裁切时，可在相接的浅折面上试连续透明纹理。沿实际 UV 铺相连的瓣根与主色块，用长短瓣、瓣肩和凹口分出瓣形。转侧查贴纸感，翻面查断纹和透明边；与分件方案同尺度比较，丢失体积或动作就恢复分件。

### 体块连线与空隙

缩到使用尺寸，先看哪些部分合成一个大形，哪些必须分开。沿外缘走一圈，再从悬出的端部往回追到支点。把露出的背景也当作形状看：哪里收窄交代汇合，哪里敞开才看得出层数或朝向？换斜角，区分真实连接、前后遮挡和轮廓刚好相切。单张图没露出的连接留待核实。

- **聚成一团还是分成几组？** 内层聚拢、外层翻开能托出上冲的花心；换成下垂的钟形花，间隔和垂向比填满中央更重要。让次形呼应主形最有辨识度的转折，不必等比复制细节。例如大花以四角外挑围住深色内口，小花只保留四角节奏；碗中花则用侧面收拢的花苞衬出舒展的正面。装饰性细枝可沿空处回折，若缩看像给轮廓描了一圈，试着缩短或移开，保留必要的连接。
- **薄面如何架起来？** 先定长轴上的截面变化和横向展开，再从露出的端头逐层追到根部。例如机鼻围绕桨轴集中体量，座舱留出凹口，机身向尾部收窄后再展开尾面。多层机翼从翼尖看宽面、薄边和空档，再看支柱两端是否落在对应构件上、斜撑交叉处是否真有接头。轮架从机腹追到轮轴。若斜看糊成厚板，先查截面、层距和前后错位；若像漂浮，先查接点与遮挡，不用黑线代替透空。装配规定的对称、等距和净空不为构图随意打乱。

对照：原版 Java 1.21.1 `BlazeModel#createBodyLayer` 把宽头部与细杆分开，`setupAnim` 改变杆组位置，悬浮无需补支架；[Create 6.0.10 的臂段与关节](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/resources/assets/create/models/block/mechanical_arm/upper_body.json#L8-L24)须结合[装配变换](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/kinetics/mechanicalArm/ArmRenderer.java#L129-L156)判断连接。实体整壳不强开孔，刻意遮挡也不要求每个角度都露全。

### 设计重复结构

先标附着处、传力方向、根部、主体与末端。沿主体走势安排主次、间隔、倾向、转折和收口。秩序明确的结构可规律重复，有变化时交代结构原因。先做包含根尖、邻件和一次转折的小段，遮掉纹理看轮廓，再恢复正常遮挡和玩家视距。若部位像一排随机插上的短条，先改附着、轮廓或节奏，再上细节。

从侧视和斜视核对厚度、遮挡与活动空间。厚度和运动决定外轮廓时用几何，支持裁切的薄片可用透明缺口表达膜缘，表面明暗与磨损交给纹理。局部对照先固定几何改变材质，再固定材质逻辑改变几何，最后检查组合。几何变化须重新核对实际 UV，保留未涉及的身份和造型。

### 先选表现方式

先看[同类资源如何被加载](community/index.md#asset-trace)。用[Blockbench 风格指南](https://blockbench.net/wiki/guides/minecraft-style-guide/)校准原版尺度，按[视觉目标与取舍](#视觉目标与取舍)、交付格式和工程能力选择下列表现方式。UV 先行、显示预设、资源隔离和验收要求仍按专节执行。

| 玩家看到什么 | 先试什么 | 何时改方案 |
|---|---|---|
| 背包里的食材 | 在目标像素网格画独立图标；先看单色剪影，再用明度区分果肉与叶片 | 缩小时认不出，先改外轮廓和留白。仅做平面图标不用虚构立体工程或展开步骤。 |
| 连续铺设的砖、木板 | 把同一面横竖平铺并检查转角，比较相邻块的缝宽、颜色和纹理方向 | 远处出现棋盘或重复亮斑，先修边缘与高对比簇。只有需要真实凹进、侧影或遮挡时才增加几何。 |
| 花叶、网格等薄片 | 先按[局部厚薄比例](#局部厚薄比例)试片，再按[边缘表达](#边缘表达)比较裁切与几何 | 背面消失或缩小断裂先查剔除、透明模式与采样。禁止用共面叠片补背面。 |
| 会动的设备或生物 | 围绕运动轴或关节拆件，先检查静止、极限姿态与负空间 | 若只是亮灭或换花纹，先比较状态变体或动画纹理；若改变轮廓、抓取位置或遮挡，再核实骨骼或独立部件变换。 |

### 先做能推翻方案的小样

按视觉目标选最可能失真的关系做小样。轮廓或运动路线有争议时比较差异明显的方案；方向已定就验证风险最大的部位，不凑方案数。局部修订只比较受影响部分。

先完成一个能验证关键判断的组合，例如转轴、臂杆与抓取端：参考/需求 → 灰盒轮廓与负空间 → 代表动作及极限姿态 → 实际 UV 与代表面试画 → 玩家距离、近景和多角度 → 试导出并回读。每一关通过后才扩展到同类部件或完整资源。轮廓不清改比例，动作漂移改枢轴或时序，字形破碎改笔画与 UV；不靠增加纹理分辨率掩盖几何或运动问题。只在授权范围内预览；没有证据不得编造观察。

### Controlled comparison

看比例和造型时按相同画面占比并排，看实际大小时按相同世界尺度、距离和地面参照并排。分别记录缩放和镜头。评气势时先排除放大、低机位或透视造成的差异；缺少可比镜位时只记录该画面观感，不能从截图大小推断实体尺寸或力度。

对比技能或创作方法前，先固定同一目标尺寸、占格、姿态、参考、必要字样、逻辑 UV 宽高、位图宽高、两轴纹素密度与例外区域，给两组完全相同的输入。固定投影、相机、画面占比、光照、纹理过滤、背景、导出后端和取样时刻；动作另锁定负载、路径端点、接触时刻、周期和播放速度，不锁死中间姿态或插值。只改变待测变量。若专测分辨率，单独开组，不冒充技能对照。

导出后从技能根运行 `python -X utf8 scripts/model_density.py A.json B.json --texture-a A.png --texture-b B.png`。输入实际对应的静态单图方盒或矩形面，需 Pillow、NumPy、Shapely。0 表示逻辑画布、位图和启用面等权 U/V 联合密度分布一致；1 表示条件不同；2 表示不可测。条件不同时修正实验条件再测；工具不支持时按实际拓扑和 UV 补等效测量，不能为比较改造型。即使同分布也可能交换了重点部位的密度，仍须核对对应焦点、遮挡和显示比例。多材质分开比，不可拆分则明确缺证。不要把工具对等同于审美对等。

新对照先隐藏组名、成本和数量，看玩家距离与完整循环，写下第一眼的气质、视线落点、动作意图及画面依据，再查局部、轨道与成本。按[七项验收](#completion-checks)分列判断，不用总分抵消缺陷。既有样本只读，条件不齐记录差异，不改作品凑齐条件；周期不同时同时注明真实秒数和对应相位。区分文件事实、可见结果、用户偏好与推测。偏好、参考接近度、交付门槛和成本分列；混合变量或缺证不作因果归因。

### 动手前：先确定成品在哪里看

- Minecraft 方块按目标游戏资源设计，不能把通用体素摆件当成默认成品。先查项目同类资产、加载方式、占格与动画要求。以 16 模型单位为一格，分别标出静态占地、高度和运动包络；“两格高”只确定高度基准为 32，不自动确定底面积、碰撞或渲染器。
- 区分静态方块、带骨骼动画的方块和纯展示稿。遇到开关机、持续旋转等独立运动，先核实目标导出链能保留哪些几何、枢轴、轨道、透明与发光效果。未指定库不等于已选 GeckoLib。独立建模且未定后端时，按造型和动作选择可编辑的方盒、薄面或网格，保留分件和表现层，说明适配未验证；若要求直接接入且缺少决定格式的信息，按 §11 澄清。不得把 `free` 工程、预览发光或分组名称当成运行时支持的证据。
- 衔接项目已有画风。按主技能的图集流程各找一个材质或功能相近的原版和社区实例。看实际可用的贴图与模型，提取一条可应用的规律，例如炉口如何由暗槽包住亮面、铜板接缝如何跨面收口。只有路径或槽位时明确缺图，不臆测像素；只借规律，不复制素材。
- 先在常用玩家视角决定远看轮廓、中看功能焦点、近看材质细节。若核心是视觉重点，检查环带运动中是否持续遮挡它。按设计检查有意揭示的时刻。

### 展开时定尺度，展开后画材质

先执行[模型 UV 分辨率偏向与锁定验收](styles.md#模型-uv-分辨率偏向)，再按展开与留边确定画布。无其他指定时原版兼容的模型优先按 **16X** 试画。以一格 16 模型单位、逻辑 UV 和单帧位图均为 128×128 为例，8 单位宽的边跨 8 个 UV 单位时是 16X，同一条边跨 16 个 UV 单位时是 32X。两轴都要量，显示缩放另计。

- 每轴密度 = 该轴 UV 跨度 × 位图该轴像素数 ÷ 逻辑画布该轴长度 ÷ 对应的模型边长，90°/270° 面旋转交换对应边。例：[Create 动力臂上臂](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/resources/assets/create/models/block/mechanical_arm/upper_body.json#L9-L16) 的东面为 6×6，Java UV 跨 3×3，32×32 位图、16×16 逻辑画布，实际为 1×1 纹素/单位。用这种局部测量选基准，不能用全图尺寸判定精细度。
- 铭牌先在目标像素格上定义统一字高、基线、笔宽、字距与留白，重复字形复用同一掩码。在最终 UV 朝向逐字核对原文和镜像；例如 `1` 保留可辨的短起笔、直干与底脚，不挤成折钩或与 `I` 混淆。位置不够先调整铭牌或构图，不擅改指定文字。旋转关节的定位线应有意指向刻度或停在内圈，逐件检查断头、孤点、邻岛串色和跨缝相位。分别检查原图、最近邻近景与缩小画面，区分原图杂点、采样闪动和几何重面；不能一律归因于分辨率。

- 原版常规方块默认一格宽对应 16 个可见像素。两格连续立面基准为 16×32；若 16 单位宽的面横跨 64 个独立纹素，密度就是基准的四倍。仅因打包需要扩大图集时保持面密度；项目或指定风格另有尺度时沿用并说明。小于一纹素先看作用：影响剪影、遮挡或运动的结构保留并试调截面或间距，表面信号可合并成簇；不压扁 UV。
- 先铺有留白的主色块，再沿凹槽、搭接、受力边组织连续的明暗像素簇，最后放少量有含义的单点。机械件以中心线配对孔位、条纹和灯位，检查奇偶宽度、镜像方向与跨面相位；只让偏磨、热流等有原因的区域打破对称。自然表面按生长、流动或断裂方向聚簇，不强制镜像。禁止逐像素随机撒点、全图平铺抖动或给每个小面重复同一套亮框、四角钉和斜高光。
- 用不同的明暗形状区分材质，而非只换色。例：铸铁保留大块中间调，在压接处落暗；铜箍只在转折处断续提亮；陶瓷面收窄色差；发热体让亮核连成片、暖色边缘有缺口。不要把六面都画成自带高光的圆滑倒角。先完成一个代表面及其邻面，按实际显示尺度确认材质与接缝，再铺开同类部件。

### 材质和交叉图案的试画

按[内置像素绘制流程](pixel-art.md)在原尺寸组织色阶与像素簇。立体贴图须完成几何并读回真实 UV 展开后，按各部件的材质、表面处理和使用环境逐岛绘制。先试画代表面和相邻面，贴回模型观察、修订并复看，再扩展到其他部件。工具不可用时沿用同样的目检流程。分别看原像素、最近邻整数倍近景、游戏/物品实际显示尺寸和更大近景，并从能暴露遮挡、厚度、镜像或接缝的多个角度复看。记录“哪个部件、哪个观察尺度/角度、哪种形状或材料现在更容易辨认”；“贴图通过”或“风格自然”不构成证据。

在同镜位比较主色稿和成品。若焦点与背景等强，先压低次区反差；若主色可认但材质、厚薄转折或个性被抹平，沿实际结构补有方向的中间层和局部对比。跨部件配色按[同色大面与局部强调](#同色大面与局部强调)试画。近看丰富、缩看成噪声就重组像素簇。色板预算按目标及项目定，辅助工具的默认色数、描边和抖动不能覆盖目标。UV 无重叠、填满、色板统一和脚本成功均不能代替视觉放行。表面图案在假装结构时回改形体，别在不透明矩形上画网格冒充薄膜轮廓。

画结构纹时，先从几何接点或材料形成处追到纹路终点，按实际走向、分支与疏密组织主线和色块。贴回后沿镜像、旋转和跨面处追一遍，断接或倒向先改映射或笔触。小尺寸先保主线，再留能读出的分支；羽状脉从主脉分出，平行脉不套分叉，木纹随切面、褶线随受力，不用无来源的平行线或噪点填空。

按[边缘表达](#边缘表达)核对透空和连续受力面；透明占比不能证明轮廓正确，连续硬壳也不需要凿出缺口。

让着色方向跟随实际表面的位置、结构和材料。跨面根尖纹、棱线、热源或受磨区可将 UV 像素回投到局部三维位置后再分区。检查端面、背面、镜像与转折，禁止假定每块 UV 的上方就是部件末端。若需同时读出骨质与火，先留连续基材与生长纹，再沿热源组织亮核、过渡带和冷边。区分贴图亮色、环境反光与运行时发光。暗像素可指裂隙、冷壳或遮挡。无依据的暗洞要追到具体面与绘制规则，修后再看。用同镜位对照灰模、无光照贴图与正常光照。隐去名称后应能看出从何处长出、由什么构成、为何发亮。

同光照下并排检查材质差异。布料用受拉方向和折痕组织明暗，塑料可用连续柔亮面表现成型外壳，橡胶以低反差哑光和接触磨痕表现抓握区，玻璃用边缘反光和透过的背景交代厚度。覆漆金属按漆面光泽处理，仅在有磨损依据的部位露出底金属。交叉图案还须核对设计要求的对称性及有意的不对称。

先分清基材、表面处理和磨损位置。裸木沿构件组织木纹，张紧蒙皮在支撑处显出轻微起伏，完整覆漆可遮住底材。光洁金属导轨沿轴向安排窄亮带、紧邻的暗带与较宽中间调，在滑块接触处收暗。与涂漆外壳并排缩看，若都像等宽亮边包住的塑料，先改明暗带的宽度与走向。粗糙金属按表面状态减弱反差。手绘高光只表达材质印象。

#### 同色大面与局部强调

先分清**物体的接缝与建模的切分**。沿装配后的构件找出纹向、真实分界和需要跨过去的连续表面，再映射到各岛。连续蒙皮跨盒延续，遇搭接、转面或材料变化再判断是否收暗或换纹向；不要照着每块方盒画框。截图中的亮暗也可能来自朝向、光照或过滤，不能反推出底材、原色板或自发光通道。

试画一段大面、薄边和接头。以红色机体为例，先铺能连读的红色中间调，宽面用相近红阶组成顺结构的长色簇，窄边概括成连续色带。按实际骨架或板件节奏轻分段，在嵌入、压接处局部加深；紧固点跟着接头走。黑胎与红轮心、深色桨叶与浅色轴毂用更大的明度差交代套接。若是无缝罩壳，保留转面，撤掉臆造的板线和钉点。

**让色阶也有方向。** 从暗红根部经橙色推到浅黄尖端，亮簇随外翻的边缘散开；深紫罩体下沿转成亮粉，视线就落在下垂的开口。先找需要强调的转折，再决定最亮处，不按画布从上到下套渐变。次要部位可以缩小同色面积或压低反差。暗座一小段暖色能接住上方亮核，冷色水面则能衬开浅色主体，不要求底座总重复主色。

暂隐徽记和细纹，缩看应仍能分清关键层次；恢复后若先看见满面格子，合并弱缝。转动模型换光照，若暗带仍像固定投影压在活动件经过的地方，分开处理材质色和动态遮挡。指定标识与功能色须单独复查，不随装饰一起削弱。

#### 原版兼容的风格化写实像素纹理

1. **定材质关系。** 按[展开时的尺度](#展开时定尺度展开后画材质)和实际 UV 定下像素预算。先看结构、加工和使用状态，给相邻部件排出基色、相对明度、冷暖、反射强弱与视觉主次。例如深色机械可以用冷深灰金属配略暖、低反差的哑光聚合物，用更暗的规则防滑纹区分橡胶，以少量黄铜、露底或涂装标记引导视线。换成白漆外壳或铜器时按实际表面重排，保持整体色调统一。
2. **逐岛重绘。** 高分辨率参考先提取上述关系、身份特征、功能标记、主明暗与高光方向。按各岛实际像素空间重组连续色簇，禁止直接整图缩放、随机像素化或简单采样交付。先合并过密加工纹、微划痕和缩小后变脏的碎亮点。非必要小字读不清可简化，指定文字按铭牌规则保留。三行高的金属面若上沿受光、下沿被遮，可分别画亮沿、主体色和结构阴影。平整且均匀受光时允许三行同色。
3. **让变化有出处。** 按折面、接缝、搭接、加强筋、导轨和材料纹路安排色阶与重复节奏。长壳沿加工轴铺低反差细纹，圆柱沿曲面转折分明暗带，环边沿周向跨岛对齐。倒角高光沿真实边缘延续，在转折或遮挡处收束。凹槽可用连续暗面配一侧窄亮边。调节帽与紧固件各按自身轴向处理。大面保持稳定，局部反差留给关键结构。禁止均匀撒噪点、灰白杂斑、乱划痕或等强亮框。磨损与污渍须有使用依据。允许单像素指示灯、钉头或焦点，来源不明的高光先删或合并。
4. **贴回模型验收。** 回读实际绑定的位图与导出像素。按下表逐项核对，缺少获准的实机观察时单列待验。比较分辨率时固定模型、配色、材质关系、光照、过滤、背景、机位、画面占比和动作时刻。逐岛重绘改变了细节时标出差异，避免把构图改进归功于分辨率。

| 观察条件 | 通过依据 |
|---|---|
| 全貌与正侧轮廓 | 能认出物体与功能结构。瞄具像增高架时先查底座高度、镜孔通视和开镜中心 |
| 正反、左右、顶底 | 同材质在转角处色调、纹向与明暗衔接合理。两侧精度一致，有依据的不对称可保留 |
| 第一人称或近景检视停顿 | 没有马赛克状明暗、无故跳断的亮线或零散脏点 |
| 第三人称或正常游戏距离 | 轮廓、主要部件和关键标记清楚，纹路不争夺焦点 |
| 动作与状态切换 | 按[显露面验收](#显露面验收)检查内壁、遮挡后露出的背面及接缝，和外表同一标准 |
| 同光照下的材料交界 | 能从色温、反差和亮带形状区分实际用到的材料 |
| 同镜位暂时移除孤立亮点 | 更干净且结构仍清楚就删掉。若功能信息丢失，恢复有意义的点或并入可读的簇 |
| 原版环境并排观察 | 与同版邻近方块、装备的像素尺度和整体风格协调 |

相交图案先确定主线、辅线与实际遮挡。用独立掩码处理交点，保留主线的可追踪路径，让辅线在交点减弱、留边或有意收口。沿两条线从交点向四侧检查宽度、方向和跨岛衔接，再缩小复看。若真实覆涂或压条应当截断底纹，保留有依据的遮挡。检查镜像侧与转角，避免绘制顺序意外抹掉整条标线。

### 显露面验收

**按成品中可能看见的范围画，不按默认姿态分正面和废面。** 每个部件都要考虑只露一条边、只露半个面或只在两键之间露出的情况。只要能看见，就要达到相邻成品面的材质完成度；不要求每面都有同样多的花纹。

**先试画，再复制。** 对每类共享结构或材质的部件，选一个代表件，把主视面和最容易漏掉的可见区域一起贴回检查。若转角、活动边或底面仍是占位色，先修样件，再向同类部件铺开。最终装配后复查镜像、尺寸变化和新增部件。可用[逐面像素检查](model-audit.md#逐面像素检查)定位异常，不能从统计值推断美术质量。复用前一阶段仍有效的证据，不要求逐面填表。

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

## 灰模转正式贴图

读回真实展开后、试画前，必须清掉灰模占位。新图从透明底开始。沿用旧图时按图层、临时绑定和原展开定位占位，清除整张图上的临时底色、测试色块和烘进位图的辅助线，包括岛间空隙和重排后废弃的区域。禁止按颜色全图抠除。保留有效 UV、正式材质、其他部件和必要的防渗色留边。

逐岛画足应覆盖的面，保留设计透明区。若另建正式贴图，须把相关面改绑到正式图，确认无引用后从交付工程移除临时贴图。重排 UV 后复查新旧位置。

## Mandatory Authoring Order

先按[视觉目标与取舍](#视觉目标与取舍)和[建模提示词](#建模提示词)完成参考、剪影或灰盒及细化复查。第 2 至 5 步先在真实代表部件上走通，确认运动空间、轮廓和材质后再扩展。

1. Inspect the model format, geometry, existing textures, UV data, and target bitmap and logical UV resolutions. Follow [Texture creation](#texture-creation) for new textures. Preserve valid UVs and unaffected artwork. Do not repack the whole atlas merely to edit one part.
2. Establish the affected geometry and [identify surfaces exposed in use](#显露面验收). Unwrap every face that requires texturing before painting it. Cube/box UV or per-face UV may be used when supported by the format; each region needs usable area and a clear correspondence to the model. Preserve valid existing unwraps.
3. Inspect the actual UV layout before painting. Use a UV template/overlay when available, or read the face coordinates and texture dimensions to construct an equivalent drawing guide. Identify which UV region belongs to each affected part/face, including its orientation and boundaries. Do not substitute an imagined layout, another model's UVs, or a generic swatch sheet.
4. [清理灰模占位](#灰模转正式贴图)后按展开逐岛绘制底色、材质边界和细节，核对朝向与接缝。纯色面也要在自己的有效展开区域内绘制，禁止缩到色板取色。
5. If geometry, texture dimensions, or UV placement changes during iteration, update the affected UV layout and its corresponding artwork together, then repeat the relevant correspondence checks. Never move UVs to arbitrary existing color patches merely to avoid repainting.
6. Apply the required display preset and any explicitly requested overrides under Default Display Presets below. Save the editable model and its texture dependencies, and export only the asset formats the task requires. Keep saved UV coordinates, texture dimensions, assignments, display transforms, and exported resource references consistent. Verify from read-back data rather than treating a successful write response as proof of correctness.

## Forbidden Palette-First Shortcut

Never create a palette/swatch texture first and then move, stack, shrink, or collapse model UVs onto its color patches as the texturing workflow. Giving that image a model-specific filename, enlarging the swatches, or calling it an atlas does not satisfy the UV-first requirement. Automatic color-to-face assignment is not a substitute for unwrapping and drawing against the resulting layout.

A palette may be used as a color-selection aid while painting the actual unwrapped regions. Deliberate mirrored or shared regions are not automatically forbidden, but must reflect the intended surface correspondence; they must not disguise palette sampling, replace the unwrap, or bypass `SKILL.md` resource-isolation rules. Do not add artificial detail solely to prove that a texture was painted.

## Default Display Presets

区分预设来源与展示位读写。若 `display` 只暴露 `slots`，仍可读取和设置展示位，但这不证明能枚举或套用预设。先核对当前环境中可验证的预设或等效继承值；缺少依据时只标明未确认的基准，不阻断独立的造型和贴图工作，也不为凑默认姿势缩短武器或移动握把。基准与指定握姿冲突时指出具体视角并确认要调整的展示位。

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

1. 隐去名称，先描述最终画面传达的身份、气质和个性，再与[视觉目标](#视觉目标与取舍)对照。用起稿的[近邻反例](#形态为什么成立)复看：生命周期、体量、姿态和主次形如何共同说明它正处在这个状态，而不只是部件齐全？薄片在导出后复看[单片截面和整组侧影](#局部厚薄比例)，焦点附近复查[可选细节](#焦点附近的细节取舍)。仅类别正确不得通过。
2. [附着位置与过渡](#附着位置与过渡)是否成立？指出落点、接法和能看清它的视角。单独给出[可见穿模](model-audit.md#可见穿模)结论，核对候选覆盖，包含同骨邻件和新增层。写明部件对、视角、状态和内藏或外露依据。近看交线后再缩看整体，裁边后另验[正反面和侧壁](#边缘表达)。再按用途核对支撑、传力、关节行程与运动机制。
3. 各材质在原像素和缩看时能否通过像素簇和明暗组织区分？
4. 图案在交点、镜像侧与跨面接缝是否连续？[显露面](#显露面验收)与邻面的材质是否衔接或合理收口，局部细节是否保留？
5. 正常速度下能否从发力、惯性和收势读出意图、性格、重量与完成状态？中断时进度是否正确？
6. 在玩家实际观察距离和常用视角下，轮廓、焦点、留白和状态变化是否清楚？与通过的小样相比，哪些层次被遮住或抢走注意力？若损及目标，回到责任层修正。
7. 回读保存工程及导出资源，核对 UV 与贴图对应、几何、骨骼层级与枢轴、动画绑定与播放、格式和资源引用是否正确。

- 从最终工程和导出文件再逐项核对实际部件、阶段和片段，包括制作途中新增的内容。对照[生物制作经验](#生物制作经验)复查适用项的样段与失败信号。正常速度先隐藏标签盲看，再用同镜位、慢放、轨迹或局部裁片定位。已发现的错色、反向步态、无故刹停、悬空或表情冲突必须修正并复验后才能通过。复验只重采受影响证据，最终覆盖要求仍按本节执行。

- 用以上证据对[真实可信、Minecraft 画风、气质和力度](#视觉目标与取舍)分别下结论，不能抵消。固定镜位和尺度，先看最终静止与运动，再关特效、去色或停帧定位。读成近邻先查比例与连接，像素尺度失调查 UV 与簇，力度不足或越界查姿态与节奏。恢复完整表现复验；任何一项失真都不能放行。

- 按[动作反馈的适用范围](animation-authoring.md#动作反馈的适用范围)区分版本和评价维度。已认可的运动不替贴图过关，局部材质缺陷也不推翻已经成立的动作设计。

- Check spatial overlap separately from UVs. For final GeckoLib cube exports run the [model and motion audit](model-audit.md) on the packaged geometry, animation and texture. Where supported and authorized, inspect the [blind sequence and same-camera comparison](animation-sheet.md) before accepting the asset. Include rest, maximum reach, actual hit, recovery, phase change, fall and loop seam where applicable. Check the usual low player angle in addition to front, side and rear. Report skipped tracks, uncovered frames and remaining visual or in-game checks explicitly.

- Confirm that the affected textured faces have valid, non-degenerate UV regions within their assigned texture bounds, with intended orientation and no accidental overlap or stretching. Check the actual model format and saved data rather than assuming one universal UV representation.
- Compare the UV layout/template with the resulting texture: each affected part must map to its intended painted surface region, and the work must not reduce to mapping arbitrary faces onto a prepainted palette. Retain available authoring evidence of the UV-before-paint order; final pixels or a visually acceptable preview alone do not establish how the asset was authored.
- Check texture dimensions, assignments, file references, and consistency between the editable model and required exports. After UV or geometry edits, confirm that no affected face still uses stale artwork or coordinates.
- 关闭 UV 叠加，回读交付工程和导出的整张贴图，检查 Alpha 通道并贴回模型。无用途的空白区必须全透明。发现[灰模占位](#灰模转正式贴图)残留、临时引用或应覆盖面被清空时，修正并重新导出复查，未通过不得交付。
- Check that blocks use the default block preset and weapons use the weapon preset, including the saved/exported GUI and applicable first-person transforms. Verify the scope of explicit overrides; a correct UV layout does not establish correct display settings.
- Inspect previews and UV/texture views for seams, unintended mirroring, bleeding or misplaced detail. Standalone modeling does not itself authorize a game launch. For mod integration follow [client verification](agent-client.md#启动测试端) within existing permissions. Report missing visual evidence.
- Report the MCP operations actually used or the fallback limitation, the saved model/texture locations, the selected display preset and explicit overrides, and which UV, texture, display, export, and visual checks were verified. Do not mark the asset complete when its required unwrap, UV-guided texture, or required display preset is missing.
