# AnvilCraft / 铁砧工艺

概览：以清单的 Minecraft **1.21.1 / NeoForge / 1.6.0** 条目为主，归档为 `tags/1.6.0`，提交 `fec2f2000b826b5d53a68440addee3460994ba79`。开发版本目录确为 Minecraft 1.21.1、NeoForge 21.1.238（`gradle/libs.versions.toml:2`），但归档的运行声明写的是不含 1.21.1 的 `[1.21,1.21.1)`（`gradle.properties:20`），资源脚本会传递该范围（`gradle/scripts/resources.gradle:15`）。下文按源码描述行为；原样打包能否加载、发行包能否运行均待单独验证。清单与归档未见 Fabric 或独立 Forge 发行证据。26.4 另为 `heads/releases/26.4/1.6`、`32111936ddebf5cf24136c21834f408444af019f`、NeoForge beta `26.4-1.6.1+build.3214`；该归档的范围为 `[26.4,26.5)`，并已单列配方序列器注册，与主版本分开追踪。

索引口径：主归档有 2709 个代码条目，主要聚在方块（193）、Mixin（124）、网络（111）、方块实体（106）、物品（83）等包；有 3244 个配方、433 个标签、419 个方块状态、1788 个模型、1464 个纹理和 60 个动画条目，按文件统计，含生成资源，同一玩法可对应多个文件。以下行号均去掉归档首层；扩展与测试建议未运行。清单标注代码 LGPL-3.0-only，非代码资产默认保留权利。

## 铁砧怎么把方块砸成新材料？

把圆石放在落砧落点下方，可以做圆石→砂砾→沙子的两段工序。原版下落实体在落地注入发布 `OnLand`，砸碎方块、压缩、涂抹、打印等使用各自的配方类型；物品碾碎与冲压命中对应台面时，会给台面分别传入 20、8 刻的执行反馈。配方直接匹配落点处的世界方块、物品或相应标签，无需玩家合成格；标签或落点不匹配就不执行该配方。新增工序优先做数据包，并给相邻两段各测一次不匹配输入。`src/main/java/dev/dubhe/anvilcraft/mixin/FallingBlockEntityMixin.java:442`、`src/main/java/dev/dubhe/anvilcraft/data/recipe/BlockCrushRecipeLoader.java:11`、`src/main/java/dev/dubhe/anvilcraft/event/InWorldRecipeEventListener.java:53`

## 铁砧锤能代替落砧吗？

主手锤模拟砸击时，服务端直接构造虚拟落砧，无需发射实体，对受击格上方发布 `OnLand`，使用玩家的下落距离，有 5 刻冷却并消耗一点耐久。右键先尝试火箭跳，再检查交互和建造权限；蹲右键走拆除，普通右键优先菜单和方块交互，再交给锤的改向逻辑。扩展锤操作时保留权限检查和原交互优先级。`src/main/java/dev/dubhe/anvilcraft/item/AnvilHammerItem.java:219`、`src/main/java/dev/dubhe/anvilcraft/item/AnvilHammerItem.java:288`

## 高速落砧怎样按碰撞速度匹配配方？

高速落砧撞上目标走 `CollisionBlock`：取消、客户端或未过全局速度门槛不处理，幽灵轨道炮砧直接丢弃。服务端从配方管理器读取碰撞配方，按砧状态、目标状态及方块实体、速度筛选，优先较高门槛；命中可消耗砧并散出概率产物。普通标签铁砧高速未匹配时有游戏内爆炸回退。建议给同一靶方块设计互不重叠的速度档，并验证恰等于全局阈值不会触发。`src/main/java/dev/dubhe/anvilcraft/event/FallingBlockCollisionEventListener.java:47`、`src/main/java/dev/dubhe/anvilcraft/event/FallingBlockCollisionEventListener.java:93`

## 大炼药锅与鱼缸如何做流体工艺？

把液体和材料放进容器再以配方指定的方式触发；大锅有巨型落砧入口，流体加工先检验并保存快照，再提交或回滚，实扣量以提交结果为准。鱼缸把鱼、液体和输入输出槽放在方块实体里；加工会留存输入快照，使同物品催化产物回到输入，开启出口才尝试排出。经验流体修补和熔岩重铸另走服务器刻。建议测试满产物槽时，液体与催化剂都不重复扣除。`src/main/java/dev/dubhe/anvilcraft/block/entity/LargeCauldronBlockEntity.java:577`、`src/main/java/dev/dubhe/anvilcraft/block/entity/LargeCauldronBlockEntity.java:1567`、`src/main/java/dev/dubhe/anvilcraft/block/entity/FishTankBlockEntity.java:405`、`src/main/java/dev/dubhe/anvilcraft/block/entity/FishTankBlockEntity.java:568`

