# Deeper and Darker / 幽匿深域

## 概览

本手册以 Minecraft Java 1.21.1 NeoForge `1.4.1` 源码快照为主，分支 `heads/neoforge-1.21`，提交 `a9b965615c16b9aa935b1a62fc5b2c6dbecb223c`。对照分支为 Fabric `1.3.3-plus-b`，提交 `0b46b30a162d827455c8f707d30afad4dcfbc35c`。两份归档的 `gradle.properties:7` 均声明 1.21.1。本地清单另有 Quilt 发行线索，未见独立源码快照或 26.4 项。源码快照与发行包是否逐文件一致尚未验证。

按本地索引归类，NeoForge 有 188 个代码文件、649 个模型、275 张纹理、18 项动画资源、642 项配方、384 项数据和 178 项标签。Fabric 对应为 171、559、210、10、598、354、145。玩法从 `content`、`world` 与事件入口追踪，渲染和资源从 `client` 和 datagen 交叉核对。文中行号均指归档去掉首层目录后的路径，除版本对照外均属 NeoForge 快照。

## 如何获得深渊之心并打开远古城市的门？

从深暗之域进远古城市，击杀监守者获取深渊之心。NeoForge 用全局战利品修改器给监守者与城中宝箱追加材料和模板。拿心右击强化深板岩框的内侧，程序从点击面相邻格找 X/Z 朝向的空框，内部宽高各可为 2–21 格。仅主世界和幽匿深域允许激活，成功后生存模式交出手中物品，框无效、已有门块或生成事件被取消都会失败。扩展入口优先挂接可取消事件。`src/main/java/com/kyanite/deeperdarker/datagen/data/loot/DDLootModifierProvider.java:23` `src/main/java/com/kyanite/deeperdarker/content/items/WardenHeartItem.java:24` `src/main/java/com/kyanite/deeperdarker/content/blocks/OthersidePortalBlock.java:97`

## 回程门如何定位和生成？

实体进入仍完整的门面后交给服务端传送逻辑。目标维度的世界边界先裁剪坐标，再于半径 128 的方形范围内查传送门 POI，优先最近者，同距按 Y 排序。没有可用门时尝试造框，保留进入门的相对位置、速度和朝向转换。目标维度缺失或造门失败可返回空。造门用配置宽高，返回矩形却写死 2×3，改配对逻辑时应对照实际框尺寸验证落点。`src/main/java/com/kyanite/deeperdarker/content/blocks/OthersidePortalBlock.java:121` `src/main/java/com/kyanite/deeperdarker/world/otherside/OthersideTeleporter.java:38` `src/main/java/com/kyanite/deeperdarker/world/otherside/OthersideTeleporter.java:181`

## 幽匿深域为何分成四个群系？

穿门后进入 Y=0–127 的封顶维度。生物群系源用温度与湿度控制四个群系的分布。深域有幽匿石柱与幽匿微光，回响森林长回响树，繁盛洞窟有池塘、苔藓、发亮根须和藤蔓，阴郁石柱群有阴郁板岩柱、煤铁矿及灵魂砂土。配置地物决定放什么，放置地物决定放在哪里，群系还分别提供刷怪表。地形默认幽匿石和幽匿黏液，上下有基岩规则。新增群系需同时接入气候参数、地表与地物，建议用固定种子抽样群系边界和既有区块接缝。`src/main/java/com/kyanite/deeperdarker/world/otherside/gen/OthersideGeneration.java:36` `src/main/java/com/kyanite/deeperdarker/world/otherside/OthersideBiomes.java:106`

## 如何找古庙，哪里有秘密战利品？

用监守者甲壳与指南针等材料合成古老指南针，带入深域后首次服务端物品更新查询附近结构。目标按维度和坐标存入物品组件，查不到也缓存空结果，后续移动不会刷新。古庙是拼图结构，结构集间距与间隔为 28／8。地下室、密室、储藏间、喷泉及顶层分别用战利品表，密室有盔甲模板和传输器线索。Gloomaze 注册在归档源码中被注释。扩展寻路可考虑手动重校准，并测试空目标和换维度。`src/main/java/com/kyanite/deeperdarker/content/items/AncientCompassItem.java:25` `src/main/java/com/kyanite/deeperdarker/world/structures/DDStructures.java:23` `src/main/java/com/kyanite/deeperdarker/world/structures/DDStructureSets.java:20` `src/main/java/com/kyanite/deeperdarker/datagen/data/loot/DDChestLoot.java:73`

## 凶兆为什么会改变古花瓶的风险？

