# YUNG’s Better Dungeons（YUNG 的更好地牢）

概览：走进新生成的区块，可以探索主世界的小地牢、骷髅地牢、僵尸地牢和蜘蛛洞穴；另有默认关闭的下界小地牢。本文以 Minecraft **1.21.1** `heads/1.21.1` 提交 `6333a5fc695ba001a905a376229ae10a01562dba` 为准，清单对应 Fabric、Forge、NeoForge 5.1.4，未收录本项目的 26.4 快照，不外推兼容性。统计只取多项目归档中的 `YUNGs-Better-Dungeons` 子项目：79 个 Java 文件（Common 49、Fabric 12、Forge/NeoForge 各 9），分布在入口、配置、模块、服务、Mixin、结构及处理器包；数据含 227 个结构 NBT、55 个 worldgen JSON、8 份战利品表、8 个标签、7 项进度及两个加载器的生物群系修改器。客户端资源另有八种语言与四张 PNG。下文路径均去掉归档最外层。

## 三种加载器如何启动同一套地牢？

安装对应加载器的模组和 YUNG’s API；Fabric 还声明依赖 Fabric API 与 Cloth Config，并为 Mod Menu 提供配置界面入口。公用初始化通过 YUNG’s API 扫描模块注解，再由 Java ServiceLoader 分派加载器初始化。归档注册两种自定义结构类型（蜘蛛、下界小地牢）、四种蜘蛛部件和多组结构处理器；其余三类直接引用 API 的拼图类型。新增 JSON 前先核对 `type` 对应的注册项及 Codec，避免资源存在却无法解码。见 `YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/BetterDungeonsCommon.java:17`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/module/StructureTypeModule.java:9`、`YUNGs-Better-Dungeons/Fabric/src/main/resources/fabric.mod.json:20`。

## 怎样找地牢，怎样调整密度和生物群系？

有权限时用 `/locate structure betterdungeons:<结构 ID>`；也有 `#betterdungeons:better_dungeons` 聚合标签。分布由各自的 `structure_set` 随机铺展控制，按小地牢、骷髅、僵尸、蜘蛛、下界依次为 spacing/separation：10/6、46/23、48/24、44/22、16/10，单位为区块，非实际固定距离。候选还须符合结构的群系标签与放置限制；改包时用标签扩域、结构集改密度，优先拿未生成区块验证，不能据间距保证某次定位成功。见 `YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/tags/worldgen/structure/better_dungeons.json:3`、`YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/worldgen/structure_set/small_dungeons.json:8`。

## 原版刷怪房会保留吗？

Fabric 默认在生物群系修改的移除阶段去掉原版 `monster_room` 和 `monster_room_deep`，以群系是否含对应特征分开判断，初始化读取 `removeVanillaDungeons`；配置保存回调不是重新注册这一阶段。Forge、NeoForge 走各自 `remove_features` JSON，以小地牢群系标签限定 `underground_structures`，不是同一个开关。要同时保留两套玩法，Fabric 可改配置并重启复核；另两端应按各自的数据覆盖规则处理，不会删掉旧区块里的笼子。见 `YUNGs-Better-Dungeons/Fabric/src/main/java/com/yungnickyoung/minecraft/betterdungeons/module/VanillaRemovalModuleFabric.java:16`、`YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/forge/biome_modifier/vanilla_dungeon_removal.json:2`、`YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/neoforge/biome_modifier/vanilla_dungeon_removal.json:2`。

## 主世界小地牢如何选房型与刷怪？

