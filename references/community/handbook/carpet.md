# Fabric Carpet

以清单的 Minecraft 1.21.1 / Fabric 发行版 1.4.147（`tags/1.4.147`，提交 `e8ea8494b1a16715eaef623261e7b5c9158230a6`）为主。归档实际编译目标写的是 1.21，并非 1.21.1；不把发行兼容等同于对应版本编译或实测（`gradle.properties:6`）。清单两条记录均只列 Fabric，无 Forge、NeoForge 或 Quilt 发行记录。1.21.1 索引有 414 个代码文件，其中 185 个归于 `carpet.mixins`，另有 39 个访问接口；入口、规则、命令、网络、日志和 Scarpet 引擎分包。运行资源为入口与注入声明、访问扩展、图标、5 个语言文件、10 个脚本或脚本库；另有 2 张文档截图。以下除版本节外均引用 1.4.147，路径去除归档首层。

## 规则怎样生效，怎么恢复原版？

`/carpet <规则> <值>` 只修改当前运行值；用 `setDefault` 记录为存档的 `carpet.conf` 默认覆盖，`removeDefault` 删除覆盖并恢复原始默认。Fabric 客户端和专用服务端均声明启动入口；`CarpetServer` 解析规则、开服挂载管理器，载入世界后再启动规则脚本。运行配置锁或无权限时不应指望命令能改值；此快照 `setDefault` 先写文件再调用验证，扩展规则应对重启后遇到非法值有明确处理。出处：`src/main/resources/fabric.mod.json:20`、`src/main/java/carpet/CarpetServer.java:72`、`src/main/java/carpet/api/settings/SettingsManager.java:341`、`src/main/java/carpet/api/settings/SettingsManager.java:693`。

## 调整游戏刻与客户端动画

用原版 `/tick` 的速率、冻结、单步、冲刺功能建立可重复的观察窗口。这一快照名为 `tickspeed` 的服务器 Mixin 在主循环接入的是性能统计，不能按早期 Carpet 理解成重写时钟。`smoothClientAnimations` 作用在客户端目标刻时长查询，不改变服务端状态；`tickSyncedWorldBorders` 则介入世界边界的缩放进度。实验应分开对照墙钟、服务器刻、渲染帧和静止边界。出处：`src/main/java/carpet/mixins/MinecraftServer_tickspeedMixin.java:28`、`src/main/java/carpet/mixins/Minecraft_tickMixin.java:13`、`src/main/java/carpet/mixins/WorldBorder_syncedWorldBorderMixin.java:17`。

## 活塞与红石的规则可以组合吗？

改 `pushLimit` 后，活塞结构求解器读新的推动上限；`quasiConnectivity` 定义向上查找的信号层数，`0` 不走这段查找。`fastRedstoneDust` 走电线传播实现，帮助类使用队列广度传播，并非单纯提高时钟频率。状态仍属于服务器方块；同时改线序和活塞规则会让故障难以定位，先各做原版对照，再测重入更新、跨区块线和竞争活塞。出处：`src/main/java/carpet/mixins/PistonStructureResolver_pushLimitMixin.java:15`、`src/main/java/carpet/helpers/QuasiConnectivity.java:10`、`src/main/java/carpet/helpers/RedstoneWireTurbo.java:630`。

## 推动容器、改粘连、转方块

打开 `movableBlockEntities`，活塞将符合条件的方块实体交给移动活塞，移动途中以 `carriedTileEntityCM` 保存；不是所有容器都可推，末影箱、刷怪笼等保留排除。链条和箱子另有粘连注入。`flippinCactus` 让有建造权限的玩家主手持仙人掌翻转支持的方块；`rotatorBlock` 则测试发射器仙人掌旋转，伸出的活塞和床不按普通朝向块处理。建议跨保存测试物品只落地一次、且邻居更新没有重复。出处：`src/main/java/carpet/mixins/PistonBaseBlock_movableBEMixin.java:51`、`src/main/java/carpet/mixins/PistonMovingBlockEntity_movableBEMixin.java:136`、`src/main/java/carpet/helpers/BlockRotator.java:40`、`src/main/java/carpet/helpers/BlockRotator.java:61`。

## 漏斗计数为什么会吃掉物品？

启用 `hopperCounters`，把漏斗口对准染色羊毛，再用 `/counter` 读取或重置。注入拦截排出，按羊毛颜色把各槽物品计入服务器内存并清空；不是管道旁路，不能回收计量样品，也不是每个农场独立计数。开世界时清总表；绿色或红色地毯可在已开 `carpets` 的交互路径查询或重置。扩展时给共享颜色加独立工位标记，测试两维度同色汇总及关规则后的正常容器传输。出处：`src/main/java/carpet/mixins/HopperBlockEntity_counterMixin.java:42`、`src/main/java/carpet/CarpetServer.java:96`、`src/main/java/carpet/utils/WoolTool.java:63`。

## TNT、爆炸与实验设施

