# Flowing Fluids

## 概览与安装版本

本手册以 Minecraft 1.21.1 的 2.0.3 为主，依据 `tags/v2.0.3` 的本机归档 `303ca9978de56ad077028fb8f32c8cafca26dd86`。`1.21` 构建组发布到 1.21 和 1.21.1，包含 Fabric（发行条目同时标 Quilt）、Forge、NeoForge。启动项分为共用初始化、客户端初始化及 Forge 类加载器的事件注册，底层逻辑由预处理选分支。索引共 112 个 Java 文件，其中测试 32 个，另有 28 个 PNG 和 1 份 Mixin 清单。主要目录是流体工具、Mixin、配置、网络、API 和 GameTest。玩法落在既有方块、物品与世界钩子上，Fabric 主入口注册命令和两类下行数据。`build.gradle.kts:351`、`src/main/resources/fabric.mod.json:16`、`src/main/java/traben/flowing_fluids/FlowingFluidsInit.java:11`

同提交的 26.4 构建只有 Fabric（发行条目同时标 Quilt）和 NeoForge。26.4 把流体源与流动实例合并，用 `SOURCE` 状态区分并移除 `FALLING`，源码借助工具方法适配，两代注入目标与数据语义须各自核对。26.4 NeoForge 属性指向 `26.4.0.0-beta`。`settings.gradle.kts:42`、`versions/26.4-neoforge/gradle.properties:1`、`src/main/java/traben/flowing_fluids/FFFluidUtils.java:105`

## 一桶水倒出来后，水量存在哪里？

流体格的水量来自 `FluidState.getAmount()`。普通格以 0 表示移除，1–7 写为流动态，8 写为源态。允许接管的流体进入计划刻时取消原版扩散，先按下格空余容量搬运，再决定侧流。侧流把两格总量均分，奇数余量给目标，接触不同流体会进入原版反应路径。用封闭槽测守恒时应单独关闭补水、蒸发和生态耗水，再对所有格子的量求和。`src/main/java/traben/flowing_fluids/FFFluidUtils.java:95`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinFlowingFluid.java:275`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinFlowingFluid.java:467`

## 薄水层怎样找落差，宽水面怎样找平？

水先比四邻液量，等量时随机打散，再按配置距离搜可下落的路线并缓存方块状态。低至流体衰减量时，`flow_over_edges` 打开才会寻找落差并把余量移到空邻格。另一条随机刻路径沿连通露面寻找低至少两级的液面，一次挪 1 级，忙碌区块、阻挡、不同流体或缺失的 FULL 区块都会限制这条路径。做溢洪槽时可分别测平地停留、单缺口泄流和断开的水面。`src/main/java/traben/flowing_fluids/mixin/mixins/MixinFlowingFluid.java:143`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinFlowingFluid.java:375`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinFlowingFluid.java:564`

## 怎样放置挡板、排水和搭活塞泵？

把实心方块放进液体时，服务端依据替换前状态尝试向上及连通空间挤水。活塞移动期间记录朝向，优先沿该方向排放，朝上时检查水柱。`easy_piston_pump` 会在下方的朝上活塞仍在移动时延期 10 刻，便于连续泵送。搜索深度受配置与世界高度约束，容量耗尽会丢失未安置余量，可按挤压音效区分。挖低处排水口或用海绵更容易控制单向流。建议比较同一泵的开阀、堵阀和跨区块回水。`src/main/java/traben/flowing_fluids/mixin/mixins/MixinPistonAirPlacementMarker.java:17`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinFlowingFluid.java:506`、`src/main/java/traben/flowing_fluids/FFFluidUtils.java:669`、`src/main/java/traben/flowing_fluids/FFFluidUtils.java:725`

## 台阶、活板门等怎样容纳半格水？

构建状态定义时，拥有原版 `WATERLOGGED` 属性且状态数未超启动上限的方块可加入 `waterlog_level=1..8`，默认上限 128 指加入前的状态数。布尔值仍表示干湿，干态等级归一为 8，湿态用等级提供实际流体量。兼容条件欠缺的方块沿用全满或全空。活动门形变会重新唤醒自身与六邻的水刻，流向还受 `waterlogged_blocks_flow_mode` 限制。可用一层含水活板门验证开关前后的通水和掉落。`src/main/java/traben/flowing_fluids/FFWaterlogging.java:35`、`src/main/java/traben/flowing_fluids/FFWaterlogging.java:67`、`src/main/java/traben/flowing_fluids/FFWaterlogging.java:198`、`src/main/java/traben/flowing_fluids/FFWaterlogging.java:241`

## 桶、玻璃瓶和发射器怎样搬运小份液体？

用空桶点浅水可连通收集 1–8 级。部分桶用物品 `DAMAGE=8−水量`、`MAX_DAMAGE=8` 保存份量，空桶则换回原版桶。倒入目标时先看含水方块容量，普通格可尝试连通分摊，剩余量回到桶里。发射器在行为注册尾部包装桶逻辑，玻璃瓶至少找到 2 级才成功，最多取 3 级。连通抽放先搜索并返回待执行动作，适合先检查容量，动作仍应针对当次世界状态立即提交。`src/main/java/traben/flowing_fluids/mixin/mixins/MixinBucketItem.java:182`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinBucketItem.java:327`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinBottleItem.java:62`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinDispenserBlock.java:94`、`src/main/java/traben/flowing_fluids/FFFluidUtils.java:553`

