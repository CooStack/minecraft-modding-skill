# Better Archeology / 更好的考古

## 从哪个版本开始？

本手册以 Minecraft **1.21.1**、模组 **1.3.9** 的 `heads/1.21.1` 提交 `11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1` 为准。归档有 Common、Fabric、NeoForge；版本见 `gradle.properties:5`、`gradle.properties:11`、`gradle.properties:13`。清单另列 Forge **1.2.1-1.21.1**，但此提交无 Forge 模块，不把下文当作其接口；清单也无本项目 26.4 快照。索引收录 107 份代码、238 份数据、55 份配方、86 份标签、48 份方块状态、183 份模型、67 份纹理和 1 份动画元数据。公共代码主要分布在方块及方块实体、物品、菜单、配方、事件、Mixin、职业、结构和兼容包；玩法主线是找遗址、刷出物件，再修复化石或鉴定文物。

## 内容如何进入游戏和创造栏？

Fabric 初始化调用公共注册并接入交易；NeoForge 在模组构造时初始化，交易则等到服务器启动事件。公共入口集中连接配置、结构、实体、附魔、物品栏、方块、方块实体、菜单、配方、职业、破坏事件和声音；屏幕及渲染器由各平台客户端注册。加新内容时同时核对注册对象、物品形态、创造栏和服务端落盘 ID，别把客户端预览当成注册完成。见 `common/src/main/java/net/Pandarix/BACommon.java:41`、`common/src/main/java/net/Pandarix/item/ModItemGroup.java:25`、`neoforge/src/main/java/net/Pandarix/neoforge/BANeo.java:21`、`fabric/src/main/java/net/Pandarix/fabric/client/BAFabricClient.java:30`。

## 去哪里找遗址，为什么高地可能没有？

探索未生成区块，按群系找草地、红沙或沙地营地、沙地埋藏废墟、方尖碑、丛林庙、石阵、古墓、化石点和四种水下遗迹。遗址、化石、水下三组 `random_spread` 的间距／分离分别为 32/16、24/12、16/12（区块）。自定义类型先拒绝高度图首个占据高度不小于 150 的候选，再采样起始 Y 并调用拼图；地下墓穴和光之神殿的 `size` 都是 40，而多数小遗址是 1。新遗址须成套核对结构组权重、群系标签、入口池、拼图模板与处理器；改布点不会补生成旧区块。见 `common/src/main/java/net/Pandarix/world/structure/ArcheologyStructures.java:106`、`common/src/main/resources/data/betterarcheology/worldgen/structure_set/archeology_sites.json:57`、`common/src/main/resources/data/betterarcheology/worldgen/structure/catacombs.json:6`。

## 可疑土、红沙与含化石泥土怎么刷？

到现场对可疑方块持续用刷子，不要把它当普通泥土直接挖。模组注册可疑红沙、可疑泥土、含化石泥土；`SusBlock` 创建继承原版刷掘实体的 `SusBlockEntity`，由原版路径持有并解开战利品表。以针叶林为例，放置处理器匹配可疑泥土、设 `dusted=0` 并用 `append_loot` 绑定 `taiga_dirt`；仅摆出同款方块并不等于获得同一埋藏池。扩展某地层时，把结构绑定、战利品和四阶段外观一起检查。见 `common/src/main/java/net/Pandarix/block/ModBlocks.java:32`、`common/src/main/java/net/Pandarix/block/entity/SusBlockEntity.java:9`、`common/src/main/resources/data/betterarcheology/worldgen/processor_list/susdirt_taiga.json:20`。

## 何时升级刷子？

铁、钻石、下界合金刷耐久为 128、512、1024，默认刷掘间隔 7、5、3 tick，原版为 10；配置滑杆范围 1–10。物品层重用刷掘姿态，Mixin 同时调整使用节拍与刷掘实体冷却，犰狳识别也放宽到 `BrushItem` 类型；鉴定台另读速度，不走手持路径。整合包加新刷时分别测遗址、鉴定台、犰狳和原版刷回归，不能只看提示百分比。见 `common/src/main/java/net/Pandarix/item/ModItems.java:28`、`common/src/main/java/net/Pandarix/mixin/BrushItemMixin.java:15`、`common/src/main/java/net/Pandarix/mixin/FasterBrushingMixin.java:17`、`common/src/main/java/net/Pandarix/mixin/ArmadilloBrushingMixin.java:19`。