## 溜槽怎么接容器、筛选和溢流？

放置时先对齐输入与输出面，再装接收容器。方块实体在冷却到期后优先向输出面的物品处理器转移，只有未发现接收处理器时才尝试往无碰撞空隙丢物，并限制同类掉落数量；未正常输出再尝试溢流，输入另查源端或吸取掉落物。NeoForge 暴露的也是带侧向的槽面。扩展时用侧面能力，比较堵墙、满箱、空气三种情形，重点检查满箱仍有接收处理器的分支。`src/main/java/dev/dubhe/anvilcraft/block/entity/BaseChuteBlockEntity.java:149`、`src/main/java/dev/dubhe/anvilcraft/block/entity/BaseChuteBlockEntity.java:228`、`src/main/java/dev/dubhe/anvilcraft/event/CapabilitiesEventListener.java:59`

## 用落砧驱动吞方块和传送门转化

调整方块吞噬器的朝向，再让铁砧落击；服务器按下落距离算吞噬范围，上限四格，触发标志存在方块状态里，调度 4 刻后处理；朝下越出建造高度不会执行吞噬。另一条链是让下落方块穿门：服务器用门类型和实体状态配配方，再查兼容默认值，更新实体方块状态及其数据副本；幽灵砧直接丢弃，无匹配或受禁用标签约束则不转化。扩展时分别测试落击吞噬的最低建造高度限制和穿门转化前后的方块实体数据。`src/main/java/dev/dubhe/anvilcraft/anvil/BlockDevourerBehavior.java:16`、`src/main/java/dev/dubhe/anvilcraft/event/PortalEventListener.java:27`

## 仓储端口、上传器与终端是什么分工？

先给端口布置唯一能连到的仓储核心。未标记时持物右键可标记并放入一组，同物品双击批量存入，左键取出、潜行改变取出模式；取空后的同次按住仍受挖掘拦截。端口本地缓冲只在有核心处理器时合并，UUID 指向主世界 `DimensionDataStorage` 中的共享库存，客户端只是副本。上传器也按存储 ID 推送；终端应读写同一份共享库存。可扩展分类或端口面，验收双核心歧义、卸载和跨维重连。`src/main/java/dev/dubhe/anvilcraft/block/entity/StoragePortBlockEntity.java:338`、`src/main/java/dev/dubhe/anvilcraft/block/entity/StoragePortBlockEntity.java:505`、`src/main/java/dev/dubhe/anvilcraft/block/entity/HyperdimensionUploaderBlockEntity.java:87`、`src/main/java/dev/dubhe/anvilcraft/saved/storage/Storages.java:41`

## 交易站如何区分玩家与村民交易？

站主设置供货、求购过滤和允许对象；玩家持求购物交互，服务端验证启用状态、过滤与数量。玩家交易必须只有一种供货类型，站内缺货、支付不足或收货空间不够都会使交易失败；村民另有报价匹配和模拟执行。库存、过滤及权限随方块实体保存。增加新报价规则时保留先算可行、后改双方库存的顺序。`src/main/java/dev/dubhe/anvilcraft/block/entity/TradingStationBlockEntity.java:159`、`src/main/java/dev/dubhe/anvilcraft/block/entity/TradingStationBlockEntity.java:278`、`src/main/java/dev/dubhe/anvilcraft/block/entity/TradingStationBlockEntity.java:417`

## 发电、储能与红石为何要分开排查？

用发电端、输电节点和机器组成电网，可用储能缓冲负载。运行态电网按维度世界时间的间隔刷新；有余电给储能充电，欠供先累计储能可输出量，达到需求才实际抽取。红石线则由另一网络管理器做拓扑更新、电平重算和区块同步，电平与电网功率分别计算。扩展负载优先接电力组件，扩展红石端子应测拆线、跨区块和重新跟踪。`src/main/java/dev/dubhe/anvilcraft/api/power/PowerGrid.java:123`、`src/main/java/dev/dubhe/anvilcraft/block/RedstoneWireNetworkManager.java:884`、`src/main/java/dev/dubhe/anvilcraft/block/RedstoneWireNetworkManager.java:1077`

## 加热器的红石开关、模型与火光动画

