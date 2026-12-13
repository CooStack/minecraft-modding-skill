# PolyFactory

## 概览：选哪个版本，怎样开工？

本手册以 Minecraft Java 1.21.1 的发布标签 `0.4.2+1.21.1`、提交 `75db0d9d7636cf4e3aac977877e417ef91026bd6` 为准。清单列 Fabric、Quilt；归档是同一份 Fabric 元数据，未见独立 Quilt 或 Forge/NeoForge 构建，未实机复验。先在服务端安装并让客户端接受 Polymer 资源包，再按“动力源→轴→机器或传送带”接线；物流、电力、数据和管道不是同一网络。入口注册方块、方块实体、物品组件、流体、图节点、配方及资源；1.21.1 本地索引检出 68 个项目包、420 份代码记录、260 个模型、280 张纹理。`src/main/java/eu/pb4/polyfactory/ModInit.java:56` `src/main/resources/fabric.mod.json:22`

## 用摇柄、蒸汽机还是风车？

右击摇柄给轴网短时动力，同一服务端 tick 只记一次并增加饥饿消耗；潜行可换向，进水降速，停摇约 10 tick 后开始衰减、20 tick 左右归零。连续产线可向蒸汽机三个燃料位装燃料，方块实体按燃料表消耗并升热、处理容器余物；风车则装帆并架高，少于两帆、位置不合适或进水都不能正常供能，维度和群系也影响产出。扩建前先记录带载转速。`src/main/java/eu/pb4/polyfactory/block/mechanical/source/HandCrankBlock.java:87` `src/main/java/eu/pb4/polyfactory/block/mechanical/source/SteamEngineBlockEntity.java:46` `src/main/java/eu/pb4/polyfactory/block/mechanical/source/WindmillBlockEntity.java:93`

## 轴、齿轮、变速箱和离合器怎样接？

沿轴向连轴，用齿轮啮合或变速箱改传动路径；用红石控制离合器分段，其导通取决于供电是否等于反相设置。GraphLib 将本地旋转图和跨图连接器分开；求解遍历设备，折算跨图速比、方向与负载，无动力时转速归零，超载冒烟。测速表、应力表用来区分两者；测试时先用离合隔离重载支线，再逐条合闸。还有转盘和创造电机，不要用后者的表现估计生存动力。`src/main/java/eu/pb4/polyfactory/nodes/FactoryNodes.java:29` `src/main/java/eu/pb4/polyfactory/nodes/mechanical/RotationData.java:220` `src/main/java/eu/pb4/polyfactory/block/mechanical/ClutchBlock.java:89` `src/main/java/eu/pb4/polyfactory/block/data/providers/RotationMeterBlock.java:156`

## 发电机和电动机能串联吗？

把发电机机械端接动力，它在轴网占 15 应力，电网按转速乘 15 登记供给；电动机 GUI 调转速和应力，设置保存在方块实体，且电网有正的可用值才向轴网登记动力，需求按转速乘应力再乘 1.2 计算。电力与旋转分别求解，别把电网当跨区块蓄电池；扩展产线先用一台发电机带一台电机做负载阶梯测试。`src/main/java/eu/pb4/polyfactory/block/electric/ElectricGeneratorBlock.java:58` `src/main/java/eu/pb4/polyfactory/block/electric/ElectricMotorBlockEntity.java:30`

## 传送带怎样爬坡、垂直送货和处理堵塞？

顺着目标方向铺普通或粘性带，根据相邻带布水平、坡段或立式段，再接轴动力。方块实体持有货物与行程；每 tick 从上方或后方提供器取货，按速度推进，临近末端尝试侧输出或接续下一段。有实体面挡住出口便回退行程；无出口且没有挡板可能将货物抛回世界，不能把裸露末端当缓存。建议末端加收纳或回流。`src/main/java/eu/pb4/polyfactory/block/mechanical/conveyor/ConveyorBlock.java:265` `src/main/java/eu/pb4/polyfactory/block/mechanical/conveyor/ConveyorBlockEntity.java:36`

## 漏斗、分流器与物品过滤怎么串？

漏斗连库存负责上下料，先看朝向、红石启用状态和目标面规则；从合适的侧向库存或 Fabric Transfer 存储取货时都先看过滤。分流器等货物过带中线才考虑左右，由两侧匹配决定候选出口，不应当作无限缓冲。过滤器在物品组件只记一个样本，空样本可清除；建议用同种物品的两种组件变体测试过滤，再堵任一支线观察去向。`src/main/java/eu/pb4/polyfactory/block/mechanical/conveyor/FunnelBlock.java:147` `src/main/java/eu/pb4/polyfactory/block/mechanical/conveyor/SplitterBlock.java:80` `src/main/java/eu/pb4/polyfactory/item/tool/FilterItem.java:47`

## 磨机、压机、搅拌机和机械合成器如何分工？