## 炼药锅可以用来量水吗？

原版炼药锅交互表在 `bootStrap` 被包装。水锅三档 `LEVEL` 对应 2、5、8 级，桶和锅按容量做整档转移，条件不满足时保留原持物和锅状态。锅上方有水会触发相应交互拒绝，熔岩锅要求满熔岩桶。可以用锅把桶里 5 级水分成 2 与 3 的刻度实验，并把玻璃瓶列为单独用例。`src/main/java/traben/flowing_fluids/mixin/mixins/MixinCauldronInteraction.java:49`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinCauldronInteraction.java:230`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinCauldronInteraction.java:285`

## 雨水、海岸补水和蒸发怎样影响水量？

水的随机刻先尝试群系补水或排水，再考虑雨、下界与普通蒸发。海洋、河流、海滩标签和两种沼泽默认加入补水集合，受天空亮度与海平面高度约束，正常高度窗为 `0 < Y ≤ 海平面`。露天雨补概率上限是水洼蒸发率的三分之一，雷雨尝试加 2 级，普通雨 1 级，默认不向上堆新水层。普通蒸发可清浅水及特定海面边缘水。下界随机扣水走未满格分支，倒桶时的维度汽化另行处理。设计集水池时分别测有屋顶、沙漠村庄标签和受群系补水的样本。`src/main/java/traben/flowing_fluids/FlowingFluids.java:108`、`src/main/java/traben/flowing_fluids/FFFluidUtils.java:806`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinWaterFluid.java:83`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinWaterFluid.java:126`

## 耕田、繁殖、凝固和结冰会用掉多少水？

耕地判断附近水时可按概率扣 1 级。动物繁殖可抽中饮水条件，扫描水平 ±8、垂直 ±1 的水格或水锅，水格扣 1 级，锅降一档。无水时取消繁殖并重置双方求爱状态。混凝土粉末的硬化判定路径也可扣 1 级。冰点判定可把达到门槛的流动水识别为水，保留原版其余结冰条件。海草、海带另有生长或存活钩子，做生态水渠时应把清空、浅水与满格分别测。`src/main/java/traben/flowing_fluids/mixin/mixins/MixinFarmBlock.java:45`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinEntityBreeding.java:33`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinConcretePowderBlock.java:22`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinIceCreationCondition.java:42`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinKelpPlantBlock.java:30`

## 水与熔岩怎样生成黑曜石、圆石或石头？

