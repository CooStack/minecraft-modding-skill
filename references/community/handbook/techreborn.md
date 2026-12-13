# Tech Reborn / 科技复兴

概览：本文以 Minecraft Java **1.21.1、Fabric、Tech Reborn 5.11.19** 为准，发布标签提交 `2a5cd9573e0e9f81c93b49e3683e90a68804eb6f`，Yarn `1.21.1+build.1`。同一归档含 RebornCore；下文相对路径不含归档首层。索引按文件种类列出 523 个代码文件、597 份配方、87 份标签、154 份方块状态、517 份模型、951 张纹理和 133 份动画元数据。主体包按发电、电缆、机器、储存、装备和世界生成组织；核心库提供事务式能量、配方执行、界面、配置、网络和多方块设施。以下为静态核查，未启动客户端。

## 两个版本和加载器怎么区分？

1.21.1 的 Fabric 主入口 `TechReborn` 先装配置再注册内容，之后接入数据组件、负载、战利品和世界生成；客户端和 REI 是独立入口。RebornCore 对机器暴露 `FluidStorage.SIDED`、对电力方块实体暴露 Team Reborn `EnergyStorage.SIDED`。1.21.1 归档声明 Fabric Loader ≥0.15.11、Team Reborn Energy ≥4.1.0；清单未列 Forge、NeoForge 或 Quilt 发布，不据此断言其他环境一定不能运行。**26.4 单独对待**：6.3.0 提交 `6c8932be879323b08aebef45b39c689c968f825d` 为 Fabric，声明 Loader ≥0.20.1、Energy ≥5.0.0，另有 JEI 与 REI common 入口；不是本文接口基线。扩展时按游戏版本分别锁发布、映射和入口。证据：`src/main/resources/fabric.mod.json:15`、`src/main/java/techreborn/TechReborn.java:64`、`RebornCore/src/main/java/reborncore/RebornCore.java:129`；26.4 同名 `src/main/resources/fabric.mod.json:22`。

## 开局去哪里找矿、原油和橡胶？

去新生成的区块找资源：矿物按各矿物放置特征及生物群系选择器加入地下矿物阶段；橡胶树补丁进入森林、针叶林和沼泽，油湖进入主世界湖泊阶段，三类生成都有配置开关。见有树脂的侧面再用树脂采集器；电动版入口还要求储能大于 20。树脂有无、朝向及可否再生是原木方块状态；错面不采，关闭生成不会替换既有地形。想增加产地，改放置特征与相应选择器，并测试旧区块不受影响。`src/main/java/techreborn/world/WorldGenerator.java:83`、`src/main/java/techreborn/blocks/misc/BlockRubberLog.java:112`、`src/main/java/techreborn/blocks/misc/BlockRubberLog.java:134`。

## 第一台发电机怎么出电？

给固体燃料发电机放可燃物，普通熔炉燃料按燃时除以四换算，燃烧状态由本机管理；用太阳能板则先看头顶、维度天光、昼夜和天气，别把外观亮度等同于可发电条件。风机、水车、避雷针、龙蛋虹吸是独立发生器，不共享太阳能判定。扩展另一台环境发电机时，把取样条件和输出速率分开，先做无遮拦与遮挡、空缓冲与满缓冲对照。`src/main/java/techreborn/blockentity/generator/basic/SolidFuelGeneratorBlockEntity.java:75`、`src/main/java/techreborn/blockentity/generator/SolarPanelBlockEntity.java:113`。

## 流体燃料如何变成持续电力？

把对应燃料送入柴油机、燃气轮机、半流质、热力或等离子发电机的罐体；各机的配方类型独立。基类按罐内流体更新匹配，用每刻电量、每桶能量和流体单位推算消耗；先成功加电，才累计应扣流体，整数原始单位到量再扣。错燃料、空罐或无储能余量时不应照常产出。自定义燃料优先补对应配方，测试小数扣量、换燃料与满电停转。`src/main/java/techreborn/init/ModRecipes.java:63`、`src/main/java/techreborn/blockentity/generator/BaseFluidGeneratorBlockEntity.java:102`。

## 电缆能直接混接吗，变压器如何找对面？

先接同传输率的线材，再按变压器朝向和工作模式对准输入输出。线缆方块实体缓存邻接能源接口；服务器按 tick 标记遍历同速线网，对候选端点试算，真正转移用事务提交并按线速限制分配。不同速率的相邻线不纳入同一次遍历，变压器换模式后面向判定随之互换；线缆伪装另存为方块状态数据，不能用外观辨认速率。扩展时测试环路、满端口和侧向接错，核对源汇电量差。`src/main/java/techreborn/blockentity/cable/CableTickManager.java:109`、`src/main/java/techreborn/blockentity/cable/CableTickManager.java:141`、`src/main/java/techreborn/blockentity/transformers/TransformerBlockEntity.java:84`。