带凶兆进入古庙结构部件，服务端把它替换为同等级的幽匿预兆，持续 18,000 tick。普通工具打破遗迹中的古花瓶时，该效果提高假瓶触发概率。和平难度、关闭生物生成规则、精准采集或安全瓶会跳过这一伏击分支。触发后生成水蛭或潜行者并取消普通破坏处理。玩家放置的瓶使用安全状态，可将其作为自制遗迹和天然遗迹的对照。`src/main/java/com/kyanite/deeperdarker/DeeperDarkerEvents.java:84` `src/main/java/com/kyanite/deeperdarker/DeeperDarkerEvents.java:179` `src/main/java/com/kyanite/deeperdarker/content/blocks/AncientVaseBlock.java:52`

## 琥珀、受感染幽匿和幽匿颚有什么区别？

化石琥珀的方块实体保存物品或水蛭，首次取样用坐标作随机种子，战利品表为空时回退为水蛭。普通开采当场掉物或出怪，精准采集把内容带到掉落方块。踩中受感染幽匿会把方块复原并触发尖啸匿蠕，普通挖掘则可放出水蛭。幽匿颚踩踏分支会避开潜行、创造玩家和幽匿怪物，另有实体进入伤害判定。扩展陷阱时可分别测试踩踏、碰撞、精准采集和搬运重放。`src/main/java/com/kyanite/deeperdarker/content/blocks/entity/CrystallizedAmberBlockEntity.java:33` `src/main/java/com/kyanite/deeperdarker/DeeperDarkerEvents.java:142` `src/main/java/com/kyanite/deeperdarker/content/blocks/InfestedSculkBlock.java:30` `src/main/java/com/kyanite/deeperdarker/content/blocks/SculkJawBlock.java:43`

## 碎裂者、潜行者和尖啸匿蠕如何进入战斗？

碎裂者和潜行者同时有近战 Goal 与振动响应，振动冷却、世界边界及幽匿生物标签会筛掉部分目标。潜行者可由假瓶触发出土，约 70 tick 后站立，另有环形攻击阶段。尖啸匿蠕由陷阱触发时进入出土姿势，计数超过 80 tick 后站立，站立 1200 tick 转挖掘，挖掘 83 tick 后收尾。客户端按同步姿势启停动画，匿蠕的阶段计数还写入实体存档。新增招式应独立验证预警、伤害窗口及玩家重进区块后的表现。`src/main/java/com/kyanite/deeperdarker/content/entities/Shattered.java:173` `src/main/java/com/kyanite/deeperdarker/content/entities/Stalker.java:116` `src/main/java/com/kyanite/deeperdarker/content/entities/ShriekWorm.java:79`

## 其他生物如何判定出场与目标？

繁盛洞窟的鮟鱇鱼受水中刷怪条件约束，追击 Goal 要求目标仍在水中。幽匿蜈蚣由深域群系刷怪表投放，使用地面近战与游荡 Goal。幽匿水蛭攻击回调先向玩家扣 4 点经验，再调用基础伤害逻辑，测试时应区分攻击尝试与实际伤害。繁盛洞窟还配置了 Sludge，深域也能刷幻翼，后者仅在该维度换贴图。阴郁罐怪三型已注册，阴郁石柱群的刷怪表没有加入它们。扩展时需分别核对实体注册、刷怪来源、刷怪位置和客户端表现。`src/main/java/com/kyanite/deeperdarker/content/entities/AnglerFish.java:85` `src/main/java/com/kyanite/deeperdarker/content/entities/SculkLeech.java:45` `src/main/java/com/kyanite/deeperdarker/content/DDEntities.java:18` `src/main/java/com/kyanite/deeperdarker/world/otherside/OthersideBiomes.java:136`

## 怎样驯服幽匿啃啮兽？

对未驯服个体使用微光凝胶，每次有 20% 服务端成功率，驯服后主人可命令坐下或跟随。受伤时可消耗带普通附魔组件的物品补满生命。已驯服且主人在 5 格内时，实体 tick 有机会掉附魔书，受配置上限约束，源码的繁殖 offspring 返回空。新增饲料可先测试所有权、坐下以及附魔组件分类，再核对掉书计数在区块卸载和重登时的行为。`src/main/java/com/kyanite/deeperdarker/content/entities/SculkSnapper.java:100` `src/main/java/com/kyanite/deeperdarker/content/entities/SculkSnapper.java:148` `src/main/java/com/kyanite/deeperdarker/content/entities/SculkSnapper.java:207`

## 如何收获凝胶并利用植被和地形？

多孔幽匿微光靠服务端随机 tick 把凝胶状态从 0 升到 6，满级剪出两份凝胶并清零，比较器直接读该状态。冰莲可剪下花朵，再用花朵恢复；无花状态可随掉落物携带。阴郁幽匿上方为空时施骨粉，调用阴郁植被的配置地物。间歇泉踩上后赋向上速度，经验球例外。凝胶块可以粘且排斥蜂蜜块、黏液块。扩展农场可用比较器检测成熟，并校验缺失配置地物及无随机刻时的表现。`src/main/java/com/kyanite/deeperdarker/content/blocks/PorousSculkGleamBlock.java:39` `src/main/java/com/kyanite/deeperdarker/content/blocks/vegetation/IceLilyBlock.java:53` `src/main/java/com/kyanite/deeperdarker/content/blocks/GloomySculkBlock.java:34` `src/main/java/com/kyanite/deeperdarker/content/blocks/GeyserBlock.java:29`