把加热器接入电网并让工位处在有效热源范围；邻居红石使 `POWERED` 置真，这里反而停取电、撤销热源。方块状态保存供电控制，热源由管理器登记。亮态模型继承加热器几何；主体从 `[0,2,0]` 到 `[16,10,16]`，四侧 UV `[0,6,16,14]`，内缩顶框厚 2，正反面使用倒置 UV。侧光纹理是 16×32 的两帧竖条，以炭灰 `#444649`、深灰 `#313439` 为主，点缀锈橙与暖棕；`.mcmeta` 每帧 20 刻、开启插值，循环约 40 刻；服务端独立计算加工时间。自制热源建议保留几何和 UV 对位并另制贴图。`src/main/java/dev/dubhe/anvilcraft/block/entity/HeaterBlockEntity.java:55`、`src/main/resources/assets/anvilcraft/models/block/heater.json:13`、`src/main/resources/assets/anvilcraft/models/block/heater_lit.json:3`、`src/main/resources/assets/anvilcraft/textures/block/heater_lit.png.mcmeta:2`

## 激光器、棱镜与接收器如何串联？

将激光发射面朝向目标，用光路部件改变路径或对准接收器读出。发射器方块实体按发射方向、光束部件和射程求受照点；射程被改为非正值时撤销旧照射并将等级归零。变更包发给跟踪区块的玩家，用于渲染方块实体算出的照射结果。可设计在同一条光路上交替放置遮挡与接收器，验证旧目标清空，再接照射配方。`src/main/java/dev/dubhe/anvilcraft/block/entity/BaseLaserBlockEntity.java:235`、`src/main/java/dev/dubhe/anvilcraft/block/entity/BaseLaserBlockEntity.java:256`、`src/main/java/dev/dubhe/anvilcraft/block/entity/LaserReceiverBlockEntity.java:36`

## 自动附魔、护符与随身容量如何工作？

自动附魔台接电并放入装备，按材料走随机、引物或液态魔咒模式；无电、红石关闭或无输入时不工作，引物和液态模式打开菜单还会暂停。库存与加工状态由方块实体保存。护符只从主副手、口袋和护符盒组件收集，空盒组件直接略过。扩展时由护符事件或新附魔规则判定效果，渲染层显示结果。`src/main/java/dev/dubhe/anvilcraft/block/entity/AutoEnchantingTableBlockEntity.java:269`、`src/main/java/dev/dubhe/anvilcraft/block/entity/AutoEnchantingTableBlockEntity.java:750`、`src/main/java/dev/dubhe/anvilcraft/event/AmuletEventListener.java:17`

## 捕蟹笼怎样积累产物？

把笼放在邻接至少三格水的位置，等随机刻累积；`FISHING` 是方块状态，最多 15，也是比较器读数，积满所需时间随随机刻变化。空手交互由服务端按累积层数分批请求战利品表、每五层另发蟹钳，产物在笼上方生成后计数归零。扩展水域产物优先改战利品表，借三水面/两水面及四层/五层对照验证阈值。`src/main/java/dev/dubhe/anvilcraft/block/CrabTrapBlock.java:85`、`src/main/java/dev/dubhe/anvilcraft/block/CrabTrapBlock.java:124`

## 蓝图、扫描和建造杖在哪一步扣材料？

扫描器有红石扫描入口；用蓝图选择位置和图样后，建造杖的预览仅规划，实际提交在服务器。提交先拦截退款未完成、超方块上限和受阻格，再按组预留材料；多方块和拴绳实体还需处理关联关系。建议用门、流体、栓绳和受保护目标组成小蓝图，分别比较预览、放置、撤销及退款。`src/main/java/dev/dubhe/anvilcraft/block/entity/StructureScannerBlockEntity.java:392`、`src/main/java/dev/dubhe/anvilcraft/building/BuildingRodService.java:241`、`src/main/java/dev/dubhe/anvilcraft/building/BuildingRodService.java:829`

## 天体锻造砧怎么搜天体和部署巨构？

按砧位组合投料，或给种子槽放种子，在锻造砧中开始搜索。服务端先判是否有可匹配天体并检查供电，捕获种子快照、清空旧结果、倒计时，归零匹配；断电会停止、解锁并同步状态。核心方块实体负责保存，建巨构另有接口扫描、材料和部署入口。新增天体演化轨迹优先沿资源重载入口并测搜到一半断电、存档再载入。`src/main/java/dev/dubhe/anvilcraft/block/entity/CfaSearchController.java:39`、`src/main/java/dev/dubhe/anvilcraft/block/entity/CfaSearchController.java:75`、`src/main/java/dev/dubhe/anvilcraft/block/entity/CelestialForgingAnvilBlockEntity.java:1017`、`src/main/java/dev/dubhe/anvilcraft/block/entity/CelestialForgingAnvilBlockEntity.java:1526`