## 电池与储电箱怎么用，跨维度电量存在哪？

有输入输出面之分的储电箱先调朝向，再按电池送入槽或充电槽操作；储电箱 tick 分别调用 `discharge(0)`、`charge(1)`，底层以物品能源接口和本机缓冲转移。AESU、LESU 与其他分级设备不等价。IDSU 方块拿所有者标识查共享能量，数值保存在服务器**主世界**的持久状态，分玩家保存，不是每块各存一份；不同所有者不应共享。扩展建议：分别测试异维同主、异主同维及重启，别用共有静态计数代替存档。`src/main/java/techreborn/blockentity/storage/energy/EnergyStorageBlockEntity.java:70`、`src/main/java/techreborn/blockentity/storage/energy/idsu/InterdimensionalSUBlockEntity.java:68`、`src/main/java/techreborn/blockentity/storage/energy/idsu/IDSUManager.java:53`。

## 从燃料炉到通用加工线，卡在哪一环？

提取机（1.21.1 `2a5cd9573e0e9f81c93b49e3683e90a68804eb6f`）槽 0 输入、1 输出、2 供电。红石禁加工时不更新加工器，物品进出另判。选方查容量，推进中途输出堵塞仍能扣电至到期；最后一次扣电只增刻数。下次允许更新时复查材料、容量和 onCraft，零余电也能交货。堵塞或钩子拒绝保留到期状态；库存标脏并发现缺料才重置，每 20 次更新强制标脏。非空槽合并要求同物同组件，不能把 useTags 当作同标签替代；fitStack 没有成功返回值，调用后即耗料，不提供写入后确认。建议测零余电解堵，勿用 ACTIVE 判断交货。`src/main/java/techreborn/blockentity/machine/tier1/ExtractorBlockEntity.java:44-55`、`RebornCore/src/main/java/reborncore/common/blockentity/MachineBaseBlockEntity.java:195-200`、`RebornCore/src/main/java/reborncore/common/recipes/RecipeCrafter.java:132-233,258-300,326-358`、`RebornCore/src/main/java/reborncore/common/util/ItemUtils.java:51-65`

铁炉、铁合金炉走专用炉类；有工业电力后，可按用途接电炉、磨粉机、提取机、压缩机，再扩到熔合、装配、卷板、拉丝、电解、离心和罐装。不要把机器之间的槽位当成通用约定：各机注册自己的类型和槽位，通用 `RecipeCrafter` 匹配尺寸化原料、检查机器约束与输出空间，有足额能量时才推进刻数；加工完成也重新检查输出。输入、产物和缓冲归方块实体。新增加工品优先补类型对应的配方，测试差一个原料、输出满栈、加工中断电。`src/main/java/techreborn/init/ModRecipes.java:56`、`RebornCore/src/main/java/reborncore/common/recipes/RecipeCrafter.java:160`、`RebornCore/src/main/java/reborncore/common/recipes/RecipeCrafter.java:191`。

## 如何自动合成、回收和开废料盒？

在自动合成台排出合成形状，使用预览检查结果，再决定是否锁定；它缓存上次匹配，但会再验证原版合成输入，不匹配时重查合成配方。回收机用专用执行器找回收配方，并按配置随机决定是否产废料，投入成功不代表必有产物；废料盒与开盒机另有专用配方/执行器，别把两次随机流程当固定比例。扩展建议用可控随机源测试无产出分支，并为带回桶等剩余物的合成做槽位回归。`src/main/java/techreborn/blockentity/machine/tier1/AutoCraftingTableBlockEntity.java:101`、`src/main/java/techreborn/recipe/RecyclerRecipeCrafter.java:50`、`src/main/java/techreborn/recipe/RecyclerRecipeCrafter.java:90`、`src/main/java/techreborn/init/ModRecipes.java:56`。

## 为什么大型机器拼好了却不工作？

从控制器位置和朝向核对结构；工业磨粉机的结构是基础机壳顶底、进阶机壳中层环与水中心，机器另有独立 16 桶罐体，结构中的水不能替代配方流体。工业高炉除结构外还取连接机壳的热量；工业锯木机、蒸馏塔、内爆压缩机、真空冷冻机各走专用类，不能套磨粉机尺寸。结构条件与罐体持久状态分别核查。扩展时把同一结构描述用于验证与预览，测试拆块、转向和重新载入。`src/main/java/techreborn/blockentity/machine/multiblock/IndustrialGrinderBlockEntity.java:55`、`src/main/java/techreborn/blockentity/machine/multiblock/IndustrialGrinderBlockEntity.java:70`、`src/main/java/techreborn/blockentity/machine/multiblock/IndustrialBlastFurnaceBlockEntity.java:91`。