`hardcodeTNTangle` 改点燃初速度方向，`tntPrimerMomentumRemoved` 去掉点燃后的水平动量；`mergeTNT` 另在 TNT 刻中尝试合并，不等同于 `optimizedTNT` 的爆炸计算替换。爆炸规则运行在服务器；优化分支排除风灵间接来源，`explosionNoBlockDamage` 操作方块破坏并非使实体无敌。用相同爆心、不同引信的样本对照方块破坏、实体冲量和日志，不把吞吐提升当成结果完全一致。出处：`src/main/java/carpet/mixins/PrimedTntMixin.java:35`、`src/main/java/carpet/mixins/PrimedTntMixin.java:85`、`src/main/java/carpet/mixins/Explosion_optimizedTntMixin.java:44`。

## 空潜影盒、可再生材料与流体玩法

`stackableShulkerBoxes` 只给容器组件没有物品的盒子放宽堆叠上限；不代表不同组件的盒子能合并。开启相应规则可研究骨粉珊瑚、雷击普通守卫者获得海绵、流体造黑石和深板岩；深板岩分支限制主世界负 Y，液体混合的分支另排除源方块。配方工位按原版方块及其状态保存，无独立产物档案。扩展测试最好从空盒/非空盒、Y=-1/0、流动/源分别切状态。出处：`src/main/java/carpet/mixins/ItemStack_stackableShulkerBoxesMixin.java:17`、`src/main/java/carpet/helpers/FertilizableCoral.java:36`、`src/main/java/carpet/mixins/Guardian_renewableSpongesMixin.java:25`、`src/main/java/carpet/mixins/LiquidBlock_renewableBlackstoneMixin.java:30`、`src/main/java/carpet/mixins/LiquidBlock_renewableDeepslateMixin.java:24`。

## 刷怪、怪物上限与空置域测试

`/spawn` 查看生成情况和上限，也有记录、模拟、调试生成速率的分支。`SpawnReporter` 按维度及生物类别收集刻和成功数，测试是服务端统计而非长期历史；模拟结果不是农场实际产量。神殿尸壳、末地城潜影贝、堡垒猪灵是另一路：生成器查询结构时，`SpawnOverrides` 返回非空才替换生成表；`lagFreeSpawning` 则进入自然生成优化实现。扩展时固定维度、类别和观察窗口，分开测试结构内外。出处：`src/main/java/carpet/commands/SpawnCommand.java:42`、`src/main/java/carpet/utils/SpawnReporter.java:58`、`src/main/java/carpet/mixins/ChunkGenerator_customMobSpawnsMixin.java:27`、`src/main/java/carpet/mixins/NaturalSpawnerMixin.java:60`。

## 用假玩家操作农场

`/player <名> spawn` 创建假玩家，再设置移动、视角、使用、攻击等一次、持续或间隔动作；`shadow` 是真人退出后由假玩家接替的另一条路径。假玩家用服务器玩家列表与虚拟连接，动作保存在各玩家的 `EntityPlayerActionPack`，由刻更新而非客户端宏；查不到档案且不允许离线名时创建失败，返回接收命令也不等于异步加入已完成。扩展农场控制器应等待入服，测试同名加入和停止后是否仍按键。出处：`src/main/java/carpet/commands/PlayerCommand.java:51`、`src/main/java/carpet/patches/EntityPlayerMPFake.java:49`、`src/main/java/carpet/patches/EntityPlayerMPFake.java:98`、`src/main/java/carpet/helpers/EntityPlayerActionPack.java:213`。

## 日志和 HUD：长时间观察什么？

用 `/log` 订阅爆炸、抛射物、下落方块、寻路等消息，或持续看 TPS、数据包、颜色计数和怪物上限 HUD。注册表维护玩家订阅，世界逐刻入口驱动 HUD，没订阅不等于事件没发生；`defaultLoggers` 是默认选择而不是存档统计导出。扩展日志先区分一次事件和采样状态，测试退出重连、空订阅和反复切换维度。出处：`src/main/java/carpet/commands/LogCommand.java:29`、`src/main/java/carpet/logging/LoggerRegistry.java:38`、`src/main/java/carpet/CarpetServer.java:105`。

## 性能剖析、测距、方块及 AI 排查

用 `/profile health` 看分区时耗，`/profile entities` 看实体与方块实体；可指定 20–24000 刻，默认 100。采样请求和段起止在服务端剖析器，异步等待与世界刻不是一个指标。`/distance`、`/info`、`/perimeterinfo` 和 `/track` 是测距、方块/实体诊断、周界生成诊断和 AI 跟踪入口。扩展建议把耗时、对象计数和诊断位置一同记下，不从单次报告推断因果。出处：`src/main/java/carpet/commands/ProfileCommand.java:19`、`src/main/java/carpet/utils/CarpetProfiler.java:85`、`src/main/java/carpet/commands/PerimeterInfoCommand.java:27`、`src/main/java/carpet/commands/MobAICommand.java:21`。

## 创造施工、结构方块与世界规则

