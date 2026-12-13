# Bending

## 概览：这份手册适用哪个版本？

本手册以 Minecraft **1.21.1 / Fabric / Bending 3.10.1** 为准，来源为 `tags/v3.10.1`、提交 `37b3659288861b06871efbdfb023eab0e3f6546a`。版本目录锁定 Minecraft 1.21.1、Fabric Loader 0.16.7 与 Fabric API 0.105.0+1.21.1；模组元数据的 Loader 下限是 0.16.0，两者不是一回事。清单中没有该项目的 26.4、Forge 或 NeoForge 条目。同提交包含独立的 Paper 插件（API 1.21.1），Sponge 源码也在但未纳入构建；不要混用发行物或据源码推断兼容性。`gradle/libs.versions.toml:13` `fabric/src/main/resources/fabric.mod.json:26` `settings.gradle.kts:13`

索引中 673 个代码文件，主要是 API 309、共用实现 193、Fabric 77、Paper 41、Sponge 35、NMS 7；能力实现集中在气、水、土、火、神通及各自的被动与组合包。Fabric 主入口创建 `FabricBending`，等服务器启动才启用实际游戏；平台注册器映射原版方块与物品、标签、实体、粒子、药水、声音，共用 `AbilityInitializer` 注册默认能力与碰撞表。资源另有英文文本、两份 SQL 迁移、平台描述与 Mixin 配置和品牌图标。以下为静态归档核验，不是实测结果。`fabric/src/main/java/me/moros/bending/fabric/BendingBootstrap.java:27` `fabric/src/main/java/me/moros/bending/fabric/FabricBending.java:95` `fabric/src/main/java/me/moros/bending/fabric/platform/FabricRegistryInitializer.java:55` `common/src/main/java/me/moros/bending/common/ability/AbilityInitializer.java:129`

## 怎么选元素、绑热栏和切换配装？

先用 `/b choose` 开元素菜单，或 `/b choose <元素>`；自选还检查元素专属权限，为他人设置及增删另受权限控制。Fabric 用服务端容器与原版物品表现菜单。再用 `/b bind <能力> [1–9]`，省略槽号就绑当前手持槽；不可绑定的能力、缺术法权限或缺元素都会被拒绝。`/b clear` 清绑定，`/b who` 查绑定；`/b preset create <名称>` 保存配装，配合 `list`、`bind`、`remove` 管理。元素、槽位、预设属于用户档案，不是物品附魔。做扩展时先验证换槽、移除元素、回绑旧配装后的可用性，别只验证菜单选得上。`common/src/main/java/me/moros/bending/common/command/CommanderImpl.java:68` `common/src/main/java/me/moros/bending/common/command/commands/ElementCommand.java:44` `fabric/src/main/java/me/moros/bending/fabric/gui/ElementMenu.java:58` `common/src/main/java/me/moros/bending/common/command/commands/BindCommand.java:73` `common/src/main/java/me/moros/bending/common/command/commands/PresetCommand.java:44`

## 点击、潜行和交互怎样变成术法？

选到绑定槽后，左击、按下或松开潜行以及右键交互由 Fabric 服务端监听器分流；控制器根据目标将右键细化为方块、实体或普通交互，也对挥手等重复通知去重。通过描述的激活类型、`canBend` 和 `canBuild` 才创建实例；`activate` 可操作已有实例并返回 `false`，并不总等于动作无效。实例按世界归属，更新返回 `REMOVE` 后走销毁路径；换世界时移除旧实例并为新世界建立被动，禁用世界给空管理器。新术法应验证同一次输入不双发，并用销毁钩子释放临时状态。`fabric/src/main/java/me/moros/bending/fabric/listener/UserListener.java:80` `common/src/main/java/me/moros/bending/common/game/ActivationControllerImpl.java:89` `common/src/main/java/me/moros/bending/common/game/AbilityManagerImpl.java:136` `common/src/main/java/me/moros/bending/common/game/WorldManagerImpl.java:104`

## 如何打出 AirWheel 等组合？

