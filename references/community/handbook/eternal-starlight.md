# Eternal Starlight / 永恒星光

概览：本文以本机清单与源码归档锁定的 Minecraft 1.21.1、`v0.9.2-hotfix`（`e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45`）为准。清单同一提交对应 Fabric、NeoForge 两个发布包，未收录 26.4；不把其他版本的玩法实现混入。静态抽读索引与源码，未启动游戏。索引有 1,193 个代码文件；公共代码以客户端（306）、实体（187）、方块（174）、物品（107）、世界（74）为主，公共注册目录 41 个 Java 文件。资源索引有 2,728 个模型、2,574 个配方、1,468 个纹理、1,418 个数据文件、790 个方块状态、442 个标签和 36 个动画类目文件；这些是文件计数，不等于内容种类或注册数量。

## 双加载器怎样接起同一套玩法？

启动时两端都调用公共初始化。Fabric 显式注册载荷编解码、接收器、实体属性和生成规则；NeoForge 把延迟注册器和附件注册器挂到模组事件总线。新玩法先放公共层，再接两侧生命周期；只在一端注册属性或消息，不代表另一端也可生成或收包。入口：`fabric/src/main/java/cn/leolezury/eternalstarlight/fabric/ESFabricEntrypoint.java:42`、`neoforge/src/main/java/cn/leolezury/eternalstarlight/neoforge/ESNeoEntrypoint.java:16`。

## 怎样点亮星光门并往返？

用预言宝珠（Orb of Prophecy）右击门框标签内的方块，默认材料是雕纹虚空石；不是使用以太之眼。生成逻辑检查两种水平轴向的菱形框，失败不点亮；门块记录轴向、中心和尺寸，边框破损可使门块变空。普通玩家站门中需 80 tick；默认返回主世界，目的维度未加载、与当前相同或旅行事件不放行时无转换。另一侧先找已有门，再尝试造门。扩展应测异轴、缺角与世界边缘，不只替换方块纹理。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/item/magic/OrbOfProphecyItem.java:20`、`common/src/main/java/cn/leolezury/eternalstarlight/common/block/ESPortalBlock.java:197`。

## 河流、地下与地表怎样生成？

进入星光维度后，新区块由维度 JSON 指定的 `biome_based` 生成器和 `multi_noise` 生物群系源决定。后者读取地表气候、河流密度与河流/过渡配置；生成器执行基础噪声后再填河流流体，注册还涵盖洞穴雕刻、湖、树冠、树干和装饰器。配置是动态注册数据，不是改客户端雾色就会改变区块；河流噪声未能接线时有保护逻辑，不应把所有柱误当成河流。扩展宜用固定种子比对交界与新区块。入口：`common/src/generated/resources/data/eternal_starlight/dimension/starlight.json:3`、`common/src/main/java/cn/leolezury/eternalstarlight/common/world/gen/biomesource/ESBiomeSource.java:27`、`common/src/main/java/cn/leolezury/eternalstarlight/common/world/gen/chunkgenerator/ESChunkGenerator.java:80`。

## 怎样找地标、迷宫和群系？

在星光用寻觅之眼打开目标界面，服务器验证目标表、维度和手持道具；找到结构或生物群系才创建导航眼并消耗道具。无效目标、错维度、找不到都不应该扣物品。生成方面，诅咒花园结构创建用世界种子的迷宫件，通道形状由不同连接数的模板拼成。加新地标时分别测生成配置和眼睛目标表，不要假定注册结构就能被搜索。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/network/SelectSeekingEyeTargetPacket.java:42`、`common/src/main/java/cn/leolezury/eternalstarlight/common/world/gen/structure/garden/CursedGardenMazePiece.java:109`。

## 守门人：对话、挑战与交易如何分流？

在守门人未战斗、无交易对象时右击，服务器记录对话对象并打开界面。选择挑战设战斗目标，选交易要求已获准且有报价；首次交互若已完成原版屠龙进度，可直接获准并得到战利品袋。许可连接进度触发器与指南书条目，并非客户端按钮状态。扩展时以两人同时点击、对话期间开战及空报价测试分支。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/entity/living/boss/gatekeeper/TheGatekeeper.java:468`。

## 首领怎样出现、复战并发奖励？

接近首领生成方块会触发检查；通用版要求有近处玩家、非和平、冷却结束，成功生成后销毁方块，冷却与已生成标志随方块实体保存。采用该链的代表有守门人、永冻首领、星光魔像和月之怪物；子类可加限制。首领死亡结算记录仍存活且同维度的参与者，挑战次数归玩家附件；战利品受掉落规则约束，战利品箱还受配置和候选位置约束。扩展应测同一击杀不重复结算、跨维度退出与重新读档。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/block/entity/spawner/BossSpawnerBlockEntity.java:50`、`common/src/main/java/cn/leolezury/eternalstarlight/common/entity/living/boss/ESBoss.java:262`。

## 首领动作从预警到命中怎样计时？