## 如何把碎片变成文物？

九个碎片合成一件未鉴定文物。空手打开考古台，放入刷子与文物，服务端方块实体自动推进；顶部进刷、侧面进原料（原料槽须空）、底部取出结果。每 tick 查找匹配配方，多项时随机选择，缺刷、无配方或选到不能堆入的结果就清进度；达到 72 点消费一件原料和一点刷耐久。台内三格、进度和使用计数写入方块实体，菜单拿同步数据画进度。加配方时优先验证三种输出交替、堵槽、拆台和重载，不能假设一个批次锁定某个结果。见 `common/src/main/generated/resources/data/betterarcheology/recipe/unidentified_artifact.json:9`、`common/src/main/java/net/Pandarix/block/entity/ArcheologyTableBlockEntity.java:128`、`common/src/main/java/net/Pandarix/block/entity/ArcheologyTableBlockEntity.java:253`、`common/src/main/java/net/Pandarix/block/entity/ArcheologyTableBlockEntity.java:348`。

## 鉴定出的三种附魔实际做什么？

鉴定 JSON 以 `betterarcheology:identifying` 产出带存储附魔组件的书。穿透打击在服务端改写保护附魔数值，默认留原值的 67%，不是直接扣除护甲；腾风在开始鞘翅飞行时加速，先经过平台的装备槽查询；挖掘附魔监听破坏事件，潜行时不触发，下方方块须过工具、硬度差及玩家限制检查，生存模式会损耗工具。三者均有配置开关；给新附魔同时定义物品支持范围和使用钩子，不要只添一本展示书。见 `common/src/main/resources/data/betterarcheology/recipe/penetrating_strike_from_identifying.json:9`、`common/src/main/java/net/Pandarix/mixin/PenetratingStrikeMixin.java:21`、`common/src/main/java/net/Pandarix/mixin/ElytraStartupMixin.java:17`、`common/src/main/java/net/Pandarix/events/TunnelingEventHandler.java:33`。

## 怎样修复和展示化石？

收齐同种头与躯体，用无序配方合成整件；鸡、苦力怕、豹猫、狼、羊、村民、守卫者各注册三种形态。头部实现头槽装备接口，方块摆放记录水平朝向。村民整件另有一格展示柜，空手交互打开；物品堆写入方块实体并同步，状态亮度跟随该物品对应方块的默认发光值，漏斗无曝露槽，移除方块时释放库存。新展柜宜沿用这种库存与视觉分工，测四方向摆放、无光物品、拆块和重载。见 `common/src/main/generated/resources/data/betterarcheology/recipe/chicken_fossil.json:2`、`common/src/main/java/net/Pandarix/block/custom/FossilBaseHeadBlock.java:70`、`common/src/main/java/net/Pandarix/block/custom/VillagerFossilBlock.java:80`、`common/src/main/java/net/Pandarix/block/entity/VillagerFossilBlockEntity.java:128`。

## 哪些整件化石有光环或驱怪效果？

放置鸡化石或守卫者化石，附近边长 10 的方盒内玩家分别续上 200 tick 缓降或水下呼吸。豹猫、狼化石则用不同类型的方块实体当恐惧信标，在苦力怕、骷髅目标注册处插入逃离任务；找不到更远的目标位或路径就不启动。距离判断直接比较平方距离和 `fossilFleeRange`，默认 20 不能读成 20 格；两个 Mixin 的所拦原目标也在开关分支内，不能假定关掉只少一个新目标。扩展驱怪时应验证配置组合、跨区块路径及扫描成本。见 `common/src/main/java/net/Pandarix/block/entity/ChickenFossilBlockEntity.java:22`、`common/src/main/java/net/Pandarix/block/entity/GuardianFossilBlockEntity.java:22`、`common/src/main/java/net/Pandarix/mixin/AddCreeperGoalsMixin.java:16`、`common/src/main/java/net/Pandarix/mixin/AddSkeletonGoalsMixin.java:16`、`common/src/main/java/net/Pandarix/util/FleeBlockGoal.java:111`。