选 AirScooter，按下并松开潜行两次，换到 AirBlade 左击，匹配 AirWheel。序列记录的是「当前能力描述＋动作」，不要求每个动作都能独立施法；按 UUID 缓存，访问后 10 秒过期，步数到上限挤掉最旧一步，成功激活才清空缓冲。Iceberg、WaterGimbal、EarthPillars、EarthShards 和 FireKick、FireSpin、FireWheel 分别在同一注册入口声明各自步法。新增组合应测试共享尾部、换槽、过期和命中但权限不足，避免误吞输入。`common/src/main/java/me/moros/bending/common/ability/AbilityInitializer.java:201` `common/src/main/java/me/moros/bending/common/game/SequenceManagerImpl.java:44` `common/src/main/java/me/moros/bending/common/game/SequenceManagerImpl.java:68`

## 御气：冲击、气柱与地面移动怎么用？

AirBurst 潜行起势，蓄够可左击放锥形冲击；松潜行可走另一释放分支，选中时坠落还需越过门槛且未潜行。AirSpout 左击开关，脚下要能找到支撑，水下、岩浆下或眼部进入液体均有终止边界；移动转给气柱实例，销毁时记冷却。AirScooter 左击启用，需要合适离地距离，与 AirWheel 互斥；挥手可结束已在运行的移动术。AirShield、AirBreath 和 Tornado 则从潜行入口进入。想加气流位移，先分别测试离地、换槽、入水和建造禁区，不要只调推力。`common/src/main/java/me/moros/bending/common/ability/air/AirBurst.java:68` `common/src/main/java/me/moros/bending/common/ability/air/AirSpout.java:53` `common/src/main/java/me/moros/bending/common/ability/air/AirScooter.java:61` `common/src/main/java/me/moros/bending/common/game/ActivationControllerImpl.java:117`

## 御水：从选水到发射、转向与治疗

WaterManipulation 对准可操控水材潜行，实例以 `StateChain` 记住水源；再次潜行可重选，左击发射或令已发水流改向，还会尝试接管符合角度、视线与距离条件的其他水流。发射再查当前冷却与水源有效性，所以描述允许绕过入口冷却不代表无限发射。HealingWaters 潜行周期判定，目标为自己或射线命中的生物；目标须在水中，或施术者持有满水瓶；先移除负面效果，未满血再尝试给予再生。添加远程治疗前先测试目标丢失、冷却和药水拒绝。`common/src/main/java/me/moros/bending/common/ability/water/WaterManipulation.java:75` `common/src/main/java/me/moros/bending/common/ability/water/WaterManipulation.java:140` `common/src/main/java/me/moros/bending/common/ability/water/HealingWaters.java:98`

## 冻结、融化与水系控场

PhaseChange 左击冻水、潜行融化；能力先按半径收集候选，再打乱后分批推进，不是一次改完整片地形。执行冻结时重新检查临时方块是否可操控、仍是水且用户有权限，所以命中区域并不保证每格都改变。IceWall 和 FrostBreath 从潜行进入，WaterBubble 是潜行入口，WaterSpout 和 WaterRing 是左击入口；受击冻结不是模型动画，而是受事件允许后累积原版冻结计数。做冰场时应覆盖执行中水材改变、禁区截断与取消冻结事件。`common/src/main/java/me/moros/bending/common/ability/water/PhaseChange.java:60` `common/src/main/java/me/moros/bending/common/ability/water/PhaseChange.java:123` `common/src/main/java/me/moros/bending/common/ability/AbilityInitializer.java:220` `api/src/main/java/me/moros/bending/api/util/BendingEffect.java:90`

## 御土：投石、升柱、升墙和护甲

EarthBlast 潜行选材、左击发射；潜行也会先尝试拦掉射线命中的异主土弹，金属与熔岩还受能力权限约束。RaiseEarth 潜行造墙、左击抬单柱；先找非熔岩土材，柱子排除不可操控或已抬地格，确实建出才计冷却。EarthArmor 左击取材并搬运到身边，成功用 `TempArmor` 生成岩质、铁或金装备后才进入正式持续时段；材料失效、搬运受阻、超时都要防止留假护甲。设计地形连段时应测试重复升柱和护甲未成形即中断。`common/src/main/java/me/moros/bending/common/ability/earth/EarthBlast.java:71` `common/src/main/java/me/moros/bending/common/ability/earth/RaiseEarth.java:63` `common/src/main/java/me/moros/bending/common/ability/earth/EarthArmor.java:115`

