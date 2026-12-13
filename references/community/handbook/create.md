# Create / 机械动力

概览：Minecraft 1.21.1，NeoForge，Create 6.0.10（`tags/mc1.21.1-6.0.10`，提交 `ac0c444d9828da3453ae8cc65338e8de063286fb`）。清单只收录该项目的这个正式快照，未收录同项目其他加载器或 26.4；这里不以历史 Forge 版或独立移植版补证。归档构建基线见 `gradle.properties:8`、`gradle.properties:18`。以下均为静态取证，引文相对于归档根目录；扩展和测试是建议，不是已验证的兼容承诺。

索引统计：2,016 个代码文件；玩法包主要是动力 254、物流 219、移动结构 185、铁路 164、装备 141、红石 113、流体 76、装饰 66、蓝图 45、加工 33；另有基础设施 `foundation` 323、`infrastructure` 131、兼容 114、API 88。资源索引含模型 2,762、纹理 1,296、方块状态 643、配方 2,933、标签 183、动画类资源 14；程序动画不由这个动画资源计数衡量。按清单，代码 MIT，原素材保留权利。

## 先从哪里找注册、存档和服务端执行？

`src/main/java/com/simibubi/create/Create.java:116` 注册创造栏、方块、物品、流体、菜单、实体、方块实体、配方、数据组件与包等；`src/main/java/com/simibubi/create/foundation/events/CommonEvents.java:133` 在世界后置 tick 执行移动结构、铁路和物流。客户端是单独的入口；菜单、渲染与发包不等于服务器批准操作。新增机器先决定方块状态、方块实体 NBT、物品组件、世界保存数据各自管什么，再接注册与创造栏；先验证专服不会加载客户端类。

## 水车、锅炉和齿轮怎样组成动力网？

给水车布置流体推动轮边，或让锅炉上的蒸汽引擎接动力轴；创造马达的面板则直接改目标转速。水车用流向和轮运动方向的点积更新流动分数，蒸汽机用罐上锅炉效率更新动力轴，找不到有效罐／轴时不能当作持续供能。轴和齿轮传播转向、比例及来源；负载与容量按网络汇总，启用应力时超限停转，不等于拓扑被删除。扩展动力源先走生成式方块实体接口，分别测试反向并网、拆源、过载后恢复。见 `src/main/java/com/simibubi/create/content/kinetics/waterwheel/WaterWheelBlockEntity.java:122`、`src/main/java/com/simibubi/create/content/kinetics/steamEngine/SteamEngineBlockEntity.java:109`、`src/main/java/com/simibubi/create/content/kinetics/RotationPropagator.java:206`、`src/main/java/com/simibubi/create/content/kinetics/KineticNetwork.java:124`。

## 传送带、漏斗和机械臂怎样交接物品？

用连接器点选两根轴，校验跨度、方向与沿途空间，再接动力；漏斗、斜槽和隧道承担进出与分流。带上堆栈有带内位置和进入方向，由控制端的 `BeltInventory` 推进、保存，不是每一格各有一套库存。放下机械臂前先用它标记取放点；运行时臂在搜索、抓取、投递之间切换，目标不可接收不应跳过缓冲直接销毁物品。新增设备优先接带处理行为或臂交互点类型，测反转、满仓、拆控制端。见 `src/main/java/com/simibubi/create/content/kinetics/belt/item/BeltConnectorItem.java:204`、`src/main/java/com/simibubi/create/content/kinetics/belt/BeltBlockEntity.java:207`、`src/main/java/com/simibubi/create/content/kinetics/mechanicalArm/ArmBlockEntity.java:249`。

## 剪贴板为什么只粘贴了部分设置？

以下剪贴板和带上冲压均据 1.21.1 `ac0c444d9828da3453ae8cc65338e8de063286fb`。手持剪贴板右键复制机器设置，左键粘贴；旁观、潜行或目标不是 SmartBlockEntity 时此路径不处理。行为和方块实体自身都可实现 ClipboardCloneable，按各自键和点击面读写。无复制数据时粘贴早退；客户端模拟读取，服务端实际调用，任一项成功即可提示成功。推论：附属应隔离键名、拒绝不兼容数据，模拟时不改机器；用两个设置仅一个兼容的目标检查部分成功，不依赖整体回滚。见 `src/main/java/com/simibubi/create/content/equipment/clipboard/ClipboardCloneable.java:10-16`、`src/main/java/com/simibubi/create/content/equipment/clipboard/ClipboardValueSettingsHandler.java:111-168,229-296`。

放置后的剪贴板另记编辑者，服务端按内容组件切换书写状态，客户端定期向地址助手提供提示；这些不是机器已接受设置的证明。见 `src/main/java/com/simibubi/create/content/equipment/clipboard/ClipboardBlockEntity.java:40-63,99-114`。