## 装备、药水与振动如何配合？

用对应模板、旧装备与共鸣板或强化回响碎片锻造两系装备。每件共鸣护甲在 NeoForge 伤害事件中减去事件当时伤害的四分之一，并另扣耐久，绕过盔甲的伤害跳过该逻辑。监守者头盔移除失明和黑暗。粗制药水加微光凝胶出发光，加灵魂水晶出幽匿亲和，隐身药水加灵魂尘也可做亲和，红石可延长。亲和阻断振动监听，胸甲和靴子只过滤各自标签对应的振动事件。扩展消音时可按装备槽和事件类型分别测监听。`src/main/java/com/kyanite/deeperdarker/datagen/data/DDRecipeProvider.java:369` `src/main/java/com/kyanite/deeperdarker/DeeperDarkerEvents.java:206` `src/main/java/com/kyanite/deeperdarker/content/items/WardenArmorItem.java:37` `src/main/java/com/kyanite/deeperdarker/DeeperDarkerEvents.java:72` `src/main/java/com/kyanite/deeperdarker/mixin/VibrationListenerMixin.java:20`

## 铿锵法杖如何蓄力，附魔改变什么？

按住使用再松开，蓄力时间决定音波伤害和距离，Volume 增伤、Reverberation 增距。射线按步长扫描，遮挡方块截停，最远 80 格，远处衰减。发射扣耐久并进 20 tick 冷却，`CUSTOM_DATA` 的 `charged` 字段在蓄满 128 tick 后提供光效。催化附魔用独立的攻击后实体效果，在符合掉经验条件的击杀处扩散幽匿。改造法杖时可测试短按、负坐标、同实体跨多个采样盒和墙角遮挡。`src/main/java/com/kyanite/deeperdarker/content/items/SonorousStaffItem.java:40` `src/main/java/com/kyanite/deeperdarker/content/items/SonorousStaffItem.java:89` `src/main/java/com/kyanite/deeperdarker/content/misc/CatalyzeEnvironment.java:26`

## 灵魂鞘翅如何推进？

普通鞘翅和幽匿材料合成，损坏后可用灵魂水晶修。滑翔时按默认 B，服务端收到包后再次检查滑翔、胸位装备和冷却，再生成烟花火箭并记玩家物品冷却。默认 600 tick，配置 `-1` 关闭推进。客户端另有损坏外观与装备提示链路。新增推进方式可复用服务端校验，并测冷却期间、卸下装备和落地时的请求。`src/main/java/com/kyanite/deeperdarker/client/Keybinds.java:8` `src/main/java/com/kyanite/deeperdarker/network/SoulElytraBoostPacket.java:34` `src/main/java/com/kyanite/deeperdarker/DeeperDarkerConfig.java:21`

## 幽匿传输器能远程操作哪些方块？

右击允许列表内的箱子、熔炉、工作站等绑定，空中使用或按默认 V 调用链接，潜行用来重绑或解除。物品组件保存 `GlobalPos` 与方块描述 ID，服务端按目标维度取方块并开启菜单或调用空手交互。关闭菜单清玩家附件中的临时标记，菜单存续还检查链接物品与目标块。目标不再符合标签会失败并清链接，维度缺失时该路径没有显式空值保护。染色配方转写同一物品堆并保留组件。扩展名单前可测试容器权限、目标替换、跨维度和断开时的菜单回收。`src/main/java/com/kyanite/deeperdarker/content/items/SculkTransmitterItem.java:68` `src/main/java/com/kyanite/deeperdarker/content/items/SculkTransmitterItem.java:161` `src/main/java/com/kyanite/deeperdarker/content/recipes/SculkTransmitterColoring.java:41` `src/generated/resources/data/deeperdarker/tags/block/transmittable.json:2`

## 阴郁罐、古画、木材和船能怎样使用？

阴郁罐用四枚允许的陶片在 3×3 十字槽合成，右击可添入同一种且组件相同的物品，满堆后拒收。方块实体保存装饰与单物品栏，物品态用陶罐装饰和容器组件，比较器读取库存。古画注册七种尺寸变体，掉落和拾取由绘画标签控制。回响与繁盛木材提供建筑件及有箱、无箱船，放船遇碰撞会失败，船的木材类型保存为 `Type`。追加材料时可测罐身四面、存档往返和船只卸载重载。`src/main/java/com/kyanite/deeperdarker/content/recipes/GloomslatePotRecipe.java:24` `src/main/java/com/kyanite/deeperdarker/content/blocks/entity/GloomslatePotBlockEntity.java:97` `src/main/java/com/kyanite/deeperdarker/content/AncientPaintings.java:18` `src/main/java/com/kyanite/deeperdarker/content/items/DDBoatItem.java:57`