熔岩格接触水的侧向反应沿原版 `shouldSpreadLiquid`，接触水扣掉该反应所需级数，熔岩量达到默认 6 级时可满足黑曜石的原版源态判定。熔岩向下流进水可走石头反应，源格扣反应用量。用不同浓度熔岩和不同摆放方向做反应槽，再按维度区分斜率搜索与刻延迟。`src/main/java/traben/flowing_fluids/mixin/mixins/MixinLiquidBlock.java:71`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinLiquidBlock.java:85`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinFlowingFluid.java:495`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinLavaFluid.java:76`

## 新区块里的水源会漏进洞穴吗？

生物群系装饰结束后可启用 `encloseAllFluidOnWorldGen` 收口。程序扫描本区块和邻块贴边列，也处理装饰跨区写入留下的坐标，缓存区块读取并跳过不可访问区块。补漏材料按维度、坐标和群系选择，如下界岩、深板岩、砂岩或泥巴，直接写入生成区块。既有地形应通过普通流体刻或管理工具处理。测试可在生成边缘安排两次跨界写入并比较封口数量。`src/main/java/traben/flowing_fluids/mixin/mixins/MixinAfterChunkGen.java:31`、`src/main/java/traben/flowing_fluids/PlugWaterFeature.java:97`、`src/main/java/traben/flowing_fluids/PlugWaterFeature.java:261`

## 为什么静止的河水也有方向，船与物品会漂吗？

河流矢量来自服务器地形采样，区块 4×4 采样单元加一圈边界成 6×6 格，每格以 1 字节角度和 1 字节强度编码，两端用同一插值。海平面下 12 格内的水才有资格采样，缓存未就绪时排后台计算，此刻拿不到流向。自然水平流量为零时可用河流矢量补实体推力，物品还会额外衰减水平速度。配置默认推普通实体和掉落物，船与玩家默认不受该推力，关闭船推动时另有浮力判定调整。验证宜让同一物品漂过区块接缝，再比较两端河纹匹配。`src/main/java/traben/flowing_fluids/FFRiverFlow.java:62`、`src/main/java/traben/flowing_fluids/FFRiverFlow.java:248`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinWaterPushing.java:39`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinBoatFloating.java:33`

## 流水怎么显示，有独立模型和动画吗？

归档游戏资源中的 PNG 为 20×20 图标，按不透明及半透明像素频次主要为深灰 `#353535`、蓝 `#234FCC` 和 `#2E58D3`。未见自带流体贴图、模型几何、UV 展开或动画帧表。游戏用原版流体网格和材质，由渲染 Mixin 改流向和调试着色。关闭普通流动纹理可清零原始流向，开启的河流视觉可再次填入方向。1.21.1 的 `SpriteContents$Ticker` 识别 `_flow` 或名称含 `flowing` 的材质，默认速度 0.5，累加到 1 才推进一次，其余刻保留当前帧。各材质原有帧长由底层资源决定。可用静池、瀑布和河道三处对照纹理速度。`src/main/resources/fabric.mod.json:14`、`src/main/java/traben/flowing_fluids/FFRiverFlowClient.java:117`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinSpriteTicker.java:47`

## 配置怎么保存，客户端为什么进不去？

先用 `/flowing_fluids help` 查命令，`advanced_settings` 调行为与画面，`performance_and_presets` 选自动档和预设。预设可 `explain` 或 `apply`，如关闭群系补水的 `infinite_biomes_off` 仍保留雨补。1.21.1 检查权限等级 4 或单人世界拥有者。26.4 NeoForge 命令分支仅用拥有者权限检查。命令保存 `flowing_fluids.json`，向在线玩家同步，再处理河流开关。`flowing_fluids_launch.json` 管启动时的含水状态上限，双方均须装模组并匹配上限和统计的带等级方块数，否则客户端主动断开。河流延迟包还会检查玩家维度及追踪状态，区块卸载时客户端丢弃缓存。改动启动配置前宜先备份存档并验证双方重启。`src/main/java/traben/flowing_fluids/config/FFCommands.java:45`、`src/main/java/traben/flowing_fluids/config/FFCommands.java:187`、`src/main/java/traben/flowing_fluids/config/FFCommands.java:629`、`src/main/java/traben/flowing_fluids/config/FFCommands.java:659`、`src/main/java/traben/flowing_fluids/config/FFConfigPreset.java:27`、`src/main/java/traben/flowing_fluids/config/FFLaunchConfig.java:35`、`src/main/java/traben/flowing_fluids/FlowingFluidsClient.java:27`、`src/main/java/traben/flowing_fluids/FlowingFluids.java:218`

## 大水面卡顿时应看哪些调度与诊断？

