# Embers and Icicles

本文以 Minecraft **1.21.1 / 模组 1.1.1** 为基线：Fabric 为正式发行，NeoForge 为测试发行。两者与单独发行的 **26.4-rc-2 Fabric** 同用标签 `v1.1.1`、提交 `f95ec7c66f06c98609b3b6643a912a3b33842923`，按目标版本和加载器分别构建。归档索引汇总 1.21.1 与其他版本，共含 97 个代码条目、3 份 Mixin 清单、49 张纹理、138 个模型、34 份方块状态、459 份配方和 105 份标签。代码按 `registry`、`events`、`entity`、`block`、`worldgen`、`client`、`compat` 和各组 Mixin 分工，另有数据生成器。以下结论来自归档静态核对，未启动游戏；源码行号保留 Stonecutter 条件分支所在的原始行。

## 安装和配置改在哪里？

这是双端模组。Fabric 初始化器和 NeoForge 的方块注册事件共用初始化入口，由 Asphodel 注册框架及事件桥启动声音、粒子、方块与物品、实体、效果、药水、特征和附件，再挂接回移规则与创造栏；掉落、酿造、属性和客户端渲染留给各加载器事件。Kaleido 把选项保存在配置目录的 TOML；关闭重力、霜化或冰洞后仍保留注册对象。热重载和服务端整份配置同步需另行验证。扩展时让两端入口调用同一规则，分别对照事件时机。见 `src/main/java/cc/cassian/effects/EmbersAndIcicles.java:22`、`src/main/java/cc/cassian/effects/neoforge/NeoForgeEntrypoint.java:44`、`src/main/java/cc/cassian/effects/config/ModConfig.java:6`。

## 陷入细雪为何出现冰冻状态？

1.21.1 在 `LivingEntity.aiStep` 的细雪计数写入点改为施加 1 tick 冰冻；实体有此效果时保留冻结进度，效果每 tick 在允许冻结的前提下推进原版计数，最高到该实体所需阈值；效果存在时冻结伤害替换为 1.5。免疫实体类型标签会挡住效果，着火也会让 `canFreeze` 为假。扩展时让伤害仍走原版冻结路径，测试离雪、再次入雪和点火三种边界。见 `src/main/java/cc/cassian/effects/mixin/freezing/InsideBlockEffectTypeMixin.java:21`、`src/main/java/cc/cassian/effects/effect/FreezingMobEffect.java:24`、`src/main/java/cc/cassian/effects/mixin/freezing/LivingEntityMixin.java:57`。

## 灼烧状态、火焰计时和心形如何对应？

实体被判定着火时，Mixin 用剩余着火 tick 刷新灼烧；不着火便移除。反过来灼烧药水成功添加到尚未着火的生物，会写入火焰 tick 和共享着火标志。伤害沿用原有着火循环；HUD 只替换正常心形，半颗、闪烁及极限样式从对应精灵选取。扩展时应测试灭火和连续刷新能否收敛，以实体的剩余着火 tick 核对时长。见 `src/main/java/cc/cassian/effects/mixin/burning/EntityMixin.java:19`、`src/main/java/cc/cassian/effects/mixin/burning/LivingEntityMixin.java:22`、`src/main/java/cc/cassian/effects/mixin/burning/HudMixin.java:18`。

## 如何采集、手投或用发射器发射冰球？

默认不带精准采集挖普通冰，额外战利品池给 2–3 个冰球；浮冰和蓝冰不适用此掉落规则。右键或发射器创建独立投射物，命中伤害按速度乘 1.3 后向上取整；能受药水影响的生物可能获得 100 tick 冰冻，效果仍受免疫规则限制。服务端撞击广播粒子事件、播放破裂声并移除投射物。扩展时分别测精准采集、自定义掉落表、发射器和命中免疫目标。见 `src/main/java/cc/cassian/effects/util/LootModifications.java:62`、`src/main/java/cc/cassian/effects/item/IceBallItem.java:55`、`src/main/java/cc/cassian/effects/backport/FrozenCaves.java:60`、`src/main/java/cc/cassian/effects/entity/IceBall.java:76`。

## 如何酿造冰冻和灼烧药水并改变地形？