## 怎样去月球，方尖碑又能做什么？

在符合升空时机（普通天空看午夜窗口，特殊天空看月亮过顶）时，把末影珍珠向上送到高度及速度门槛。服务端只受理特定维度与有效玩家，要搜到安全落点且未被事件取消才传送；返程珍珠另查发射标识。月球方尖碑主手右键可在确认窗口内两次触碰回重生点，同刻重复不算；其他维度通常发提示。可做临界高度、传送被取消、重生点失效三组回归。`src/main/java/dev/dubhe/anvilcraft/event/MunTravelEventListener.java:77`、`src/main/java/dev/dubhe/anvilcraft/event/MunTravelEventListener.java:123`、`src/main/java/dev/dubhe/anvilcraft/event/TheMonolithEventListener.java:120`

## 配方、菜单、网络和存档怎么分层？

开菜单或重载数据包后，通过服务端机器状态核对执行结果。主类集中注册物品、方块实体、菜单、配方和组件；包经版本化注册器挂接，服务端重载在游戏执行器刷新恒星轨迹与配方缓存。世界级库存归 `SavedData`，实体附加数据另经注册，物品个体数据由组件持有。接新数据时分别验新存档、旧存档重载和仅看客户端时的状态差异。`src/main/java/dev/dubhe/anvilcraft/AnvilCraft.java:102`、`src/main/java/dev/dubhe/anvilcraft/AnvilCraft.java:190`、`src/main/java/dev/dubhe/anvilcraft/AnvilCraft.java:199`、`src/main/java/dev/dubhe/anvilcraft/init/ModDataAttachments.java:24`

## 联机看图鉴与附属兼容应接哪一层？

JEI 有配方类别、催化物和转移入口，EMI 有自己的注册入口，Jade 提供大锅/鱼缸加工、仓储、电网等提示；自动抽取权限另查对应面的能力接口。Curios 存在才装通用钩子，可识别饰品位铁砧锤和额外护符来源。元数据亦声明 Patchouli、GuideME、Curios 附属及 Delta 条目；同装时按具体版本组合验证启动。扩展优先配方数据和侧向能力，客户端显示与加载器依赖分别测试。`src/main/java/dev/dubhe/anvilcraft/integration/jei/AnvilCraftJeiPlugin.java:314`、`src/main/java/dev/dubhe/anvilcraft/integration/emi/AnvilCraftEmiPlugin.java:22`、`src/main/java/dev/dubhe/anvilcraft/integration/jade/AnvilCraftJadePlugin.java:72`、`src/main/java/dev/dubhe/anvilcraft/AnvilCraft.java:152`、`src/main/resources/META-INF/neoforge.mods.toml:115`

## 把这些功能串起来，可以怎样测试？

原创方案（未运行）：在碾碎台上用骨头制骨粉，汇集物品产物后用溜槽送入标记骨粉的仓储端口。先记录每次有效配方的六份产出，再分别切换空箱、满箱和堵墙，最后断开唯一仓储核心并重开区块，核对地上物、缓冲和仓储合计无丢失或重复。另设同电网的加热器作红石停机对照，断电后分别核对加热器和落砧的运行状态。`src/main/java/dev/dubhe/anvilcraft/data/recipe/ItemCrushRecipeLoader.java:45`、`src/main/java/dev/dubhe/anvilcraft/block/entity/BaseChuteBlockEntity.java:149`、`src/main/java/dev/dubhe/anvilcraft/block/entity/StoragePortBlockEntity.java:530`

## 尚未逐项核对什么？

未逐件展开食物/罐装、住民职业、琥珀生物、装备与能量武器、磁力、各管路部件、后期巨构全部阶段、区块生成、每类战利品和进度；也未逐个验证多方块适配器、保存迁移、Iris 等渲染兼容，以及全部生成数据与资源覆盖。26.4 只核对版本声明和注册差异，未逐功能比对；未执行上游代码、启动客户端或验证发行包。注册入口可作为补读目录：`src/main/java/dev/dubhe/anvilcraft/AnvilCraft.java:102`、`src/main/java/dev/dubhe/anvilcraft/init/registry/ModRegistries.java:56`。