## 御金、御熔岩与雷电可以怎样联动？

MetalCable 有御金权限后左击射索；要穿金属护甲或背包有铁锭、粗铁。Fabric 从原版箭元数据找到绳索，命中方块或生物走各自附着分支，生物命中不走普通箭伤；已有索时左击尝试甩出目标，潜行可拆附近别人的索。Lightning 内有明确的索交互分支，EarthBlast 也有被 Lightning 电化的碰撞分支。御熔岩另有权限：LavaFlux 潜行且须站地，实例记录处理过的水平格，用短时熔岩及临时岩浆块推进，金属或不可建造方块挡住破坏链。建议测索附着物消失、进液体及换维度时能否清理。`common/src/main/java/me/moros/bending/common/ability/earth/MetalCable.java:83` `common/src/main/java/me/moros/bending/common/ability/earth/MetalCable.java:257` `fabric/src/main/java/me/moros/bending/fabric/listener/UserListener.java:116` `common/src/main/java/me/moros/bending/common/ability/earth/EarthBlast.java:185` `common/src/main/java/me/moros/bending/common/ability/earth/LavaFlux.java:120` `common/src/main/java/me/moros/bending/common/ability/fire/Lightning.java:145`

## 御火：速射、蓄力与焰流怎么区分？

FireBlast 左击即射，潜行起蓄后可松开或用下一次激活发射已有实例；出手位置在液体中直接拒绝，水下、岩浆下或蓄力时换槽会终止。实例记录起始毫秒和倍率，默认满蓄 1500 毫秒；完整蓄力在特定碰撞或命中分支进入爆炸，并非所有火弹都炸。FireJet 与 FireWall 的入口是左击，FireBreath 与 FlameRush 是潜行，FireShield 可接两种。扩展建议把冷却、蓄力时钟和飞行生命周期分开测，包括提前出手及水面擦边。`common/src/main/java/me/moros/bending/common/ability/fire/FireBlast.java:77` `common/src/main/java/me/moros/bending/common/ability/fire/FireBlast.java:125` `common/src/main/java/me/moros/bending/common/ability/fire/FireBlast.java:293` `common/src/main/java/me/moros/bending/common/ability/AbilityInitializer.java:372`

## 雷电与控温如何改变环境？

Lightning 潜行充能，松开尝试释放；已有未发出的雷电时拒绝重复起势。实例有最短、满蓄和过充时序，发射后推进分段弧线，主弧遇到避雷针可经平台适配点亮，接触液体另有分支。HeatControl 通过交互切换存于用户数据容器的模式：冷却时潜行冷熔岩、左击灭火；加热时潜行烹饪、左击融化。批处理跳过不可操控块，持续加热有潜行、换槽和水下限制，临时光源由状态销毁时清理。扩展时应测试跨门槛充能、同模式重入和临时灯移位。`common/src/main/java/me/moros/bending/common/ability/fire/Lightning.java:119` `common/src/main/java/me/moros/bending/common/ability/fire/Lightning.java:197` `common/src/main/java/me/moros/bending/common/ability/fire/HeatControl.java:77` `common/src/main/java/me/moros/bending/common/ability/fire/HeatControl.java:293`

## 神通状态为何需要对准时机？

AvatarState 的描述要求四元素。选中后按潜行创建脉轮专注实例，在计时提示出现的窗口左击；点错会进入失败分支，松潜行或计时完都会结算。未开启有效元素脉轮不会得到对应强化；只开部分和全开走不同持续与效果分支，完整状态可重置冷却并发光。BossBar、属性修饰器与专注计数归当前实例，不是永久解锁；销毁负责收回修饰和提示。新增节奏玩法可用 tick 边界、换槽取消、连点和断线重入验证清理。`common/src/main/java/me/moros/bending/common/ability/AbilityInitializer.java:424` `common/src/main/java/me/moros/bending/common/ability/avatar/AvatarState.java:95` `common/src/main/java/me/moros/bending/common/ability/avatar/AvatarState.java:149` `common/src/main/java/me/moros/bending/common/ability/avatar/ChakraFocus.java:95`