## 聚变与物质生产能串成什么流程？

聚变控制电脑设置线圈尺寸，控制器限制在 6 与配置上限之间；结构、供料、启动储能都要检查，启动分支用严格大于配方启动能源的阈值。物质制造机走另一条累积路线，需按能量换算放大进度；流体复制机匹配专用配方，产物进自身可持久化罐体，再填容器。三者不是一台机的三个阶段。扩展可做能源剩余转物质的整合路线，分别测试启动恰等阈值、扩容后余量、罐满及容器输出拥塞。`src/main/java/techreborn/blockentity/machine/multiblock/FusionControlComputerBlockEntity.java:101`、`src/main/java/techreborn/blockentity/machine/multiblock/FusionControlComputerBlockEntity.java:289`、`src/main/java/techreborn/blockentity/machine/tier3/MatterFabricatorBlockEntity.java:116`、`src/main/java/techreborn/blockentity/machine/multiblock/FluidReplicatorBlockEntity.java:85`。

## 自动采集方块、树脂和流体怎么办？

破坏器、放置器朝向目标再供电；破坏器处理器维护目标、进度与输出受阻、被中断、红石暂停等状态，不把破坏和掉落当无条件动作。树脂盆找到有树脂的原木后清树脂状态，缓存再尝试向下方库存转入；泵按界面深度与半径迭代位置，扫描耗尽会停；排液器按间隔尝试处理正上方流体源或水炼药锅，先检查内部罐。扩展应做“扫描后被改块”“输出堵塞”和“有效流体源不足”的测试。`src/main/java/techreborn/blockentity/machine/tier0/block/blockbreaker/BlockBreakerProcessor.java:138`、`src/main/java/techreborn/blockentity/machine/tier1/ResinBasinBlockEntity.java:120`、`src/main/java/techreborn/blockentity/machine/tier2/PumpBlockEntity.java:191`、`src/main/java/techreborn/blockentity/machine/misc/DrainBlockEntity.java:57`。

## 仓储怎么避免混货或卡罐？

物品存储单元看锁定样本和输入兼容性，内部大库存与可访问输出槽分离，计量包含两处，服务器 tick 将库存补到输出。流体罐在容器槽尝试先倒入、再灌装，罐体随方块实体存档；创造版本有特殊补量/处理，不能据此判断生存机容量。扩展误入分拣线时先测试锁错物品、满罐、空输出槽与箱内物品的计数守恒。`src/main/java/techreborn/blockentity/storage/item/StorageUnitBaseBlockEntity.java:108`、`src/main/java/techreborn/blockentity/storage/item/StorageUnitBaseBlockEntity.java:250`、`src/main/java/techreborn/blockentity/storage/fluid/TankUnitBaseBlockEntity.java:96`。

## 温室与钓鱼站怎样持续运作？

温室按控制器方向向后找中心，有电时周期扫描，合法结构影响生长加速；每 20 tick 触发工作周期，升级可增加循环。钓鱼站要在工作面前放静止水源，服务器到间隔才取原版钓鱼战利品，成功插入时扣电；不需要玩家反复抛竿。两机的作业取决于局部方块与库存，不是全区块产物。可设计“集雨温室”配套，分别测试转向、流水替代静水和输出满仓。`src/main/java/techreborn/blockentity/machine/tier1/GreenhouseControllerBlockEntity.java:203`、`src/main/java/techreborn/blockentity/machine/tier2/FishingStationBlockEntity.java:100`。

## 电梯、发射台和区块加载器如何配合？

按上下层布置电梯，让玩家触发电梯上下行逻辑；位移走目标位置检查，不应把任意空中位置当落点。发射台选档供电，按间隔检测台面上方实体，红石许可、能量严格超过档位成本且有目标才加竖直速度。区块加载器放置时记所有者，按配置限半径，由核心管理器加票据并在清理时移除；它不是玩家传送装置。扩展建议逐项测挡住落点、能源临界值和拆除后票据回收。`src/main/java/techreborn/blockentity/machine/tier1/ElevatorBlockEntity.java:139`、`src/main/java/techreborn/blockentity/machine/tier2/LaunchpadBlockEntity.java:109`、`src/main/java/techreborn/blockentity/machine/tier3/ChunkLoaderBlockEntity.java:87`。

## 电动工具与纳米、量子套装如何用电？