## 视听资源如何对应到状态？

门面 PNG 为 16×512，按默认正方形帧切成 32 张 16×16，元数据只声明 `animation`，非透明像素常见深青蓝 `#00384D`、`#004363`。HUD 按玩家附件里的前后帧强度插值，进出维度另有加载界面。水蛭纹理为 32×32，常见 `#0D1217`、`#111B21`，以 `#009295` 点亮。模型用 3×3×3 头盒的 `(0,0)` UV 起点，身体下面接尾部骨骼，鳍与触须用零厚度面。每帧先重置姿势，再以步态驱动 0.66667 秒循环。匿蠕出土 4 秒、下潜 4.125 秒，由实体姿势切换。门的低鸣与环境声分开定义。二创可用自己的贴图验证动画帧、UV 和音效触发一致性。`src/main/resources/assets/deeperdarker/textures/block/otherside_portal.png.mcmeta:2` `src/main/java/com/kyanite/deeperdarker/client/OthersidePortalOverlay.java:24` `src/main/java/com/kyanite/deeperdarker/client/model/SculkLeechModel.java:26` `src/main/java/com/kyanite/deeperdarker/content/entities/animations/SculkLeechAnimation.java:9` `src/main/java/com/kyanite/deeperdarker/content/entities/animations/ShriekWormAnimation.java:235` `src/generated/resources/assets/deeperdarker/sounds.json:2`

## 新内容怎样接到注册、数据生成和进度？

创造栏内容由单独的构建回调填写。入口把方块、物品、实体、数据组件、配方序列器、地物和 POI 等接到模组总线，另外登记属性、刷怪位置及网络载荷方向。数据生成分客户端资源与服务端数据，配方、标签、掉落和进度输出可直接从手册对应的业务入口回溯。进度覆盖深暗之域、远古城市、击杀监守者、入深域、访古庙、四群系、装备和生物挑战。加内容时同时检查创造栏、配方解锁和自然获取，缺一项都可能只在指令中可见。`src/main/java/com/kyanite/deeperdarker/DeeperDarker.java:57` `src/main/java/com/kyanite/deeperdarker/DeeperDarker.java:94` `src/main/java/com/kyanite/deeperdarker/util/DDCreativeTab.java:16` `src/main/java/com/kyanite/deeperdarker/datagen/data/DDAdvancements.java:37`

## Fabric 和 NeoForge 的附属兼容有哪些边界？

Fabric 用 CustomPortalApi 注册强化深板岩框，设定 8×4 并挂自定义框检测，战利品走 Fabric 修改事件。它还检测 Show Me Your Skin，为头盔角和鞘翅读取透明度与附魔光效。其传输标签列举 Iron Chests 和 Tom’s Storage 的可选 ID。NeoForge 则有自有门形检测、POI 和 JEI 插件，JEI 用展示配方说明染色及罐的基本做法，实际物品组件由配方序列器生成。EMI 在版本属性表有声明，联动行为待核查。移植时可先测门框尺度、未安装附属时的标签加载和浏览器显示。`src/main/java/com/kyanite/deeperdarker/DeeperDarker.java:64`（Fabric） `src/main/java/com/kyanite/deeperdarker/compat/ShowMeYourSkinCompat.java:41`（Fabric） `src/main/generated/data/deeperdarker/tags/block/transmittable.json:40`（Fabric） `src/main/java/com/kyanite/deeperdarker/plugins/JEIPlugin.java:26` `gradle.properties:15`

## 原创玩法试验与剩余核查

可用原创资源做一座「回声观测站」：以凝胶成熟信号开启补给罐，玩家穿过会响应振动的走廊后，才得到下一段路的线索。测试用同一种子互换群系入口，检查骨粉、随机刻、停止刷怪、精准采集和拾取带组件的容器。多人场景重点测两人不同装备的振动反馈，以及远端容器被替换后菜单能否正常关闭。候选目标是让视听提示先于风险，实测用预警到动作的 tick 数与重登后状态作判据。`src/main/java/com/kyanite/deeperdarker/content/blocks/PorousSculkGleamBlock.java:66` `src/main/java/com/kyanite/deeperdarker/mixin/ContainerMenuMixin.java:15`

未逐项精读拼图 NBT、全量配方和掉落概率、各实体完整关键帧、所有模型 UV 和音频文件、啃啮兽掉书计数存档及 Fabric 客户端链路。Quilt 只有发行线索，未核对实物包。归档仅供静态阅读，未做游戏内验收，也未逐项审查美术与第三方资产授权。