洞穴里找到便可探索，拼图锚点高度从 −50 至 50 抽样。起始池搭配六种标称外壳和三套处理器；每种尺寸的骷髅、蜘蛛、僵尸入口权重为 1:1:2，确定的怪种由处理器写入笼子 NBT，不是三种怪同时出现，也不是自然刷怪覆盖。想添加稀有房型，应成套绑定结构锚点、模板池、处理器列表和笼子标记；权重不等于地形条件下最终找到的频率。见 `YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/worldgen/template_pool/small_dungeon.json:8`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/processor/MobSpawnerProcessor.java:56`。

## 小地牢的宝箱、旗帜、矿物和吊饰怎样变化？

放置模板时先尝试保留配置下限内的已有宝箱候选，额外候选有 20% 机会且受上限约束；默认下限 1、上限 2，不会凭空补箱。墙旗每候选 10%，保留墙面朝向并拷贝怪种图案 NBT，默认最多 2。这些计数是模板放置入口新建的线程局部状态，不是整座地牢的永久计数；弱引用失效时读值回落到零。无牢固顶面的吊链道具可变空气；矿物标记可用配置移除，天花板另有流体判断。做附加房时应把必拿奖励和候选装饰分开，验证跨模板、跨区块及重复放置。见 `YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/processor/small_dungeon/SmallDungeonChestProcessor.java:36`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/processor/small_dungeon/SmallDungeonBannerProcessor.java:105`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/mixin/DungeonContextMixin.java:20`。

## 骷髅地牢：深层砖石迷宫为什么会破损？

前往深层探索，起点在 −50 至 −30；刚性砖石外壳接入拼图，拼图深度参数 20、离中心最多 80 格。结构部件边界中有骷髅自然刷怪覆盖，另有独立骷髅笼。黄色玻璃和海晶石砖半砖作破损处理标记，放到原本是空气的位置会走特殊分支；蓝玻璃触发向下补支撑，世界生成时限制在当前处理区块。给新廊道沿用标记时要分测实心岩层和空洞，不要把模板彩色玻璃当最终装饰。见 `YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/worldgen/structure/skeleton_dungeon.json:7`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/processor/skeleton_dungeon/RuinedStoneBrickProcessor.java:44`。

## 僵尸地牢：地表阶梯一定通向地面吗？

起始池使用 `zombie_start`，锚点高度 50–51，不等于地表高度。主阶梯处理器识别诡异木楼梯标记，按朝向测地表、开凿通路并补墙；地表不高于起点或达到长度上限所对应的位置会放弃这条向上路径，默认上限为 20。地图设计时可做“可达地表”和“只能从地下接近”两类入口，以高台、洼地和水边对照，不能把玩家引导只绑在地表口。见 `YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/worldgen/structure/zombie_dungeon.json:8`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/processor/zombie_dungeon/ZombieMainStairsProcessor.java:55`。

## 僵尸地牢：墓穴里只有僵尸吗？

进入墓区时要区分部件内的僵尸自然刷怪规则、写入僵尸的通用房间笼，以及把黑色玻璃标记变成持铁剑骷髅笼的墓碑处理器。壁龛和楼梯能退化成苔石、台阶或缺口，花盆也在模板放置时抽样；这些都不是随游玩时间腐烂。改造时可将墓碑陷阱与可见墓碑战利品分别试验，并检查台阶朝向在旋转后仍正确。见 `YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/processor/zombie_dungeon/ZombieTombstoneSpawnerProcessor.java:41`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/processor/zombie_dungeon/ZombieDungeonCubbyProcessor.java:43`。

## 蜘蛛洞穴为什么不用拼图池？

从区块中点、高度 70–71 建大隧道开头，先用代码建部件树，尚不放方块；大隧道末端生成巢室并分小隧道，根部可续大隧道。部件计算位置、偏航和包围盒，状态随部件 NBT 序列化，后续 `postProcess` 才按区块挖空气、补圆石并布网，不是遍历 NBT 房间。自行扩分支时须同步保存轨迹及重算包围盒，否则跨区块挖掘或重载后的形状可能不完整。见 `YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/structure/spider_dungeon/SpiderDungeonStructure.java:32`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/structure/spider_dungeon/piece/SpiderDungeonBigTunnelPiece.java:165`。

## 蜘蛛卵房是奖励还是陷阱？

看到白羊毛卵和蛛网可尝试接近中心：卵房先放半径 2 的随机羊毛团，再保证中心六面有羊毛，抽样分支 60% 放专用战利品箱，否则尝试安置蜘蛛笼。笼子受当前包围盒限制，若未拿到刷怪笼方块实体则写警告。普通蜘蛛和洞穴蜘蛛还可通过整座结构的部件刷怪覆盖出现，并非都来自卵。扩展时可用颜色或蛛网密度暗示风险，再按固定种子验证中心不因相邻区块剪裁丢失。见 `YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/structure/spider_dungeon/piece/SpiderDungeonEggRoomPiece.java:197`、`YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/worldgen/structure/spider_dungeon.json:15`。

## 下界小地牢怎样启用，如何避开原版结构？

开启下界小地牢配置后探索新的下界区块；关闭时自定义结构跳过生成点，对精确结构 ID 的 `/locate` 会额外报未启用，标签搜索不走该特判。默认起始高度 35–100，仍交由 YUNG’s API 拼图装配；结构集对 `minecraft:nether_complexes` 设置 6 区块排斥区，另用 API 标签指定抑制玄武岩柱与玄武岩三角洲的 delta 特征。改地狱群系包时要保留标签与排斥依赖，别把排斥误当对一切第三方结构的碰撞保护。见 `YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/structure/SmallNetherDungeonStructure.java:97`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/mixin/LocateSmallNetherDungeonCommandMixin.java:27`、`YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/worldgen/structure_set/small_nether_dungeons.json:12`。