冰球、火焰弹分别注册为冰冻、灼烧的起始酿造材料；红石把两类基础效果从 900 tick 延至 1800 tick。1.21.1 在两个加载器的酿造注册事件装入同一配方清单。投掷药水撞击由 `ThrownPotion` 接力；服务端读取物品药水组件及标签，对撞点方块周围的盒形范围应用映射：冷药水可把水变成霜冰或玻璃变为磨砂，热药水逆转。命中效果标签后，还要检查霜化开关和目标方块的固定映射。扩展可测箱形角落和仅加入药水标签的第三方药剂。见 `src/main/java/cc/cassian/effects/util/BrewingMix.java:15`、`src/main/java/cc/cassian/effects/registry/ModPotions.java:13`、`src/main/java/cc/cassian/effects/mixin/frost/ThrownSplashPotionMixin.java:32`、`src/main/java/cc/cassian/effects/util/FrostyLogic.java:67`。

## 如何做自然结霜又能解冻的窗户？

在低温群系的降水夜晚放普通玻璃或玻璃板，随机刻有 10% 抽样机会转化为非持久磨砂状态，并带过相容属性。自然磨砂玻璃随机刻在天空光或方块光大于 7 时也按 10% 抽样解冻；直接放置的默认是持久态，不参加这条自然解冻链，仍可用灼烧药水逆转。这些属性直接写入方块状态，无需方块实体；建议用相连玻璃板检查转化前后的方向、含水与持久性。见 `src/main/java/cc/cassian/effects/util/FrostyLogic.java:31`、`src/main/java/cc/cassian/effects/block/FrostedGlassBlock.java:13`。

## 拆掉屋檐支撑后，积雪怎样落下？

下落规则只适用于雪层，排除雪块和细雪。放置、邻接更新排 2 tick，服务端若见下方为空气、火、液体或可替换方块，且不低于世界底部，便生成携带雪状态的下落方块实体；已有雪层不视为自由空间。雪层落置失败时已有雪不足八层则加一层，并抑制下落掉物；客户端只随机显示落尘。扩展应测多层雪、薄雪堆叠与满层，核对失败回调最多增加一层。回移规则另允许积雪在浮冰上存活。见 `src/main/java/cc/cassian/effects/util/SnowGravity.java:14`、`src/main/java/cc/cassian/effects/mixin/snow_gravity/BlockBehaviourMixin.java:27`、`src/main/java/cc/cassian/effects/mixin/snow_gravity/FallableMixin.java:19`、`src/main/java/cc/cassian/effects/mixin/backport/SnowLayerBlockMixin.java:17`。

## 怎样造薄冰，过冰面又为何会连裂？

让水的流体邻接更新发生在蓝冰水平四邻之一，扩散判断可把水格直接替换成薄冰并取消原扩散。非免疫生物踩上后，服务端在没有待执行刻时增加 `AGE`（0–3）并排 24 tick；再裂时破而不掉，并对六面相邻薄冰推进裂纹。四档模型反映方块年龄；采集另靠精准采集掉落表。可用标记免疫生物、横向流水和纵向蓝冰对照，验证仅水平邻接触发结冰。见 `src/main/java/cc/cassian/effects/mixin/backport/LiquidBlockMixin.java:27`、`src/main/java/cc/cassian/effects/block/BrittleIceBlock.java:48`、`src/main/backport/common/assets/embers_and_icicles/blockstates/brittle_ice.json:2`。

## 冰柱如何长成、融落或被击断？

可向上或向下放置，方块状态保存尖端方向、厚度、含水、附着；相对尖端可合并。黑暗中浮冰底的悬垂冰柱根部随机刻约 1.14% 尝试生长，搜索长度常量为 4。失去支撑排定时刻；非根段遇方块光大于 4、超暖维度或下方融化标签时走掉落或破坏逻辑。足够快的三叉戟可击断，地面尖端会加强跌落伤害。建议用光照 4/5、根段与非根段做对照，分别核对碰撞盒与可见范围。配置声明允许食用，但 1.21.1 的 `FOOD` 写入行是普通注释，食用功能待验证。见 `src/main/java/cc/cassian/effects/block/IcicleBlock.java:73`、`src/main/java/cc/cassian/effects/block/IcicleBlock.java:238`、`src/main/java/cc/cassian/effects/block/IcicleBlock.java:330`、`src/main/java/cc/cassian/effects/events/CommonEvents.java:80`。