## 压片、搅拌、粉碎和机械合成如何串起来？

带上冲压零速先放行，非零且运行中先扣留，空闲才模拟查方，不查下游空间。持有到进度 120 复查，失配放行；命中则就地转换，非批量多件只处理一件，即使结果为空也可能只留下余料。失速或不再运行会解锁，但前方拥堵仍可挡路；零速步长为零，解锁不重置周期，服务端超过 240 才收尾。见 `src/main/java/com/simibubi/create/content/kinetics/press/BeltPressingCallbacks.java:22-82`、`src/main/java/com/simibubi/create/content/kinetics/press/MechanicalPressBlockEntity.java:149-167,180-186`、`src/main/java/com/simibubi/create/content/kinetics/press/PressingBehaviour.java:166-204,241-245`、`src/main/java/com/simibubi/create/content/kinetics/belt/transport/BeltInventory.java:119-137,151-162,241-262`。

压机从地面掉落物、带上物品或工作盆取料；搅拌机在盆上接动力，盆承担物品／流体输入输出，匹配配方不代表产物有地方放。相向粉碎轮之间由控制方块实体缓存加工物和速度；机械合成器则按相邻格与箭头方向汇聚格阵、检查合成、再尝试插入输出。新增配方先确认机器使用的真实配方类型与最少输入；测试满盆、错格阵、停机后接续。见 `src/main/java/com/simibubi/create/content/kinetics/press/MechanicalPressBlockEntity.java:149`、`src/main/java/com/simibubi/create/content/processing/basin/BasinBlockEntity.java:523`、`src/main/java/com/simibubi/create/content/kinetics/crusher/CrushingWheelControllerBlockEntity.java:98`、`src/main/java/com/simibubi/create/content/kinetics/crafter/MechanicalCrafterBlockEntity.java:507`。

## 风扇与机械手为什么不是同一种加工？

风扇吹或抽过介质时把气流分段为加工类型，能处理掉落物和带上堆栈；无转速清空气流，客户端粒子不代表已换产物。机械手要给它物件、指定朝向与使用/攻击模式，通过假玩家运行对应交互；目标和持物仍需满足原交互条件。加风洗路线先查介质标签，加自动交互先测保护限制、假玩家事件和不能互动的目标。见 `src/main/java/com/simibubi/create/content/kinetics/fan/AirCurrent.java:146`、`src/main/java/com/simibubi/create/content/kinetics/deployer/DeployerHandler.java:120`。

## 为什么同一工序要循环几遍才出成品？

把中间件按配方顺序送过压制、注液、机械手等站点。序列装配先问当前堆栈的下一步是什么，所匹配工序完成后把配方与进度记在中间件数据组件，完成循环才按权重出结果；不是传送带记配方，错站也不能充当该步骤。附属优先数据化，验证不同批次交错、接续存档、乱序与概率副产物。见 `src/main/java/com/simibubi/create/content/processing/sequenced/SequencedAssemblyRecipe.java:76`、`src/main/java/com/simibubi/create/content/processing/sequenced/SequencedAssemblyRecipe.java:113`。

## 泵、罐体、软管和注液器怎样分工？

给机械泵旋转，把罐、管道、软管滑轮或注液器接到合适端口；罐的多方块库存归控制器，泵压形成流动网络，管网先模拟再实际抽取和分发。注液器可在带上暂留兼容物品并耗罐液；错误流体、无能力接口、空源或容量不足不是有效加工。附属罐需跑通带方向的 NeoForge 流体能力，测试拆分罐体、部分容量、多个出口。见 `src/main/java/com/simibubi/create/content/fluids/FluidNetwork.java:184`、`src/main/java/com/simibubi/create/content/fluids/tank/FluidTankBlockEntity.java:375`、`src/main/java/com/simibubi/create/content/fluids/spout/SpoutBlockEntity.java:107`。

## 轴承、活塞、矿车与电梯怎么带走建筑？

用强力胶等连接部件，再由轴承旋转、机械活塞直移、矿车装配或电梯机构升降。装配搜索收集可移动的方块，成功后从世界取出并交给移动实体；结构 NBT、移动行为上下文和装载库存随结构走，解体再按变换放回。不能把组装失败当作部分装配成功，也不能假定任意静态方块实体仍照常 tick。附属活动行为接 `api` 的移动／装载契约，自测跨区块重载、解体和库存不重复。见 `src/main/java/com/simibubi/create/content/contraptions/Contraption.java:236`、`src/main/java/com/simibubi/create/content/contraptions/Contraption.java:1104`、`src/main/java/com/simibubi/create/content/contraptions/AbstractContraptionEntity.java:604`、`src/main/java/com/simibubi/create/api/contraption/storage/item/MountedItemStorageType.java:45`。