`/draw` 将几何直接落成方块，不是渲染覆盖；`fillUpdates` 可影响 `/fill` 邻居更新和结构放置链。结构方块的尺寸、忽略块和预览距离是不同规则，不能把预览范围当作可放置上限。创造无碰撞与创造玩家是否加载区块、服务器视距/模拟距也分别处理。施工扩展先用临时世界验证：观察者是否收到更新、回滚是否保留方块实体、客户端预览是否与服务器结果一致。出处：`src/main/java/carpet/commands/DrawCommand.java:129`、`src/main/java/carpet/mixins/FillCommandMixin.java:15`、`src/main/java/carpet/CarpetSettings.java:904`、`src/main/java/carpet/CarpetSettings.java:973`。

## Scarpet 如何从命令进入脚本？

管理员可先用 `/script run` 算表达式，再放 `.sc` 到世界 `scripts` 并 `/script load`；库 `.scl` 仅在允许库的查询中入选。服务端建全局宿主和应用宿主，加载时可选 `global`，应用也可定义命令；规则脚本和内置脚本有单独入口。`run`、`load`、`unload` 另查 ACE 权限；分清模块变量、每玩家状态和应用持久数据，测试重载与命令根名相撞，勿在生产直接下载运行未知应用。出处：`src/main/java/carpet/script/ScriptCommand.java:161`、`src/main/java/carpet/script/ScriptCommand.java:288`、`src/main/java/carpet/script/CarpetScriptServer.java:139`、`src/main/java/carpet/script/CarpetScriptHost.java:965`。

## Scarpet 事件、调度与世界访问

应用实现 `__on_<事件>` 后，宿主识别函数名并挂入事件表；包括全局/分维度刻、区块生命周期、玩家互动、交易与伤害。计划调用由服务器事件队列按刻取出；函数参数数不匹配会报错，不能假定每个事件都可取消。API 另分世界访问、实体、背包、计分板和线程等；建议把读写世界的小步工作放回服务器刻，卸载时撤回应用回调。可读自带事件样例而不必执行：`src/main/java/carpet/script/CarpetScriptHost.java:274`、`src/main/java/carpet/script/CarpetEventServer.java:1370`、`src/main/java/carpet/script/CarpetEventServer.java:1470`、`src/main/resources/assets/carpet/scripts/event_test.sc:2`。

## 形状、贴图、模型及动画时序

`draw_shape` 接收形状、持续刻数与参数；服务器分派形状，客户端 Mixin 按渲染帧用部分刻插值跟随目标，客户端世界刻超过到期刻才清；不要用它当秒表。盒体由线与面程序绘制，另有球、圆柱、标签和物品/方块渲染；归档无独立模型几何文件、UV 展开、骨骼动画或控制器。运行资源只有 512×512 图标，最多像素为暖灰 `#999993`、`#9D9D97`；另两张灰黑 IDE 文档截图分别为 1024×904、1459×994。扩展建议测试同键续时、实体移除、换维度和无 Carpet 客户端。出处：`src/main/java/carpet/script/utils/ShapeDispatcher.java:87`、`src/main/java/carpet/script/utils/ShapesRenderer.java:276`、`src/main/java/carpet/script/utils/ShapesRenderer.java:620`、`src/main/java/carpet/mixins/LevelRenderer_scarpetRenderMixin.java:47`。

## 联机同步和附属模组如何接入？

入服先握手 `HI/HELLO` 再发送规则，服务端按玩家维护已识别连接；版本不符记录警告，不代表客户端扩展结果仍兼容。扩展在 Fabric 初始化器用 `CarpetServer.manageExtension` 注册，按生命周期挂设置、命令、日志和脚本函数，不应靠 Mixin 抢注册；源码有 Carpet Extra 引用注释，未据此认定其所有版本兼容。Fabric 渲染事件的试验钩子未启用，不能当真实注册路径。出处：`src/main/java/carpet/network/ServerNetworkHandler.java:38`、`src/main/java/carpet/CarpetServer.java:56`、`src/main/java/carpet/CarpetSettings.java:219`、`src/main/java/carpet/utils/FabricAPIHooks.java:18`。

## 26.4 对照与原创联动试验

仅此段引用 Fabric `tags/v26.4`（`8ced7f34563541a1d18463237693dcd8f2a476b2`）：构建为 26.4，入口结构相同，声明 Java ≥25、Fabric Loader ≥0.19.5。代码增至 423，语言增至 6，脚本资源增至 22；新增菜单、食物、Brain、区块票据和假玩家刻相关类，不能拿这些文件套回 1.4.147。可设计“农场验收赛”：同一时长让假玩家操作，红/绿地毯重置和查询羊毛计量，日志观察刻时耗，Scarpet 在同维度标示工位；对照冻结后单步、断线和关闭规则，目标分别是计数准确、禁用计数时无丢失、可回原版。出处（仅 26.4）：`gradle.properties:10`、`src/main/resources/fabric.mod.json:37`。

## 尚未覆盖与验证边界

没有逐条执行全部修复和客户端规则，未读尽全部脚本函数、异常、访问接口、翻译及 Mixin 目标；未逐项核对 26.4 行为迁移或外部附属版本组合，也未启动游戏。便于后续补齐的起点是注册清单而非把新增文件自动认作已验证玩法：`src/main/resources/carpet.mixins.json:1`、`src/main/java/carpet/CarpetServer.java:116`。