战斗中由行为管理器在空闲态按优先级选可启动招式，同优先级随机挑选，持续态逐 tick 执行，并维护各招冷却。星光魔像的光束需要目标及阶段或能量条件，启动扣能量；行为第 60 tick 播预备音并生成光束实体，自第 80 tick 起每逢 40 的倍数还会召火。光束有独立实体命中逻辑，不靠客户端动画伤人。新增招式应独测无目标、阶段转换与目标离场。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/entity/living/phase/BehaviorManager.java:38`、`common/src/main/java/cn/leolezury/eternalstarlight/common/entity/living/boss/golem/StarlightGolemLaserBeamPhase.java:16`、`common/src/main/java/cn/leolezury/eternalstarlight/common/entity/attack/ray/RayAttack.java:168`。

## 猪矮人交易、职业与鸟巢有什么状态？

右击仍存活、没有顾客的猪矮人，服务端有报价且信誉不低于 −30 才开交易；信誉还会调整价格。职业由注册 ID 指向铁匠、厨师、德鲁伊等实现，报价与睡眠状态随实体保存。另一条生态链是星火鸟寻巢、入巢和繁殖：巢把鸟作为住客保存，幼鸟走单独的入巢计时，不能把暂时不见当成实体丢失。扩展建议测交易拒绝前后价格重算及巢卸载后的住客恢复。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/entity/living/npc/boarwarf/Boarwarf.java:230`、`common/src/main/java/cn/leolezury/eternalstarlight/common/block/entity/StarfireBirdNestBlockEntity.java:143`。

## 合金炉、晾晒架与喷泉怎样加工？

向合金炉送入原料与燃料，方块实体匹配配方并维护燃烧计时，烧成时最多处理三项结果；没匹配配方或不能继续燃烧，不走完成分支。把材料放晾晒架，架子按配方核对下方是否有火、累计时间后换成产物；深渊喷泉另查熏制配方及输入数量。扩展用配方类型与方块实体入口，重点测满产物槽、堆叠输入、中途灭火与读档，不拿配方查看器当工艺逻辑。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/block/entity/AlloyFurnaceBlockEntity.java:158`、`common/src/main/java/cn/leolezury/eternalstarlight/common/block/entity/DryingRackBlockEntity.java:58`、`common/src/main/java/cn/leolezury/eternalstarlight/common/block/entity/AbyssalGeyserBlockEntity.java:51`。

## 以太浸泡与以太之眼分别做什么？

把材料扔进以太：服务端按物品实体年龄每 100 tick 查询转化配方，数量足且抽到非空结果才消耗输入、弹出产物并播放效果。以太之眼则把本人沿同一 X/Z 移到地表高度，重置跌落距离、用掉一个并设 20 tick 冷却；已经位于目标高度则不执行。一个入口属于物品实体钩子，另一个属于手持物品；扩展可测数量不足、随机空产物与落点地形。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/handler/ESCommonHandler.java:541`、`common/src/main/java/cn/leolezury/eternalstarlight/common/item/misc/EthericEyeItem.java:30`。

## 暮光机关、传讯与太阳蛋各有什么边界？

给日蚀核心的四边同时送暮光，服务端取四个方向计时的最小值；任一断开就无法维持，客户端只插值亮度。暮光锁箱受光后弹出发光物品并销毁，不是普通右击箱。能量传送方块则检查互相指向的端点和距离，接收端信号减 1，不能把它当通用能量 API。太阳蛋校验 3×3×3 结构，但其受光孵化回调仍是 TODO，不能据此写成召唤攻略。扩展可测机关跨区块与单路断线。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/block/entity/EclipseCoreBlockEntity.java:40`、`common/src/main/java/cn/leolezury/eternalstarlight/common/block/entity/DuskLockboxBlockEntity.java:29`、`common/src/main/java/cn/leolezury/eternalstarlight/common/block/entity/EnergyTransmitterBlockEntity.java:75`、`common/src/main/java/cn/leolezury/eternalstarlight/common/block/entity/SolarEggBlockEntity.java:19`。

## 武器格挡、护甲和饰件如何扩展？

大剑右键进入格挡动作，但剩最后一点耐久时拒绝启动。装备和饰件可以通过物品栏槽交互组合；公共逻辑验证目标装备与空槽，再把饰件数据写到装备物品栈，拆装也走同一入口。其它攻击、受伤修正和耗气能力由公共事件层介入，不应从模型推导防御结果。扩展时回归验证副手、满槽、拆件后属性、两加载器的伤害事件。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/item/combat/GreatswordItem.java:43`、`common/src/main/java/cn/leolezury/eternalstarlight/common/util/ESAccessoryUtil.java:56`、`common/src/main/java/cn/leolezury/eternalstarlight/common/handler/ESCommonHandler.java:252`。

## 天气怎样影响探索？