## 下界房的岩浆、旗帜和掉落能单独调吗？

起始池把骷髅、凋灵骷髅、僵尸猪灵、烈焰人各自的处理器配给多种外壳；橙羊毛触发岩浆装饰，入口台阶与下沉支撑另有处理器。凋灵骷髅生成数据带装备及盔甲掉落概率；关掉头颅或烈焰棒对应开关，会为这些笼子生成的对应怪写 `DeathLootTable=minecraft:empty`，并非全局禁用该怪掉落，也不只删除一个掉落项。橙羊毛、台阶等带跨区块判断，设计变体时应让危险地形不依赖单个边界标记。见 `YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/worldgen/template_pool/small_nether_dungeon.json:8`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/processor/small_nether_dungeon/SmallNetherDungeonMobSpawner.java:84`。

## 奖励、进度和装饰由哪层负责？

开箱才是取奖励；战利品表分别为小地牢 loot piles、骷髅普通/中央、僵尸普通/特殊/墓碑、蜘蛛卵房、下界普通。进入有效结构范围即可满足该地牢的位置进度，不要求打怪或开箱；总进度要求四个主世界条件，下界单列。头颅、灵魂砂/土和灯的配置影响相应处理器，不等于全局禁用方块；海泡菜标记还能转换成已点燃或未点燃的蜡烛。做整合包时用同名数据表调奖励，额外设开箱或击杀条件则属于另一个进度目标。见 `YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/advancement/all_dungeons.json:86`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/processor/CandleProcessor.java:38`、`YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/processor/NetherBlockProcessor.java:31`。

## 美术：地牢有没有专用模型、UV 或动画？

没有发现自有方块/实体模型、UV、贴图帧表、动画控制器或时间轴；游戏内砌体几何来自体素模板或程序洞体，方块的 UV、刷怪笼与灯火动画沿用原版，旗帜用原版花纹层。实读 NBT 的 `size`：骷髅外壳 31×13×31、僵尸起点 25×8×17、主世界标称 5×5 外壳实际 7×7×7、下界 9×9 外壳实际 9×13×9（X/Y/Z）。四张静态品牌图以可见像素众数取样：256×256 图标近黑 `#0A0909`、256×256 Catalogue 图标暗酒红 `#300A1A`、512×256 Catalogue 背景暗棕 `#1E1514`、1064×240 标志深蓝绿 `#002D32`，不应当作方块材质。扩展时用独立资源制作自定义物件，不必为原版砖墙重画 UV。见 `YUNGs-Better-Dungeons/Fabric/src/main/resources/fabric.mod.json:39`、`YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/worldgen/template_pool/skeleton_dungeon.json:8`。

## 附属模组应接哪里，怎样设计验证？

优先选数据接口：群系标签含 `required:false` 的 `#forge:*`、`#c:*` 和 `#byg:is_icy` 等可选兼容项，不代表依赖对应模组；要新增独立分支，可做一套原创建筑“潮线档案室”，把湿区可达性、干区补给和警戒笼分开，再用独立命名空间挂结构池和奖励。验证建议：三个加载器用同种子和新存档，对照原版移除范围；分别关闭/开启下界、将墓穴放在区块边界、在洞穴与实心层比较支撑、重载后比蜘蛛洞体与箱笼是否一致。若接注册代码，应先验证 YUNG’s API 版本，而非把内部 Mixin 或模板计数视为稳定插件 API。见 `YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/tags/worldgen/biome/has_structure/skeleton_dungeon.json:9`、`YUNGs-Better-Dungeons/NeoForge/src/main/resources/META-INF/neoforge.mods.toml:30`。

## 哪些部分尚未核验？

未逐个拆解 227 个模板的方块、拼图连接与实体 NBT，未逐项比对八张战利品表的权重及八种翻译，也未追入 YUNG’s API 装配器内部或运行三端实机。本文的扩展和测试是建议，不是运行结果；涉及拼图装配失败、第三方结构重叠和旧区块混合的行为，应从实际数据包顺序和 API 版本继续验证。装配交接点见 `YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/structure/SmallNetherDungeonStructure.java:105`。