## 冰晶和砖石如何用于建造？

冰晶可朝六面附着、含水；检查相邻支撑面的坚固性，支撑丢失返回空气，含水时另排流体刻。建材有浮冰砖、雕纹浮冰、雪砖、方解石柱和磨制方解石系列；建筑栏有排序，配方和切石输出由数据定义，逐种查切石配方。建议扩充建筑族时同时检查台阶上下半、楼梯内外角、墙连接和双层台阶掉落。见 `src/main/java/cc/cassian/effects/block/IceCrystalBlock.java:80`、`src/main/java/cc/cassian/effects/events/CommonEvents.java:33`、`src/main/java/cc/cassian/effects/fabric/datagen/providers/EmbersRecipeProvider.java:1`。

## 到哪里找冰洞，为什么老区块没有？

去冰冻海洋下方探索新区块。主世界地下群系入口追加低温、海洋大陆性且符合湿度和奇异度的参数点；配置关闭或正在内建注册表引导时跳过。区块生成后按群系和噪声带把石头、深板岩换成浮冰、方解石；缺噪声时告警并略过条带，其他洞穴地形继续生成。建议同种子分开生成开关两组，并在海岸跨群系抽样。见 `src/main/java/cc/cassian/effects/mixin/backport/OverworldBiomeBuilderMixin.java:41`、`src/main/java/cc/cassian/effects/worldgen/IceCaveBiomeInjection.java:13`、`src/main/java/cc/cassian/effects/worldgen/IceCaveSurface.java:43`。

## 冰洞的裂隙、冰柱群与矿石从哪里来？

冰洞的生物群系数据选择放置特征；大型冰柱在有效基岩范围内缩半径落脚，簇状特征按空间和水体条件生成尖柱，裂隙寻找可挖表面、裁掉不连通列并封侧面，再放薄冰表层。1.21.1 冰洞矿先用石头或深板岩补丁形成可替换基底，再调用配置矿特征。这些地物随区块生成，玩家再次靠近时不会重新生成。扩展可设计相邻种子断面测试：比较裂隙连通、穿液体风险与零高度两侧矿床。见 `src/main/backport/1.21.1/data/embers_and_icicles/worldgen/biome/ice_caves.json:1`、`src/main/java/cc/cassian/effects/worldgen/CrevasseFeature.java:141`、`src/main/java/cc/cassian/effects/worldgen/LargeSpeleothemFeature.java:125`、`src/main/java/cc/cassian/effects/worldgen/SpeleothemClusterFeature.java:101`、`src/main/java/cc/cassian/effects/worldgen/IceCaveOreFeature.java:28`。

## 如何遭遇 Frostbite，它为何近打远投？

冰冻海洋、冻河、冰刺等群系有权重 25 的组刷入口，雪原、雪坡等为 10，两者组大小均为 4。通常要满足原版怪物条件并可见天空，地下冷变种标签和刷怪器有例外分支。Frostbite 有 24 点生命，部分个体持冰球；近战命中施加 60 tick 冰冻，AI 按距离阈值与路径可达性决定是否投掷，间隔依难度变化。可用可达阶梯、隔栏与无路径高台验证切换是否抖动。见 `src/main/java/cc/cassian/effects/backport/FrozenCaves.java:28`、`src/main/java/cc/cassian/effects/registry/ModEntityTypes.java:63`、`src/main/java/cc/cassian/effects/entity/Frostbite.java:53`、`src/main/java/cc/cassian/effects/entity/FrostbiteRangedAttackGoal.java:70`。

## 怎样把僵尸变成 Frostbite，转换会存档吗？

活着且有 AI 的僵尸留在细雪中，约 140 tick 进入转换，接着从 300 倒计至负数；中途出雪便取消。普通僵尸变 Frostbite，尸壳和溺尸变回僵尸，Frostbite 在水中则走反向溺水转换。两个计数写进 1.21.1 实体 NBT，另用布尔附件同步是否正在抖动，只在布尔变化时发同步。建议在两阶段各存档重进，再测客户端重追踪和出雪重置。见 `src/main/java/cc/cassian/effects/mixin/backport/ZombieMixin.java:95`、`src/main/java/cc/cassian/effects/mixin/backport/ZombieMixin.java:167`、`src/main/java/cc/cassian/effects/registry/ModAttachments.java:21`、`src/main/java/cc/cassian/effects/entity/Frostbite.java:255`。