## 被动、防伤和非玩家术者的边界是什么？

具备元素和权限时，世界能力管理器用 `PASSIVE` 建立被动实例，不用把 AirAgility、HydroSink、DensityShift 等绑热栏。摔落入口尝试选中能力的 `FALL`，随后判断御气缓降、御水卸力和御土软化；控制器也分别处理火伤、窒息和滑翔动能伤害。御金被动 FerroControl 能操作带 `OPEN` 属性的合格方块。API 的施术主体是 `User`，Fabric 也对 Mob 设定目标提供回调，但那条注入本身不是自动施法 AI；扩展非玩家术者时必须单独验证权限、无玩家背包和跨世界清理。`common/src/main/java/me/moros/bending/common/game/AbilityManagerImpl.java:94` `common/src/main/java/me/moros/bending/common/game/ActivationControllerImpl.java:197` `common/src/main/java/me/moros/bending/common/ability/earth/passive/FerroControl.java:109` `fabric/src/main/java/me/moros/bending/fabric/mixin/entity/MobMixin.java:38`

## 临时方块和临时装备为什么会恢复？

升土、流水、冻冰和火的表现可写入 `TempBlock`；每格用快照双端队列保留原始及叠加状态，由时间管理器到期处理，不能用直接设置空气取代回退。`GameImpl` 的同步周期更新还负责飞行、世界和临时对象；重载或停止要按生命周期清掉运行态。遇保护区，入口检查施术者位置并不足以替代具体技能的逐格权限检查；仿写时让每份短命状态有所有者，并回归流水、重叠回退、方块实体和卸载区块。`api/src/main/java/me/moros/bending/api/temporal/TempBlock.java:48` `api/src/main/java/me/moros/bending/api/temporal/TempBlock.java:91` `common/src/main/java/me/moros/bending/common/game/GameImpl.java:67` `common/src/main/java/me/moros/bending/common/game/GameImpl.java:106`

## 术法对撞、爆炸和冻烧由谁裁决？

对打时，世界碰撞器收集有边界形状的能力，先筛候选，再求具体形状相交；同一术者及已移除候选会略过，碰撞表按技能对与层级决定两边是否移除，能力也可处理自己的例外。爆炸按候选方块先发可取消事件，通过后才按配置播粒子和声音、破坏或点火，再处理实体；爆心在液体时不走破坏方块分支。寒冻计数累积，燃烧计数按覆盖逻辑处理。新增护盾建议测试异主迎撞、同主交叉、爆炸取消和实体命中不是同一条判定。`common/src/main/java/me/moros/bending/common/game/CollisionManager.java:66` `common/src/main/java/me/moros/bending/common/ability/AbilityInitializer.java:105` `api/src/main/java/me/moros/bending/api/util/BendingExplosion.java:104` `api/src/main/java/me/moros/bending/api/util/BendingEffect.java:39`

## 玩家档案、数据库和备份如何划分？

Fabric 登录时以 UUID 请求档案，连接监听器将异步预载与服务端用户创建分开；远端启用懒加载可不预载，预载有 1000 毫秒的超时路径，离线走用户解构。持久档案包括元素、热栏、预设及侧边栏开关；飞行轨迹、已发术法不是档案中的这组字段。存储工厂在文件后端和 SQL 间分流，可见 JSON 与多个 SQL 方言，另有备份导入导出命令及架构迁移。选后端前宜用孤立档案回归重连、同名预设、失败迁移和服务器停止时保存。`fabric/src/main/java/me/moros/bending/fabric/listener/ConnectionListener.java:46` `common/src/main/java/me/moros/bending/common/listener/AbstractConnectionListener.java:65` `common/src/main/java/me/moros/bending/common/storage/file/serializer/BenderProfileSerializer.java:70` `common/src/main/java/me/moros/bending/common/storage/StorageFactory.java:44` `common/src/main/java/me/moros/bending/common/command/commands/BackupCommand.java:42`