## 考古学家能提供什么？

用考古台作为工作站，让可就业村民取得考古学家职业；交易含刷子、腐朽木料、灯笼及花瓶等，专家可卖铁刷，大师可卖钻石刷、文物碎片和地下墓穴地图。地图查 `on_catacombs_explorer_map` 结构标签，没匹配结构不可假设能买到有效目标。新增地图先改目标标签和交易，再核对两平台的 POI 与交易初始化。见 `common/src/main/java/net/Pandarix/villager/ModVillagers.java:16`、`common/src/main/java/net/Pandarix/villager/ModTrades.java:66`、`common/src/main/java/net/Pandarix/villager/ModTrades.java:116`、`common/src/main/resources/data/betterarcheology/tags/worldgen/structure/on_catacombs_explorer_map.json:2`。

## 普通花瓶、战利品花瓶和装饰材料有什么区别？

普通花瓶用于摆放；战利品花瓶走玩家破坏和掉落表两条路径。服务端的非创造、非精准采集破坏额外给 4 点经验；进度另行授予，蠹虫判定受方块掉落规则及精准采集限制，概率 1/25。腐朽木有原木、木板、楼梯、台阶、门、活板门等，另有虫蚀与裂纹泥砖系、雕纹骨块；音乐唱片《Swings》通过声音事件和唱片歌曲数据对应，不由花瓶交互播放。扩展装饰家族时补方块标签及变体配方；测花瓶要把经验、进度、掉落和生成物分开断言。见 `common/src/main/java/net/Pandarix/block/custom/LootVaseBlock.java:45`、`common/src/main/java/net/Pandarix/block/ModBlocks.java:97`、`common/src/main/java/net/Pandarix/sound/ModSounds.java:18`。

## 红石陷阱和生锈炸弹怎么运作？

给唤魔陷阱本方块或上方供红石信号，未激活时沿朝向在服务端生成三口尖牙，`ACTIVE` 由计划 tick 在 40 tick 后复位，不把 `TRIGGERED` 当作实际触发锁。右键生锈炸弹则发射投掷实体并伴随火焰或烟粒；碰撞爆炸强度 2.5，配置只在 TNT 与无方块交互模式间切换。扩展时分别测常供电邻块更新、旋转、实体与方块命中，并核对关地形破坏后实体伤害。见 `common/src/main/java/net/Pandarix/block/custom/EvokerTrapBlock.java:52`、`common/src/main/java/net/Pandarix/item/BombItem.java:32`、`common/src/main/java/net/Pandarix/entity/BombEntity.java:66`。

## 光辉与生长图腾如何布置？

放置或悬挂光辉图腾，空手使用切换全体、怪物、动物、玩家轮廓。效果由方块实体随机抽样，检测范围是以图腾为中心的立方盒；伤害另抽样，命中盒内怪物，不受轮廓选择限制。把生长图腾摆在作物旁，其随机 tick 按配置概率扫描邻地，仅对符合骨粉条件的 `CropBlock` 催熟，默认半径 5、触发率 20%。扩展先区分扫描范围、选择器、成长兼容和配置禁用行为。见 `common/src/main/java/net/Pandarix/block/custom/RadianceTotemBlock.java:99`、`common/src/main/java/net/Pandarix/block/entity/RadianceTotemBlockEntity.java:28`、`common/src/main/java/net/Pandarix/block/custom/GrowthTotemBlock.java:73`、`common/src/main/java/net/Pandarix/config/BAConfig.java:128`。

## 洪流与灵魂图腾如何使用？

手持洪流图腾右键，按视线给速度叠加默认 2.25 格/tick 的冲刺，落地时有抬升并启动 8 tick 旋转攻击；配置可先压平视线方向，冷却 120 tick、耗一点耐久。灵魂图腾短按后沿视线按方块交互距离查找可攻击目标，命中分支尝试造成 4 点伤害并治疗自己 4 点，冷却 180 tick、耗一点耐久；空挥不走这条分支。扩展应测向上、落地、墙体遮挡、免疫目标以及禁用时的客户端提示。见 `common/src/main/java/net/Pandarix/item/TorrentTotemItem.java:39`、`common/src/main/java/net/Pandarix/item/SoulTotemItem.java:67`、`common/src/main/java/net/Pandarix/mixin/TorrentTotemItemTickMixin.java:19`。

