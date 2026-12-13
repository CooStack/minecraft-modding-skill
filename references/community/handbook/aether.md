# The Aether / 天境

主线是 Minecraft Java 1.21.1、Fabric `heads/1.21.1-develop-fabric`，固定提交 `0febf5a1e95c880372e1101f9fad28f0c185e898`；清单列出的发布版是 `1.21.1-1.5.11-fabric`，不把开发提交当作发布包。NeoForge 单独对照 `1.21.1-1.5.10-neoforge` / `04875348b64822eb5c5dcd344cbc9dddfb39e06f`；清单无本项目 26.4 条目。Fabric SQLite 索引有 826 个代码文件，主要分布于客户端（167）、物品（105）、Mixin（89）、实体（71）、世界（70）和方块（63）；另有 965 张纹理、819 个模型、718 个配方、341 个标签和 11 个动画类资源。以下是按源码、生成数据和像素样本核实的玩法手册，行号均以归档解包后去掉首层目录为准；除明确注明的对照处外，一律指 Fabric。仅静态核对；代码与美术授权分开，不将归档贴图视作可自由移植素材。

## 用什么搭门，怎样回到主世界？

用萤石搭竖框，往框内放水；检测可接受的内部宽 2–21、高 3–21。邻块更新走水检测；不要以为手持任意物品右击能开门，另一路受激活物品标签约束，而出厂生成标签为空。传送基于实体进门、配置的目标维度和边界内坐标，找门失败再尝试造门，目标维度不存在时不跳转。整合包改框材宜改标签，并验证两轴、残框和缺失返程维度。`src/generated/resources/data/aether/tags/block/aether_portal_blocks.json:3` `src/main/java/com/aetherteam/aether/block/portal/AetherPortalShape.java:149` `src/main/java/com/aetherteam/aether/event/hooks/DimensionHooks.java:172` `src/main/java/com/aetherteam/aether/block/portal/AetherPortalBlock.java:75`

## 掉出岛底不一定等于死亡

服务端在实体 tick 尾部识别越过最低建造高度的非乘客：包括玩家、符合条件的坐骑、玩家弹射物及附有玩家归属的掉落物；不是所有物种与物品都一起回去。传送保留水平坐标和速度，在返程世界上限附近重新出现，已有下落速度仍需处理；配置可禁用此机制。建议测试骑乘栈与玩家主动丢弃的物品，不只测裸身跳岛。`src/main/java/com/aetherteam/aether/mixin/mixins/common/EntityMixin.java:35`

## 空岛地形、晶树小岛和群系如何生成？

探索时遇到的主岛由天境专属群系源、`skylands` 噪声与表面规则组合生成，默认基岩材是 Holystone（带双倍掉落状态属性），关闭含水层。晶树小岛则是独立 Feature：先尝试栽树，成功才补三层草土与石底，写方块前限制世界生成区越界，能读取表面规则时再取当地表材。新小岛宜以独立放置特征接入，并测树失败与区块接缝。`src/main/java/com/aetherteam/aether/data/resources/registries/AetherDimensions.java:51` `src/generated/resources/data/aether/worldgen/noise_settings/skylands.json:2` `src/main/java/com/aetherteam/aether/world/feature/CrystalIslandFeature.java:44`

## 跳云、滑地与木桶不是普通装饰

踏入蓝云给实体向上速度 2 并清零摔落距离；潜行或由玩家控制的载具走普通云行为，声音和飞溅在客户端表现。Quicksoil 的滑动来自摩擦系数覆写。天空木桶先检查玩家交互权限，再由方块或流体标签决定是否可舀，失败不应换桶；新流体应扩展标签并分别测倒出、舀取和权限拒绝。`src/main/java/com/aetherteam/aether/block/natural/BlueAercloudBlock.java:37` `src/main/java/com/aetherteam/aether/block/natural/QuicksoilBlock.java:19` `src/main/java/com/aetherteam/aether/item/miscellaneous/bucket/SkyrootBucketItem.java:65`

## 为什么有的物品放不下，有的会变成另一种方块？

在天境放置物品、触发邻块更新，或以 Ambrosium 碎片、Swet 球作用于方块，会进入不同配方路径；禁用、转换、冰石冻结和饰品冻结并不共用同一个输入判定。规则由当前世界的配方管理器提供，未匹配不应当作全维度禁止。扩展示例：给限定群系添加转换配方，分别测放置前拦截、已有方块的邻接更新和发射器交互。`src/main/java/com/aetherteam/aether/event/hooks/RecipeHooks.java:92` `src/main/java/com/aetherteam/aether/event/listeners/RecipeListener.java:54` `src/main/java/com/aetherteam/aether/Aether.java:583`