## 怎么从两段轨道做出真正能跑的列车？

用轨道选择端点铺弯道，在轨上建站、布转向架和车体后从站台装配。轨道放置计算连接几何，增删轨触发图传播；站台装配后，车辆运行由铁路管理器调度而非靠站台方块逐个推动车厢，管理器加载铁路存档。铺设失败先分清几何不可行与组装不通过。扩展轨材先测曲线、拆轨重建和重启保存。见 `src/main/java/com/simibubi/create/content/trains/track/TrackPlacement.java:128`、`src/main/java/com/simibubi/create/content/trains/track/TrackPropagator.java:87`、`src/main/java/com/simibubi/create/content/trains/station/StationBlockEntity.java:668`、`src/main/java/com/simibubi/create/content/trains/GlobalRailwayManager.java:94`。

## 时刻表、信号、到站条件在哪里生效？

让驾驶者执行时刻表，填目的站和等待条件，并在轨上定位信号边界。列车运行中分别 tick 时刻表和导航；运行状态按出发前、途中、到站后转换，信号方块从所属边界读状态。不能把寻路失败、信号阻挡、等待条件未满足当同一种故障。附属条件测试站名不存在、两车争同区间，以及完成装卸后才发车。见 `src/main/java/com/simibubi/create/content/trains/entity/Train.java:289`、`src/main/java/com/simibubi/create/content/trains/schedule/ScheduleRuntime.java:104`、`src/main/java/com/simibubi/create/content/trains/signal/SignalBlockEntity.java:115`。

## 打包机、库存终端和工厂面板怎样下单？

打包机贴库存；用库存链接接网，在库存终端发请求，工厂面板可按缺货与在途承诺触发补货。链接按频率缓存活动节点并可按红石值排序，红石强度 15 的节点不续期；打包机读取目标库存，包内保存物品及订单上下文。拆包依据目标状态选 `UnpackingHandler`，忙或目标不接收时不能当作交付成功。接附属仓库先模拟后提交，测库存报表与实际到货差异。见 `src/main/java/com/simibubi/create/content/logistics/packagerLink/LogisticallyLinkedBehaviour.java:75`、`src/main/java/com/simibubi/create/content/logistics/factoryBoard/FactoryPanelBehaviour.java:294`、`src/main/java/com/simibubi/create/content/logistics/packager/PackagerBlockEntity.java:364`。

## 包裹如何沿链式输送机找到地址？

接通有动力的链式输送机、安置包裹端口并指定收件地址。输送方块实体区分站内循环与链路在途包裹，tick 驱动路由；端口单独持久化地址筛选与接收标志。满载或不匹配时不要把上链当成已交付。附属路由测试空地址、环路、满载拆链及一地址多端口。见 `src/main/java/com/simibubi/create/content/kinetics/chainConveyor/ChainConveyorBlockEntity.java:102`、`src/main/java/com/simibubi/create/content/logistics/packagePort/PackagePortBlockEntity.java:79`。

## 红石频率、阈值与显示为什么要分开排障？

用两枚物品设置红石链接频率，配同频发射与接收；库存阈值开关把内容比例转成信号，可反转输出。显示链接连接数据来源与显示目标，获取数据时要求两端已加载；它不靠布线传红石强度。网络按世界管理且有限距，显示参数归链接方块实体。扩展新读数从显示源/目标注册入手，测试接收端出距、卸载和不同库存阈值。见 `src/main/java/com/simibubi/create/content/redstone/link/RedstoneLinkNetworkHandler.java:101`、`src/main/java/com/simibubi/create/content/redstone/thresholdSwitch/ThresholdSwitchBlockEntity.java:128`、`src/main/java/com/simibubi/create/content/redstone/displayLink/DisplayLinkBlockEntity.java:109`。

## 蓝图从框选到大炮建造经过什么状态？

用蓝图与笔框选并保存结构，再放置定位；用蓝图炮消耗材料和燃料搭建，可打印清单。客户端框选逻辑与服务端打印分开，炮存打印器和建造状态；缺料、缺燃料、位置未加载要当成各自的暂停边界。扩展方块先查放置材料与方块实体/NBT 规则，不要把客户端预览当作已放置。见 `src/main/java/com/simibubi/create/content/schematics/client/SchematicAndQuillHandler.java:207`、`src/main/java/com/simibubi/create/content/schematics/cannon/SchematicannonBlockEntity.java:237`、`src/main/java/com/simibubi/create/content/schematics/cannon/SchematicannonBlockEntity.java:289`。

## 工具箱、背罐与拟态方块保存什么？