## 纹理、几何与动作怎么拆？

光辉图腾方块贴图 16×48，按 16×16 逐帧切三帧，每帧 8 tick，完整周期 24 tick；高频非透明色为暖棕 `#A05B23`、金棕 `#D1A75D`。村民化石贴图 64×64，以灰褐 `#9E9180` 为首；腐朽木板 16×16，以深褐 `#2D221C` 为首；考古台 GUI 为 256×256，主体灰 `#8B8B8B`。考古台几何是一块 `[0,0,0]` 到 `[16,16,16]` 的立方体，六面 UV 均 `[0,0,16,16]`，面朝向选择前、侧、顶、底图；光辉图腾站立模型继承原版灯笼模板而非自写几何。桌面刷子与文物由渲染器平放，进度箭头渐伸，`DUSTING` 控制粒子；这不是骨骼动画，索引也无专用骨骼动画资源。重制时先锁 UV 与帧尺寸，别把显示层当库存。见 `common/src/main/resources/assets/betterarcheology/textures/block/radiance_totem.png.mcmeta:3`、`common/src/main/resources/assets/betterarcheology/models/block/archeology_table.json:10`、`common/src/main/java/net/Pandarix/block/entity/client/ArcheologyTableBlockEntityRenderer.java:39`、`common/src/main/java/net/Pandarix/block/custom/ArchelogyTable.java:119`、`common/src/main/java/net/Pandarix/screen/IdentifyingScreen.java:49`。

## 配方浏览器、饰品槽和数据生成怎么接？

JEI/REI 都注册鉴定分类、配方入口和考古台 GUI 点击区；配方展示产物额外带随机提示，实际产物仅改名，不加这条 lore；附魔效果说明提供 `.desc` 翻译以供 Enchantment Descriptions 读取。腾风除原版胸槽外，源码分别查询 Fabric 的 Trinkets 背部披风槽与 NeoForge 的 Curios `back`；不据此承诺所有第三方版本。资源由公共手写数据和 Fabric datagen 输出组成，后者生成标签、掉落、配方及附魔等。改鉴定时宜共用配方数据，分别测无浏览器、装一个浏览器、饰品 API 缺席及非胸槽戴鞘翅。见 `common/src/main/java/net/Pandarix/compat/jei/JeiPlugin.java:38`、`common/src/main/java/net/Pandarix/compat/rei/ReiClientPlugin.java:30`、`common/src/main/java/net/Pandarix/recipe/IdentifyingRecipe.java:39`、`fabric/src/main/java/net/Pandarix/fabric/PlatformImpl.java:74`、`neoforge/src/main/java/net/Pandarix/neoforge/PlatformImpl.java:120`、`fabric/src/main/java/net/Pandarix/fabric/datagen/ModDataGenerators.java:19`。

## 原创玩法怎么验证，哪些仍未读？

建议做一次“分层修复”玩法试验：同一遗址上下层绑定不同掉落池，下层才有拼合所需的躯体；先验证同种头身可合成、异种不会混配，再验证断刷重进、空表、重载不重复出料。鉴定端另放两条同原料配方，让漏斗堵住其中一路，记录随机命中不兼容产物时是否清进度，分辨是预期规则还是玩家看不懂的停顿。这是测试提案，不是现有功能或运行结果；落点见 `common/src/main/resources/data/betterarcheology/worldgen/processor_list/susdirt_taiga.json:20`、`common/src/main/java/net/Pandarix/block/entity/ArcheologyTableBlockEntity.java:140`。

未读完：逐模板 NBT 的房间摆设、全量掉落权重与进度树、全部变体 UV 和第三方美术授权，Forge 旧发行物源码不在此快照；未执行上游代码或启动客户端，故未验证实地生成、多人同步及第三方模组组合。