磨机处理磨粉配方；压机检查配方、最低转速和输出槽；搅拌机同时读物品和内部流体，输入变化触发重匹配；机械合成器按输入布局查合成，取走成品时别漏看配方余物。进度、库存、流体由各方块实体管理，资源包只负责显示。扩展先从“磨粉→压制”做小线，再试压机产物槽异物、搅拌机只剩流体、合成留下容器等边界。`src/main/java/eu/pb4/polyfactory/block/mechanical/machines/crafting/GrinderBlockEntity.java:104` `src/main/java/eu/pb4/polyfactory/block/mechanical/machines/crafting/PressBlockEntity.java:135` `src/main/java/eu/pb4/polyfactory/block/mechanical/machines/crafting/MixerBlockEntity.java:163` `src/main/java/eu/pb4/polyfactory/block/mechanical/machines/crafting/MCrafterBlockEntity.java:162`

## 采掘机、放置机和种植机为什么空转？

给采掘机装合适工具、让工作面朝目标；采掘先检查工具能否使用和保护系统是否准许。放置机要在方块实体装入方块或支持使用的物品，并通过放置和交互权限检查；种植机只接受方块物品，在两个高度层按半径找可替换且能种的位置，找不到会清空进度和应力。自动化使用机器记录的所有者或通用身份做保护判定。扩建前在领地边界、液体格与缺合法基底处分别试验。`src/main/java/eu/pb4/polyfactory/block/mechanical/machines/MinerBlockEntity.java:233` `src/main/java/eu/pb4/polyfactory/block/mechanical/machines/PlacerBlockEntity.java:108` `src/main/java/eu/pb4/polyfactory/block/mechanical/machines/PlanterBlockEntity.java:112`

## 风扇能不靠传送带搬运吗？

让风扇朝目标通道并供轴动力；服务端按旋转速度沿轴扫描，实体受力随距离衰减，整面实心方块挡风，标记为可透风的方块例外；还会处理部分下落方块。零转速不产生气流。做分拣通道时先用金属格和实心墙作对照，勿以云粒子是否可见判断物品有没有真正受力。`src/main/java/eu/pb4/polyfactory/block/mechanical/FanBlockEntity.java:46` `src/main/java/eu/pb4/polyfactory/block/FactoryBlocks.java:54`

## 流体怎样通过泵、过滤管、阀门和储罐？

泵接机械动力，沿朝向推液、反向抽液，流强随转速变化；普通管每 tick 由专用管道图推进流动，本地流体容器非空才推、未满才拉。可插过滤管或红石阀管分线，用储罐做缓冲；竖叠罐有向下转移逻辑，便携罐与钢桶适合人工搬运。流体有容器持久化，不由模型颜色决定。扩建先做停泵、关阀、满罐和两种流体并行的守恒测试。`src/main/java/eu/pb4/polyfactory/block/fluids/PumpBlockEntity.java:50` `src/main/java/eu/pb4/polyfactory/block/fluids/PipeBlockEntity.java:25` `src/main/java/eu/pb4/polyfactory/block/fluids/FluidTankBlockEntity.java:157` `src/main/java/eu/pb4/polyfactory/block/FactoryBlocks.java:114`

## 排液、注液和喷射设备分别做什么？

普通排液器支持手持物品触发，顶面还能操作催化物；机械排液器用动力跑配方，可提取或添加流体；机械注液器要接可用流体容器，按配方加工物品并扣流体。两类机械的输出槽都要留空间。喷嘴从容器挑具备可喷行为的流体，保存当前类型并逐 tick 执行；空容器或没有可喷类型时不能仅靠动力启动。可把药水移装或经验修复做成独立支线，测试配方阻塞时物料是否被扣。`src/main/java/eu/pb4/polyfactory/block/fluids/DrainBlock.java:77` `src/main/java/eu/pb4/polyfactory/block/fluids/MDrainBlockEntity.java:161` `src/main/java/eu/pb4/polyfactory/block/fluids/MSpoutBlockEntity.java:144` `src/main/java/eu/pb4/polyfactory/block/fluids/NozzleBlockEntity.java:109`

## 数据线怎样接计数器、观察器和运算器？

把物品计数器、读取器、方块观察器、红石输入或转速/应力表作为来源，用线缆及相同频道接到运算器、存储或显示端。图中的 `DataStorage` 按频道存待发送值，同频道在分发前的多次写会覆盖；tick 交换缓冲，再向匹配的接收节点派送，无接收者时直接清缓冲。内存块另接收数据并参与红石控制，不应靠图的临时队列存档。扩展时让多个来源分频道进入运算器，测试同 tick 冲突和回授。`src/main/java/eu/pb4/polyfactory/block/FactoryBlocks.java:73` `src/main/java/eu/pb4/polyfactory/nodes/data/DataStorage.java:109` `src/main/java/eu/pb4/polyfactory/block/data/io/DataMemoryBlock.java:142`

## 怎么把数据变成数码管、全息或红石输出？

把数码管控制器连至显示列，或直接把数据送入全息投影器与有线红石输出；接线先核对输入面和频道。全息输入由服务端接收器处理，显示由绑定模型更新，空数据会触及活动状态的切换逻辑；不要把投影缓存当数据源。可以用窄频道显示实时速度，另一频道单独报警，再断线重接验证显示何时刷新。`src/main/java/eu/pb4/polyfactory/block/FactoryBlocks.java:79` `src/main/java/eu/pb4/polyfactory/block/data/output/HologramProjectorBlock.java:198`