工具箱把选定分隔仓绑定到玩家快捷栏，由箱端 tick 更新，不能把快捷栏槽当作独立无限库存；背罐的使用动作从装备堆栈中检查并扣空气。拟态块用合规方块提供表面材质，扳手可改方向等状态；真实块形与材质状态分别管理，不是替换成完整材质块。不共用三个系统的存档模型，分别测试远离工具箱、空罐、材质不接受或拆除返还。见 `src/main/java/com/simibubi/create/content/equipment/toolbox/ToolboxBlockEntity.java:318`、`src/main/java/com/simibubi/create/content/equipment/armor/BacktankUtil.java:75`、`src/main/java/com/simibubi/create/content/decoration/copycat/CopycatBlock.java:163`、`src/main/java/com/simibubi/create/content/decoration/copycat/CopycatBlockEntity.java:193`。

## 新世界的矿物、配方和进度从哪里来？

在新生成区块挖矿，世界生成区分特征类型、配置特征、放置特征；注册配方类型不等于数据包已有配方，进度也有独立的数据生成。改生成权重先查放置配置及世界配置，不预期旧区块重生成；补配方用自有命名空间与相应标签，检查重载和配方可见性。见 `src/main/java/com/simibubi/create/infrastructure/worldgen/AllFeatures.java:16`、`src/main/java/com/simibubi/create/infrastructure/worldgen/AllPlacedFeatures.java:33`、`src/main/java/com/simibubi/create/AllRecipeTypes.java:132`、`src/main/java/com/simibubi/create/foundation/advancement/AllAdvancements.java:700`。

## 压机的模型、材质和动作怎样对齐？

轴模型从 `[6,0,6]` 到 `[10,16,10]`，侧面 UV `[6,0,10,16]`，轴端 `[6,6,10,10]`。压头杆首段自 `[5.995,4,6]` 到 `[10.005,14,10]`，东西面 UV `[6,6,10,16]`。归档 PNG 实测压头、杆、轴侧和传送带均为 16×16；非透明像素高频色分别为深灰 `#383838`、灰 `#707070`、灰绿 `#626662`、深棕灰 `#2C2924`。压机匹配后启动，逻辑进度在 `CYCLE=240` 的中点 120 对地面/盆执行压制，真实服务器模式下客户端到中点等包；进度步长不是每游戏 tick 固定加一。渲染按局部 tick 插值并沿负 Y 移压头，不自行授予产物。自制同类零件先定 UV 与行程，再做不同 RPM、跨中点和虚拟场景测试。见 `src/main/resources/assets/create/models/block/shaft.json:12`、`src/main/resources/assets/create/models/block/mechanical_press/head.json:10`、`src/main/java/com/simibubi/create/content/kinetics/press/PressingBehaviour.java:171`、`src/main/java/com/simibubi/create/content/kinetics/press/PressVisual.java:39`。

## 如何做 Ponder 教学和兼容附属？

从可思索物品打开 Ponder，场景插件注册标签、文本与按物品组织的故事板；录独立教学场景，不把演示操作当真世界动作。归档基线用 Ponder 1.0.82、Flywheel 1.0.6；JEI 插件注册类别及配方，Curios 和物品整理器有安装条件入口，客户端另有 Sodium/FTB 条件入口，也有 ComputerCraft 支持。附属先用配方、标签等数据边界，再核注册接口，并做无可选模组启动的检查设计；这些入口不能证明所有版本组合运行正常。见 `src/main/java/com/simibubi/create/infrastructure/ponder/AllCreatePonderScenes.java:71`、`src/main/java/com/simibubi/create/compat/jei/CreateJEI.java:335`、`src/main/java/com/simibubi/create/Create.java:152`、`src/main/java/com/simibubi/create/CreateClient.java:87`。

## 原创玩法：能否做一条按库存启停的补给线？

建议用库存阈值停启加工，按地址打包，铁路把补给送往不同站；以「计划单、实发包、在途包、实际入库」分别计数，不写一条全局成功标志。先造单产地单终点基准，再加入满仓、断电、错址、断轨、保存退出、重入换向，观察是否守恒、恢复后是否重复交付；这只是测试设计，未运行。将规则接在请求与交付两处，不从动画推断成功。参考 `src/main/java/com/simibubi/create/content/logistics/stockTicker/StockTickerBlockEntity.java:134`、`src/main/java/com/simibubi/create/content/logistics/packager/PackagerBlockEntity.java:385`。

**未逐一读完或实测**：各装饰与装备变种、全部世界生成/进度数据、移动碰撞与数据同步限额、铁路跨维和完整寻路实现、全部兼容钩子、每套模型/纹理/场景；未测任何加载器、专服或附属组合，清单中也没有本项目 26.4 或其他加载器对照快照。