## 还有哪些生存规则与冰屋奖励？

默认内置 Better Igloos 包替换冰屋顶部结构，可用开关取消注册；回移版冰屋箱另有 30% 单次 Flurry 唱片池，其开关独立于结构包注册。唱片数据定义 154 秒、比较器 7。另有可关的新冰声、蘑菇亮处放置（扩散仍走另一路径）、雪球推玩家（以极小正值调用伤害入口）。NeoForge 1.21.1 注入游商冰晶、冰柱报价；Fabric 同处调用已被注释，游商是否售卖需另查。建议成对验证箱子/结构、放置/扩散和两端交易。见 `src/main/java/cc/cassian/effects/fabric/FabricEntrypoint.java:111`、`src/main/java/cc/cassian/effects/util/LootModifications.java:78`、`src/main/backport/common/data/embers_and_icicles/jukebox_song/flurry.json:2`、`src/main/java/cc/cassian/effects/mixin/backport/MushroomBlockMixin.java:22`、`src/main/java/cc/cassian/effects/mixin/backport/PlayerMixin.java:32`、`src/main/java/cc/cassian/effects/neoforge/NeoForgeEntrypoint.java:98`。

## 换贴图时怎样对齐几何、UV 和时序？

采样非透明像素：磨砂玻璃 16×16，以浅蓝 `#83abf3` 为主；冰球 16×16、主蓝 `#4d6dc4`；Frostbite 成年图 64×64、主青灰 `#527d7b`、辅褐 `#403524`；灼烧整心 9×9、主亮黄 `#fed70a`。玻璃继承六面立方体，冰晶用交叉平面；冰柱模板的可见交叉面绕中心转 45°，示例面 UV 为 `[0,0,16,16]`；碰撞形状由代码单独定义，宽 6–12 像素。Frostbite 复用溺尸模型网格，外层膨胀 0.25，姿态走原版客户端渲染链；未见独立关键帧控制器。冰冻粒子的随机旋转按指数衰减、首次触地后把寿命改成当前年龄加 20 tick；薄冰裂纹则是状态跳变。建议预览冰柱合并和水下外层穿插。见 `src/main/backport/common/assets/embers_and_icicles/models/block/template_icicle.json:6`、`src/main/java/cc/cassian/effects/client/ModModelLayers.java:18`、`src/main/java/cc/cassian/effects/client/FreezingParticle.java:58`。

## 如何区分附属兼容和 26.4 行为？

1.21.1 的 EMI 展示玻璃等世界交互，不执行真实转化；Tiny Takeover Backport 已加载且为其启用幼体模型时选择对应 Frostbite 贴图；Windswept 存在时不重复插入浮冰锚点。未见清单登记独立附属。26.4-rc-2 只核实 Fabric，回移 Mixin 清单为空、资源使用 `backport/26.4`，冰冻效果及对应冰球和 Frostbite 实体引用原版注册项，勿沿用 1.21.1 数据或加载器接线。迁移测试先核注册命名空间，再核药水、战利品及冰屋包。见 `src/main/java/cc/cassian/effects/compat/EMIPlugin.java:27`、`src/main/java/cc/cassian/effects/client/TinyTakeoverCompat.java:9`、`src/main/java/cc/cassian/effects/events/CommonEvents.java:30`、`src/main/backport/26.4/embers_and_icicles.backport.mixins.json:5`、`src/main/java/cc/cassian/effects/registry/ModEntityTypes.java:49`。

## 未逐项核对的部分

未逐条追踪全部生成配方、进度、翻译、声音授权与冰屋 NBT 方块布局；未验证已发布 JAR 的实际内容、双端联机、其他模组的运行行为，也未对 26.1–26.3 或 26.4 做全量玩法审计。构建按目标版本选择数据包层，核对资源时只查该版本构建实际选用的目录。见 `build.gradle.kts:45`。