## 无线红石怎么配对，能跨维度吗？

从设备后侧设置双钥匙；潜行持便携发射器使用可把双钥匙复制进物品组件。触发后在本维度以发送点查 64 格范围内的接收器 POI，并要求接收端方块实体匹配双钥匙；有正脉宽才安排恢复 tick。它不是线缆数据频道，不能当跨维度中继。可测试同钥匙多接收器、仅错一把钥匙和距离边界。`src/main/java/eu/pb4/polyfactory/block/other/WirelessRedstoneBlock.java:64` `src/main/java/eu/pb4/polyfactory/block/other/WirelessRedstoneBlock.java:104`

## 扳手、旁路仓储和装饰件有哪些独立状态？

扳手右击转交玩家的 `WrenchHandler`，攻击事件也另外挂钩；先看方块是否暴露可调项，不要把普通右击机器的 GUI 当扳手菜单。木箱交互从其库存取放，潜行空手的提取路径不同；彩色灯、反相灯、笼灯和钢按钮不属于数据/能量存储。喷漆罐可由自定义合成或压机配方填充。设计装修线时把灯态、染色组件、容器库存分别做存档往返对照。`src/main/java/eu/pb4/polyfactory/item/wrench/WrenchItem.java:38` `src/main/java/eu/pb4/polyfactory/block/other/ContainerBlock.java:81` `src/main/java/eu/pb4/polyfactory/block/FactoryBlocks.java:102` `src/main/java/eu/pb4/polyfactory/recipe/FactoryRecipeSerializers.java:36`

## 服务端模型、UV 和动画是怎样生成的？

归档实测：普通与粘性带顶均为 32×32，普通顶主色 `#302B20`、`#2A271F`，粘性顶还常见 `#5D5551`；侧面 16×16，主色 `#A8A8A8`。水平模型的顶带盒从 `[2,14,-1]` 到 `[14,16,17]`，上面 UV `[1,0,7,9]`，东/西面旋转 90°/270°；生成器按 16 种邻接组合裁去命名部件。生成时对原图 16×18 区域逐帧横移一像素，复制到右半边，写成 32 帧的 32×1024 图；动画不插值，生成 `frametime` 1–20 tick 变体。服务端用速度档换展示物品模型，货物位置另由行程更新。改图先用 UV 色块识别反向、坡段接缝及播放速度，别让动画帧驱动货物交接。`src/main/resources/assets/polyfactory/models/block/conveyor.json:9` `src/main/java/eu/pb4/polyfactory/models/ConveyorModels.java:190` `src/main/java/eu/pb4/polyfactory/models/ConveyorModels.java:261` `src/main/java/eu/pb4/polyfactory/block/mechanical/conveyor/ConveyorBlock.java:537`

## 怎样加配方、检查兼容并隔离 26.4？

模组开发可从已有配方 Codec 与数据生成器入手：磨、压、混、排、注分别注册；数据生成覆盖标签、掉落、附魔、进度和资源。可选 Polydex 检测 `polydex2`，存在才注册页面/悬浮展示；否则 GUI 按钮为空。声明排除 Banner、Cardboard、Arclight；领地自动化另经 CommonProtection，不代表已验证每个插件。26.4 是单独的 Fabric 发布 `0.14.1+26.4`、提交 `c67c52b1bc634505aa025210df813bbf5f6511db`，元数据 Polymer ≥0.11、Java ≥25，归档已见按槽漏斗与冶炼炉，不列入上述玩法。以下最后两锚仅指 26.4。`src/main/java/eu/pb4/polyfactory/recipe/FactoryRecipeSerializers.java:23` `src/main/java/eu/pb4/polyfactory/datagen/DataGenInit.java:11` `src/main/java/eu/pb4/polyfactory/polydex/PolydexCompat.java:11` `src/main/resources/fabric.mod.json:35` `src/main/java/eu/pb4/polyfactory/block/FactoryBlocks.java:160`

## 一条产线怎样同时验证玩法与投影？

建议做“风车→离合器→磨机→分流器→双缓冲”，一侧加注液，另一侧做计数报警；先记输入、成品、余物和溢出，再断电、卡输出、卸载区块、重连。记住传送带从服务端持有的货物与行程重挂 `BlockBoundAttachment`；用库存总量对照画面是否出现幽灵物品，不能只看传送带是否在动。这是未运行的原创测试，不是已验证结果。`src/main/java/eu/pb4/polyfactory/block/mechanical/conveyor/ConveyorBlockEntity.java:36` `src/main/java/eu/pb4/polyfactory/block/mechanical/conveyor/ConveyorBlockEntity.java:218`

## 未逐项核对什么？

未逐项追读投掷物和便携喷射工具、附魔/进度、所有配方产量、其余纹理/模型/动画、命令权限、Mixin 与第三方库内部；未验证资源包拒绝、多人延迟、存档迁移或 Quilt 实机行为，26.4 仅核对发行与部分注册差异。命令与调试可从对应入口继续追。`src/main/java/eu/pb4/polyfactory/FactoryCommands.java:33`