## 第一套工具怎么选，额外掉落从哪里来？

采集时区分挖掘速度惩罚、Holystone 工具能力与 Skyroot 武器掉落翻倍；它们分别走破坏速度、破坏后能力与掉落修饰器，不是把财富附魔等级统一加倍。武器翻倍还检查完整攻击强度、实体与物品排除标签。扩展生态掉落优先设标签或战利品条件，测试满蓄力和连点，以及钥匙等排除物不会重复。`src/main/java/com/aetherteam/aether/event/listeners/abilities/ToolAbilityListener.java:48` `src/main/java/com/aetherteam/aether/loot/modifiers/DoubleDropsModifier.java:33`

## 祭坛、冷冻器和漏斗怎样配合？

把材料和燃料放进对应机器：祭坛附魔或修理，冷冻器执行冻结。服务端方块实体按输入查配方，确认产出可放才点火推进；槽位和燃烧进度属于机器而不是界面。燃料是三张按物品注册并同步燃烧时长的数据映射（第三张给孵化器），非万能原版燃料。增加燃料宜改数据映射，验证残留容器、满输出和空燃料。`src/main/java/com/aetherteam/aether/blockentity/AbstractAetherFurnaceBlockEntity.java:36` `src/main/java/com/aetherteam/aether/data/resources/registries/AetherDataMaps.java:11`

## 怎样孵化、喂养和骑乘恐鸟？

把蛋和对应燃料放进孵化器，服务端按配方在机器上方生成实体，写入可选实体标签并继承蛋的自定义名称；断火时进度可每 tick 衰减 2，切勿假定刷不出实体必返还蛋。人工育成的幼鸟饥饿时才能用标签食物投喂，第三次长大；自然法杖切换坐下，潜行使用切换跟随。骑乘空跳由实体剩余次数和冷却约束。新鸟型从同步的 `MoaType` 数据定义蛋、速度、跳数和贴图，测命名蛋、重登与落地补跳。`src/main/java/com/aetherteam/aether/blockentity/IncubatorBlockEntity.java:198` `src/main/java/com/aetherteam/aether/entity/passive/Moa.java:360` `src/main/java/com/aetherteam/aether/entity/passive/Moa.java:804` `src/main/java/com/aetherteam/aether/api/registers/MoaType.java:10`

## 饰品如何进槽，套装为什么没生效？

背包可切到天境饰品界面；手套、戒指、吊坠、披风、盾和杂项的合法性来自 Accessories 槽谓词和物品标签，不是 UI 图标决定。启用原版式 Accessories 界面选项后会走另一套槽数据包；整套能力还可能受“要求手套”配置拦截。扩展饰品先定实体适用范围与槽标签，再测换装、快捷移动、卸下效果和配置切换。`src/main/java/com/aetherteam/aether/inventory/AetherAccessorySlots.java:39` `src/main/java/com/aetherteam/aether/Aether.java:464` `src/main/java/com/aetherteam/aether/AetherConfig.java:97`

## 三种地牢如何落地，战斗时为何封门？

青铜按岛体高度找起点，条件不满足可以放弃；白银和黄金有各自的地形阈值、模板拼装与后处理，黄金另带主体及附属岛。首领借房间跟踪器改变房间方块以开关通道，死亡、退出与重置不是同一个状态转换。扩展时保持生成布局、房间边界和战斗开关分离；验证双人进出、区块重载和生成失败，不以同一个 Boss 房模板替三类结构。`src/main/java/com/aetherteam/aether/world/structure/BronzeDungeonStructure.java:51` `src/main/java/com/aetherteam/aether/world/structure/SilverDungeonStructure.java:64` `src/main/java/com/aetherteam/aether/world/structure/GoldDungeonStructure.java:69` `src/main/java/com/aetherteam/aether/entity/AetherBossMob.java:31`

## 青铜：拿镐打滑行者

用主手符合镐标签的工具对付 Slider，避开直线冲撞；武器类别判断在伤害流程，不应拿任意高攻击武器替代。服务端实体管理攻击状态、仇恨、房间与首领条；击杀时按房间引用授进度并拆除封锁，战利品表另发青铜钥匙。扩展可加镐标签兼容，测攻击手持切换、脱战和第二名玩家进房。`src/main/java/com/aetherteam/aether/entity/monster/dungeon/boss/Slider.java:206` `src/main/java/com/aetherteam/aether/entity/monster/dungeon/boss/Slider.java:259` `src/generated/resources/data/aether/loot_table/entities/slider.json:16`