星光层的天气由服务器推进并周期性同步，实例可序列化。流星雨遍历非旁观玩家，在附近高处检查空闲格与地表再生成小型 Creteor，成功记录用于限频；地块回调还可按配置概率生成实际坠落的陨石。空位不足或事件没抽中时不能把客户端气氛当成掉落承诺。加天气建议分开验证多人同区、遮挡地形与再次加入时的同步。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/handler/ESCommonHandler.java:129`、`common/src/main/java/cn/leolezury/eternalstarlight/common/weather/Weathers.java:98`、`common/src/main/java/cn/leolezury/eternalstarlight/common/weather/MeteorShowerWeather.java:44`。

## 指南书、存档与专用服各保存什么？

右击指南书时，服务端发书 ID 与已解锁条目；书的定义和章节由资源加载器解析，缺章节记错并跳过该书。解锁由服务端按 UUID 写入进度 `SavedData` 并标脏；挑战次数、特殊武器冷却等另有实体附件，不该写进书资源。载荷方向在公共注册表定义，由加载器收发；扩展时做专用服读档、资源重载与玩家重登测试。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/item/misc/ESBookItem.java:24`、`common/src/main/java/cn/leolezury/eternalstarlight/common/util/ESBookUtil.java:35`、`common/src/main/java/cn/leolezury/eternalstarlight/common/client/resource/ESBookLoader.java:60`、`common/src/main/java/cn/leolezury/eternalstarlight/common/registry/ESDataAttachments.java:41`。

## 星光魔像的贴图、几何与动画怎样配合？

按归档 PNG 中不透明度至少一半的像素统计，魔像本体 128×128，主灰 `#525050`、`#413F45`，同尺寸发光层主要为 `#397AAA`、`#47ADC4`。模型躯干 20×30×16、UV 起点 (0,0)，头 14×13×13、UV (68,33)，两臂挂在上身；渲染器另挂发光与眼层。每帧先复位姿态，再按行为状态选择动画；激光定义长 10 秒，服务端第 60 tick 创建光束，二者不可互相替代。替换造型时保持关节名和 UV 对齐，并对照死亡动画优先级。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/client/model/entity/StarlightGolemModel.java:50`、`common/src/main/java/cn/leolezury/eternalstarlight/common/client/model/animation/definition/StarlightGolemAnimation.java:9`、`common/src/main/java/cn/leolezury/eternalstarlight/common/client/renderer/entity/StarlightGolemRenderer.java:34`。

## 门、天空、粒子与后处理如何降级？

门的着色器配置开关改变渲染形态，不取消服务端传送；普通贴图是 16×128 的竖向帧图，主色黑、深紫 `#2D1446`、亮紫 `#5239C7`，每帧 5 tick 并插值。天空极光、拖尾、后处理与首领条由客户端分管；后处理后还要恢复混合/深度测试，避免污染手持物渲染。扩展可关闭震屏和门着色器对比，确认预警仍能靠声音或其它视觉辨认。不据此宣称兼容任何第三方光影。入口：`common/src/main/resources/assets/eternal_starlight/textures/block/starlight_portal.png.mcmeta:2`、`common/src/main/java/cn/leolezury/eternalstarlight/common/block/ESPortalBlock.java:75`、`common/src/main/java/cn/leolezury/eternalstarlight/common/client/handler/ESClientHandler.java:373`。

## EMI、JEI、数据生成与服务器配置怎么分工？

装 EMI 或 JEI 后可查看温控、合金、晾晒、以太和喷泉工艺；EMI 注册合金炉转移处理器，JEI 单独注册分类、点击区域和转移。生成资源有 NeoForge 数据生成入口，分客户端模型、粒子、声音、书及服务端标签、配方和战利品；游戏服另从配置目录读取模组 JSON 控制门户、首领重生、掉落等。缺查看器时不能把配方本身视作缺失；未核实独立附属模组。扩展建议两端分别检查有无查看器、再用相同数据包比对输出。入口：`common/src/main/java/cn/leolezury/eternalstarlight/common/compat/emi/ESEmiPlugin.java:46`、`common/src/main/java/cn/leolezury/eternalstarlight/common/compat/jei/ESJeiPlugin.java:44`、`neoforge/src/main/java/cn/leolezury/eternalstarlight/neoforge/datagen/DataGenerators.java:25`、`common/src/main/java/cn/leolezury/eternalstarlight/common/config/ESConfig.java:122`。

## 原创测试：做一场能中断的四路点灯挑战

提案，非现有玩法：在测试副本以日蚀核心为门闩、暮光锁箱为终奖，让双人分守四路。服务器记录四方向计时及唯一结算，客户端只呈现进度与可关闭震屏。先故意断一路，再分别卸载区块、重连、同 tick 补齐四路；预期未齐不发奖、齐备只结算一次，两加载器关闭特效仍可判断成功。原型参照：`common/src/main/java/cn/leolezury/eternalstarlight/common/block/entity/EclipseCoreBlockEntity.java:66`。

未逐项阅读：各首领和怪物的全部招式、刷新权重和掉率，全部配方、结构 NBT、资源许可例外，以及逐条 Mixin、迁移器、着色器和加载器兼容路径；没有实机、专用服或第三方光影测试结果。