## 配置、属性和语言怎么调？

管理员从 `reload`、`attribute`、`modifier` 等命令进入管理功能；能力内部用配置类声明路径以及可修饰属性，例如火弹伤害，运行时再加载用户相关值。HOCON 配置监听变更并通知订阅者，游戏重载另走清理流程；不能把文件监听等同于已有投射物无缝换参数。语言服务依次取自定义文本、默认资源和翻译注册表，未知语言码会告警；侧边栏和选元素容器用平台实现展示。新增数值和文案，建议测试坏配置、缺键回退及重载期间的既有实例。`common/src/main/java/me/moros/bending/common/config/ConfigManager.java:56` `common/src/main/java/me/moros/bending/common/game/GameImpl.java:118` `common/src/main/java/me/moros/bending/common/ability/fire/FireBlast.java:273` `common/src/main/java/me/moros/bending/common/locale/TranslationManager.java:88`

## 贴图、几何与动画实际由什么组成？

模组元数据指向的图标 PNG 实测 **256×256**，主色近白 `#EEEEEE`，背景透明；根目录 SVG 同色，`viewBox` 为 `0 0 1440 1440`。未发现随包的自定义游戏模型、UV 展开或动画控制器；原版方块、箭和粒子与程序几何承担表现，碰撞几何不能当作渲染网格。气柱沿竖向分层，每约 100 毫秒重发一批粒子；火弹满蓄在手边冒粒子，雷电先青蓝 `#01E1FF` 再加电火花，金属索用 `#444444` 逐点绘线。扩展应优先测低 TPS 下毫秒时钟与服务器 tick 的错位，再决定是否新增客户端模型。`fabric/src/main/resources/fabric.mod.json:16` `bending-logo.svg:1` `common/src/main/java/me/moros/bending/common/ability/air/AirSpout.java:114` `common/src/main/java/me/moros/bending/common/ability/fire/Lightning.java:126` `common/src/main/java/me/moros/bending/common/ability/earth/MetalCable.java:201`

## 附属怎样接入，哪些兼容不能照搬？

Fabric 以 `bending` 为 `Addon` 入口键；公共载入器也从 `ServiceLoader` 收集实现，分别调 `load`、`enable` 和 `unload`，附属异常单独记录。注册表有锁定通知，添加能力与碰撞规则须处理注册期，别在玩家施法回调里临时注册。Fabric 按模组存在性启用 Placeholder API、MiniPlaceholders 和 LuckPerms，后者可接管预设数量限制；Paper 的保护插件适配器属于 Bukkit 侧，不是 Fabric 的声明。原创测试建议「导电冰桥」：先冻出临时桥、再让雷电触索，检查被保护格、取消碰撞、两人同时跨桥和全部回退；这是测试创意，不是现成功能。`fabric/src/main/java/me/moros/bending/fabric/FabricBending.java:130` `fabric/src/main/java/me/moros/bending/fabric/FabricBending.java:157` `common/src/main/java/me/moros/bending/common/loader/AddonLoaderImpl.java:42` `common/src/main/java/me/moros/bending/common/game/GameImpl.java:89` `paper/src/main/java/me/moros/bending/paper/protection/ProtectionInitializer.java:45`

## 还有哪些部分未逐项验证？

未穷举所有术法参数、组合步表与碰撞配对，没有逐读每枚 Fabric Mixin、NMS 适配、全部管理命令和旧库迁移；Paper 只核插件分支，Sponge 未纳入此标签构建，26.4 无本项目归档。未执行上游或启动客户端，未核验客户端低帧表现、数据库故障恢复、非玩家施术的完整接入与完整第三方兼容矩阵。`settings.gradle.kts:15` `common/src/main/java/me/moros/bending/common/ability/AbilityInitializer.java:129`