## 白银：交十枚胜利勋章挑战女武神女王

从普通女武神战利品取得勋章，右击女王选挑战；服务端处理对话选择，和平难度或不足十枚会拒绝，接受才扣十枚并备战。女王战斗使用雷晶等手段，死后解锁范围不是只限首领房，并由战利品表生成白银钥匙。自定义挑战条件宜保留服务端校验，并测试 9/10 枚、分栈扣除及两人同时请求。`src/main/java/com/aetherteam/aether/entity/monster/dungeon/boss/ValkyrieQueen.java:319` `src/main/java/com/aetherteam/aether/entity/monster/dungeon/boss/ValkyrieQueen.java:474` `src/generated/resources/data/aether/loot_table/entities/valkyrie_queen.json:16`

## 黄金：把冰晶打回太阳精灵

进房对话推进至开战，和平难度、房间位置和对话冷却均可能阻止。发射目标设定间隔 50 tick、第五发为冰晶；用攻击把冰晶按视线水平方向返击，未击打时可反弹，被击后撞墙会消失，普通武器直击不是这条伤害路径。实体和世界分别负责战斗与永昼；胜利打开房间并解除永昼，金钥匙由战利品表产出。扩展可测试反弹后返击、非活体来源和跨房间冰晶。`src/main/java/com/aetherteam/aether/entity/monster/dungeon/boss/SunSpirit.java:271` `src/main/java/com/aetherteam/aether/entity/monster/dungeon/boss/SunSpirit.java:918` `src/main/java/com/aetherteam/aether/entity/projectile/crystal/IceCrystal.java:58` `src/generated/resources/data/aether/loot_table/entities/sun_spirit.json:16`

## 钥匙、藏宝箱、伪装箱与陷阱怎样区分？

拿相应钥匙右击锁箱；判断的是物品栈 `DungeonKind` 与方块实体的类型 ID 是否一致，成功才解锁并消耗非创造玩家的钥匙；房门解封不等于锁箱解锁。箱内物品、类型和锁状态属于方块实体；拟态箱、陷阱和展示伪装另走独立逻辑。扩展新地牢时配对组件、生成的箱型和 loot table，并对两种加载器分别验证自动提取不会绕过锁。`src/main/java/com/aetherteam/aether/block/dungeon/TreasureChestBlock.java:131` `src/main/java/com/aetherteam/aether/blockentity/TreasureChestBlockEntity.java:274` `src/main/java/com/aetherteam/aether/integration/jade/AetherJadePlugin.java:36`

## 永昼、睡眠和日晷有什么关系？

天境时间附件保存日时、永昼与等待同步标志。永昼时 tick 把时间推向周期四分之一；击败太阳精灵后清除标志，再按配置推进或同步。右击太阳祭坛的开窗分支检查永昼、维度和可选白名单，更新包另作服务端检查并广播时间。扩展调时界面不要只依赖开窗条件；应独立验证输入范围、交互对象、白名单和两世界时间比例。`src/main/java/com/aetherteam/aether/attachment/AetherTimeAttachment.java:40` `src/main/java/com/aetherteam/aether/entity/monster/dungeon/boss/SunSpirit.java:391` `src/main/java/com/aetherteam/aether/block/utility/SunAltarBlock.java:54` `src/main/java/com/aetherteam/aether/network/packet/serverbound/SunAltarUpdatePacket.java:35`

## 生命碎片、首次入境和图鉴状态存在哪？

非创造玩家用生命碎片，由服务端消费并同步使用次数，达到配置上限会提示且不消耗。玩家附件还用 Codec 保存首次门户/出生资格、生命与对话状态；登录、死亡克隆和换维度各有监听。图鉴把物品放入临时栏按译文键找说明；关窗时服务端退回或掉落，不应把客户端的“有条目”标志当资产所有权。扩展测试死亡、断线和满背包关窗。`src/main/java/com/aetherteam/aether/item/miscellaneous/LifeShardItem.java:28` `src/main/java/com/aetherteam/aether/attachment/AetherPlayerAttachment.java:145` `src/main/java/com/aetherteam/aether/event/listeners/capability/AetherPlayerListener.java:71` `src/main/java/com/aetherteam/aether/inventory/menu/LoreBookMenu.java:84`