先充电再下矿：钻头在有足够能量且工具适用时才给出通电挖掘性能，采掘逻辑再扣本物品栈的电。电锯、冲击钻与多功能工具各有自己的类。纳米夜视要启用并扣电；量子套装按部件分担水下呼吸、夜视、飞行、灭火、冲刺等能力，飞行受配置和电量限制。装 PAL 时有判断并换飞行处理器，未装时走默认处理器。扩展测试不同套装混穿、断电和装备移除后能力撤销。`src/main/java/techreborn/items/tool/DrillItem.java:63`、`src/main/java/techreborn/items/armor/NanoSuitItem.java:90`、`src/main/java/techreborn/items/armor/QuantumSuitItem.java:106`、`src/main/java/techreborn/compat/pal/PlayerAbilityLibCompat.java:38`。

## 用哪个界面设置方向、红石与升级？

对机器交互会进入 `BlockMachineBase` 菜单路径；配物品槽、流体边和红石许可后，核心机器 tick 分别运行加工、物品、流体分支，并重算升级效果。客户端保存请求交给服务器定位方块实体、更新配置并标脏；流体调整还通知邻居刷新连接。扩展界面应按服务端状态回显，并测试不同面、暂停模式和重载后 NBT 一致性。玩家探测器、报警与灯光可另作仪表链，不属于加工器。`RebornCore/src/main/java/reborncore/common/blocks/BlockMachineBase.java:172`、`RebornCore/src/main/java/reborncore/common/blockentity/MachineBaseBlockEntity.java:172`、`RebornCore/src/main/java/reborncore/common/network/ServerBoundPackets.java:43`。

## 铜缆、磨粉机和风机的外观怎么做？

铜缆贴图实测 **16×16**，高频色有铜棕 `#9A5038` 与亮铜 `#D67B5B`；薄线芯中心立方从 `[6,6,6]` 到 `[10,10,10]`，六面 UV 都是 `[1,1,5,5]`。磨粉机停机前脸 **16×16**，煤黑 `#121212` 配冷灰 `#ADBDBF`；运行前脸 **16×48**，帧序 `0,1,2,1` 每帧两刻。燃气轮机顶面运行图 **16×192**，浅银灰为主，12 帧、两刻一帧且插值。风机另用 **64×64** 银白贴图，轴座 `4×4×2` 的 UV 起点为 `(0,0)`，三片 `24×2×1` 的叶片共用 `(0,9)`；运行每刻加速 `0.002` 至 `0.2`，停转每刻减 `0.005`，渲染用 `bladeAngle + tickDelta * spinSpeed` 平滑过渡。状态错误时先查模型分派，不必重画。制作附属资产时先固定几何和 UV，再做四朝向、停转与循环接缝测试。`src/main/resources/assets/techreborn/models/block/template/template_thin_cable_core.json:8`、`src/main/resources/assets/techreborn/textures/block/machines/tier1_machines/grinder_front_on.png.mcmeta:3`、`src/main/resources/assets/techreborn/textures/block/machines/generators/gas_turbine_top_on.png.mcmeta:3`、`src/client/java/techreborn/client/render/entitys/TurbineRenderer.java:67`、`src/client/java/techreborn/client/render/entitys/TurbineRenderer.java:82`、`src/main/java/techreborn/blockentity/generator/basic/WindMillBlockEntity.java:65`。

## 附属如何接入，能做哪些原创玩法测试？

数据包先用对应配方类型、材料标签和资源 ID；REI 面向玩家显示类别与工作站，不负责服务端配方执行。外部机器优先通过侧向 Energy/Fluid API，失败时逐一核对接口版本、连接面和资源类型。流体容器客户端在缺渲染实现时有回退路径；不要把动态烘焙当成服务端依赖。原创新玩法测试：用温室产物与废料建立小型供能工厂，安排正常运行、蓄电停供、液路堵塞、回收无产物四轮；记录源汇电量、容器计数与恢复后的产出，确保断点不造物。此方案未执行；原归档列有磨粉机与两种铁炉 GameTest 入口。`src/client/java/techreborn/client/compat/rei/ReiPlugin.java:131`、`src/client/java/techreborn/TechRebornClient.java:107`、`src/gametest/resources/fabric.mod.json:7`。

## 未读部分与验证边界

未逐条读 597 份配方、全部材料/矿物高度/配置默认值、特殊发电倍率与储电倍率、玩家探测器和灯具的精确规则、工具逐把行为、村民交易、手册页面、模板与全部 Mixin、配方查看扩展的实装组合；26.4 只核对发布、依赖和入口，未迁移比较存档。未逐图片检查许可或在客户端验证外观。原测试覆盖从 `src/gametest/resources/fabric.mod.json:7` 继续查，不能把测试入口等同于本次已跑；26.4 构建基线见其 `gradle.properties:9`。