自动性能用服务器平滑 MSPT 对照目标乘数定期调整档位，默认每 10 秒采样调整，服务器结束时重置内存档位。离所有玩家太远的计划刻可推迟 200–399 刻。低差搜索中四槽短期区块缓存沿用普通 `Level#getChunk` 加载语义，随机找平另用 `getChunkNow`。诊断命令可查看生成及河流计时、性能报告和流体队列。`~debug` 还包含会改世界的超级海绵，应只在测试副本尝试。可对比同布局跨边界、单区块与多人分散三组 MSPT 和稳定时间。`src/main/java/traben/flowing_fluids/mixin/mixins/MixinServer_AutoPerformance.java:43`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinFlowingFluid.java:291`、`src/main/java/traben/flowing_fluids/FFChunkCachedReader.java:40`、`src/main/java/traben/flowing_fluids/config/FFCommands.java:304`

## Create 的泵、软管和水车怎样接入？

1.21.1 发行组中，归档仅给 NeoForge 分支启用 Create 编译变量，依赖版本为 6.0.10-280。README 概述了多代支持范围，Fabric 与 Forge 的实际接入须按目标版本核对编译条件。管口抽液先从连通格筹齐 8 级，模拟时不提交。软管滑轮能处理部分水量，并识别无限源设置。水车监听格点近期真实流动，也可依模式选河流向量，监听量按时效失效。可搭闭环水车泵，比较接收不足、最近流动超时、自然河水驱动和无限管选项。26.4 分支无此编译条件。`build.gradle.kts:159`、`src/main/java/traben/flowing_fluids/mixin/Plugin.java:31`、`src/main/java/traben/flowing_fluids/mixin/mixins/create/MixinPipe.java:78`、`src/main/java/traben/flowing_fluids/mixin/mixins/create/MixinHosePulley.java:391`、`src/main/java/traben/flowing_fluids/mixin/mixins/create/MixinWaterWheel.java:186`

## 怎么兼容其他模组并复用流体 API？

数据包可用 `flowing_fluids:ignored` 流体标签排除源态和流动态 ID，服主也可用 `ignored_fluids` 黑名单。API 可登记不挤水的方块或标签、无限补水群系，以及在服务端按量抽放或写单格。调用端宜先核对该流体类型与返回值，抽取返回取到的量，放置一般返回余量，但非 `FlowingFluid` 路径会警告并返回 0。暮色森林传送门有不挤水和蒸发跳过特判。Sodium 有独立客户端渲染钩子，Streams Reflowing 有启动冲突提示。Fabric 元数据声明与 Immersive Fluids 冲突，并给 Lithium 关闭传播冰优化。扩展时应对照所用加载器元数据和实际注入符号。`src/main/java/traben/flowing_fluids/config/FFConfig.java:110`、`src/main/java/traben/flowing_fluids/api/FlowingFluidsApiImpl.java:107`、`src/main/java/traben/flowing_fluids/mixin/mixins/MixinWaterFluid.java:67`、`src/main/java/traben/flowing_fluids/mixin/mixins/sodium/MixinFluidRenderer2.java:82`、`src/main/java/traben/flowing_fluids/FlowingFluids.java:154`、`src/main/resources/fabric.mod.json:27`

## 怎样设计可复验的水工玩法？还有哪些部分没读？

建议做带 2、5、8 级标尺的闸门水渠。上游用锅与桶计量，中段用含水活板门配活塞抬升，下游跨区块进入双槽。先断开天气与补水，记账全渠水量、碰撞消耗和桶内余量，再逐项开启下雨、下界汽化与多人追踪。归档 `FlowTests` 中的四格水渠每刻校验总量，150 刻后液面差应不超过 1 级。含水方块、Create 管道各有独立测试组。1.21.1 由旧 Fabric GameTest 桥接器转换测试环境与批次。未逐条审读完整测试、全部调试命令、每种第三方流体和 26.4 的全部预处理分支。各加载器实际联机、运行帧图与性能仍待实测。`build.gradle.kts:579`、`src/gametest/java/traben/flowing_fluids/gametest/FlowTests.java:28`、`src/gametest/java/traben/flowing_fluids/gametest/LegacyGameTests.java:30`