## 门面、恐鸟与天境天空怎样绘制和动起来？

门方块状态按轴选择两套模型；主 PNG `src/main/resources/assets/aether/textures/block/miscellaneous/aether_portal.png` 实测 16×512、半透明亮蓝主色 RGB `#2D60F4`，按 16×16 切成 32 帧，每帧 2 tick，64 tick 循环。蓝恐鸟主 PNG `src/main/resources/assets/aether/textures/entity/mobs/moa/blue_moa.png` 为 128×64，常见不透明灰蓝 `#89A8CC`；Java 模型躯干 6×8×5 从 UV (0,0) 起，两翼 1×8×4 从 (40,0)/(30,0) 起。摆腿取步幅余弦，离地改变翼轴，用前后 tick 插值再对翼相位取正弦；不是外部关键帧控制器。渲染器再叠发光、帽和鞍；天空与云由维度客户端渲染入口接管。替换时先对 UV、透明边和两轴切换，验证坐下、离地与白天渐变。`src/generated/resources/assets/aether/blockstates/aether_portal.json:3` `src/main/resources/assets/aether/textures/block/miscellaneous/aether_portal.png.mcmeta:3` `src/main/java/com/aetherteam/aether/client/renderer/entity/model/BipedBirdModel.java:41` `src/main/java/com/aetherteam/aether/client/renderer/entity/model/BipedBirdModel.java:85` `src/main/java/com/aetherteam/aether/client/renderer/level/AetherRenderEffects.java:13`

## 配方查询、顶端提示、皮肤与整合包怎么接？

JEI 注册机器与禁放／转换等配方类别，REI 还注册服务端显示序列化；这些展示读取游戏数据，不替代配方判定。Jade 为生存模式遮住陷阱信息，拟态箱在装有 Lootr 时可伪装成其箱；创造和旁观不套用伪装。登录刷新外观权益并通知客户端登记恐鸟皮肤，服务器权益另有 SavedData；客户端预览不能替代权益。Immersive Portals 有内置服务端数据包，原生水门路径据兼容开关分流。扩展宜按可选依赖注册，分别验证无依赖、单一查看器、组合安装。`src/main/java/com/aetherteam/aether/integration/jei/AetherJEIPlugin.java:44` `src/main/java/com/aetherteam/aether/integration/rei/AetherREIServerPlugin.java:39` `src/main/java/com/aetherteam/aether/integration/jade/AetherJadePlugin.java:29` `src/main/java/com/aetherteam/aether/event/listeners/PerkListener.java:23` `src/main/java/com/aetherteam/aether/perk/data/PerkSavedData.java:131` `src/main/java/com/aetherteam/aether/Aether.java:430`

## 两种加载器哪些实现不能混抄？

Fabric 元数据分出通用、客户端、数据生成与查看器入口；通用入口批量注册内容，另接事件、同步、数据映射和侧向存储。换到 NeoForge 时，同名主类把注册交给事件总线，自动化接物品/流体 capability；旁观太阳精灵的 shader 与进出维度过场在 NeoForge 客户端接线，Fabric 对应行被注释。扩展时以数据格式和观察到的行为为对照，两个加载器分开验证专服初始化、客户端显示、权限与自动化，不据同名类认定可互换。Fabric：`src/main/resources/fabric.mod.json:23` `src/main/java/com/aetherteam/aether/Aether.java:133` `src/main/java/com/aetherteam/aether/Aether.java:256` `src/main/java/com/aetherteam/aether/client/AetherClient.java:48`；NeoForge：`src/main/java/com/aetherteam/aether/Aether.java:174` `src/main/java/com/aetherteam/aether/Aether.java:270` `src/main/java/com/aetherteam/aether/client/AetherClient.java:133`。

## 原创玩法测试与还没读完的部分

可做一条“运蛋过云岛”路线：玩家用蓝云越峡，带命名蛋穿门，回岛孵化并挑战白银房。建议断言潜行不弹、重登不重复孵化、额外玩家进入不重复扣勋章、错钥匙不解锁；这些是测试设计，不是实测结果。未逐读全部普通怪物 AI、菜单主题/音乐、附属模组源码、结构 NBT、全部配方/进度/动画与旧版资源包；NeoForge 仅比对入口与代表实现，无 26.4 归档，也未跑客户端。`src/main/java/com/aetherteam/aether/block/natural/BlueAercloudBlock.java:37` `src/main/java/com/aetherteam/aether/blockentity/IncubatorBlockEntity.java:210`
