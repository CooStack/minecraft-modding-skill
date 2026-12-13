# Mekanism / 通用机械

基线：Minecraft 1.21.1、NeoForge，发行版 10.7.19.85，标签 `v1.21.1-10.7.19.85`，提交 `a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80`。清单中同项目只有这一条，没有 Forge、Fabric 或 26.4 快照，本文不移植其他版本结论。归档声明 Java 21、NeoForge 构建依赖 21.1.200、最低 21.1.194（`gradle.properties:5`）。本地索引有 2455 个代码文件（核心 1760、API 265、数据生成 147、发电 121、增补 64、工具 52，其余为测试和处理器），另有 3455 个配方、1488 个模型、1283 个纹理、101 个动画条目；核心代码主要沿 `tile`、`content`、`lib`、`inventory`、`network`、`integration` 组织。行号指向归档去掉首层后的路径；这是静态源码手册，不是实机验证报告。

## 注册、配方重载与界面各管什么？

玩家搜索机器、放置后打开菜单，分别走创造栏、方块与方块实体、菜单与客户端屏幕；注册集中在模组事件总线，机器内容不属于界面实例。标签重载另有缓存处理，方块更新包则由客户端找到对应方块实体处理。新增机器宜分开验证注册、服务端运行和客户端显示，不要用屏幕字段回写成权威库存。见 `src/main/java/mekanism/common/Mekanism.java:229`、`src/main/java/mekanism/common/Mekanism.java:293`、`src/main/java/mekanism/client/ClientRegistration.java:391`、`src/main/java/mekanism/common/network/to_client/PacketUpdateTile.java:37`。

## 如何按矿物形态选加工线？

适用的整块矿石可以直接富集成双份粉，或走净化得三团块、注入得四碎片；溶解路线用化学品得到污浆，经水洗、结晶、注入、净化、粉碎、富集，最后熔炼。举例：一块适用矿石产生 1000 单位污浆，洗净后每 200 单位结晶一次。原矿与原矿块各有独立配方，不能直接套整块矿石的倍数；溶解室逐刻从槽补化学输入、排出成品并处理缓存配方。扩展先核对标签、投入形态和每道配方产率。见 `src/datagen/main/java/mekanism/common/recipe/impl/OreProcessingRecipeProvider.java:239`、`src/datagen/main/java/mekanism/common/recipe/impl/OreProcessingRecipeProvider.java:270`、`src/main/java/mekanism/common/tile/machine/TileEntityChemicalDissolutionChamber.java:151`。

## 化学品、液体和多介质反应如何接线？

用化学管接化学罐，机械管接液体端；加压反应室同时看物品、液体和化学输入，机器槽、罐和能量容器才管理库存。化学品有自己的类型与属性校验，不能把氧气之类当普通液体；介质或配方不符时，能接上管不代表能反应。设计新反应时分别检查各槽输入、两端产物背压和配方每刻耗量。见 `src/api/java/mekanism/api/chemical/Chemical.java:275`、`src/api/java/mekanism/api/chemical/BasicChemicalTank.java:657`、`src/main/java/mekanism/common/tile/machine/TileEntityPressurizedReactionChamber.java:124`。

## 工厂并行、升级和六面设置怎么排故？

为机器配置物品、液体、化学品等各自的输入输出面；想主动推送还要打开自动弹出。侧面映射、弹出和升级由方块实体的独立组件管理；工厂每个工位各跑缓存配方，但共享供电，排序只是调整投入位置。空工位没有配方就不活动；输出面、弹出开关和邻居接收能力要分别检查。扩展并行机时测试「一格堵塞、其余仍可处理」。见 `src/main/java/mekanism/common/tile/component/TileComponentConfig.java:164`、`src/main/java/mekanism/common/tile/component/TileComponentEjector.java:141`、`src/main/java/mekanism/common/tile/component/TileComponentUpgrade.java:72`、`src/main/java/mekanism/common/tile/factory/TileEntityFactory.java:218`。

## 纸箱能否原样搬回机器？

主模块 1.21.1 `a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80`：非潜行持空箱点非空气、非不可破坏方块，先查方块和模组黑名单、交互权限、破坏事件及方块实体访问权。拒绝时此分支尚未消耗箱或替换目标。服务端保存状态和实体完整元数据，非创造扣箱，再抑制掉落替换为箱，找到箱实体才写 BLOCK_DATA。不能只凭注释推断另有实体类型黑名单检查。`src/main/java/mekanism/common/item/block/ItemBlockCardboardBox.java:52-114`

潜行拆箱重查权限和破坏事件。邻接修正后变空气，或流体会汽化且严格模式开启或无法按桶取走时，放置前返回，箱及内容保留。通过后写方块、改坐标，找到实体才加载数据，成功分支掉空箱。推论：两端都不能据返回成功保证实体数据已恢复；附属搬运应核对新实体和库存，另测缺支撑、禁用区域及跨维度流体。`src/main/java/mekanism/common/block/BlockCardboardBox.java:40-79`、`src/main/java/mekanism/common/attachments/BlockData.java:53-101`

## 换管、拆管和分拣会怎样？

分拣机背面接来源、正面接去向，先尝试启用的筛选器，启用自动弹出才会尝试兜底；任一端不通就不发货。传输器连接变更由动态网络管理成员及接收端，物品路由有独立的接收端计算；能量、流体和化学网络维护各自的存量存档分担，热网络走热量更新。做桥接管时，建议用带存量的管网断开再接，检查守恒，而非只测空管连接。见 `src/main/java/mekanism/common/tile/TileEntityLogisticalSorter.java:109`、`src/main/java/mekanism/common/lib/transmitter/DynamicNetwork.java:116`、`src/main/java/mekanism/common/content/network/InventoryNetwork.java:46`、`src/main/java/mekanism/common/content/network/ChemicalNetwork.java:139`、`src/main/java/mekanism/common/content/network/HeatNetwork.java:48`。

## 数字型采矿机、地震仪与区块怎样配合？

先设半径、高度与筛选再启动采矿。只有搜索完成、有候选、无待清理溢出且能供电才进入挖掘循环；需要替换方块时还要检查替换物，不能把搜索数当作最终产出。地震振动器是另一个有能耗的探测入口，工作时顺带每两秒发送一次振动；世界刻处理另有按维度的区块重生成队列。加筛选条件时建议测试重载、溢出以及扫描边界。见 `src/main/java/mekanism/common/tile/machine/TileEntityDigitalMiner.java:230`、`src/main/java/mekanism/common/tile/machine/TileEntitySeismicVibrator.java:70`、`src/main/java/mekanism/common/CommonWorldTickHandler.java:58`。

## 多方块拆装时谁保存库存？

壳体围好后，成型协议先做结构校验，再选择标识、合并旧缓存并将内容应用到新结构；公共库存属于结构数据及管理器缓存，不该重复写进每块壳。合并放不下的物品可能被掉出，启用辐射时拒收的放射性化学品可能泄散。写新结构时，验证失败不应提交成型；应单测合并过量、换控制器和存档重进。见 `src/main/java/mekanism/common/lib/multiblock/FormationProtocol.java:76`、`src/main/java/mekanism/common/lib/multiblock/MultiblockManager.java:200`。

## 动态储罐和感应矩阵怎样选容量？

动态储罐成型后可与流体容器交互，也可经阀接管；液体和化学品共享一个互斥的合并罐，并非两套能同时装满的库，阀不单独保存介质。感应矩阵用感应单元增加容量、提供器增加传输上限，端口和充放电槽走共同容器；每刻先结算主容器再处理槽位。加读表或端口时，分别测试介质切换与多个端口合计限额。见 `src/main/java/mekanism/common/content/tank/TankMultiblockData.java:52`、`src/main/java/mekanism/common/tile/multiblock/TileEntityDynamicValve.java:36`、`src/main/java/mekanism/common/content/matrix/MatrixMultiblockData.java:78`。

## 蒸发塔、加热器和锅炉的热量去哪了？

蒸发塔可接水制盐水，也能接盐水制液态锂；先结算散热和热容，再用温度倍率跑塔内配方。燃木加热器则按剩余燃烧刻写入自身热容。热力锅炉可用过热冷却剂带来的热量煮水，达到沸腾条件后才产蒸汽，并经端口输出蒸汽、冷却后的冷却剂。扩展热源时建议分别观测输入温度、环境损失和出料背压。见 `src/main/java/mekanism/common/content/evaporation/EvaporationMultiblockData.java:150`、`src/main/java/mekanism/common/tile/machine/TileEntityFuelwoodHeater.java:67`、`src/main/java/mekanism/common/content/boiler/BoilerMultiblockData.java:172`。

## 裂变如何启停，废料和辐射如何处理？

安装 Generators、搭好裂变结构后，接燃料和冷却介质，给热冷却剂和核废料分别留输出端，再启机。燃烧、冷却、排出与温度损伤由结构数据管理；持续超温积伤后可能熔毁或按配置禁用。场景辐射源与实体受照是不同状态，关闭全局辐射时相应入口不执行。设计安全联锁应覆盖满废料罐、断冷却和停机降温，不能只读活动灯。见 `src/generators/java/mekanism/generators/common/content/fission/FissionReactorMultiblockData.java:182`、`src/generators/java/mekanism/generators/common/content/fission/FissionReactorMultiblockData.java:303`、`src/main/java/mekanism/common/lib/radiation/RadiationManager.java:211`。

## 聚变点火和工业涡轮的瓶颈是什么？

聚变控制端放入装有 D-T 燃料的霍尔劳姆并用激光把等离子体推到点火温度；点火后结构才注入燃料并维持燃烧，温度不足或烧不出燃料就熄火。涡轮吃蒸汽发电，叶片受线圈限制，流量受分散器和排气口限制，电满时不继续按正常流量消耗；冷凝器用过流量回收水。扩展监控分别采样温度、燃烧状态、蒸汽流量和储电，别把它们合为一个百分比。见 `src/generators/java/mekanism/generators/common/content/fusion/FusionReactorMultiblockData.java:218`、`src/generators/java/mekanism/generators/common/content/turbine/TurbineMultiblockData.java:131`。

## 核废料后处理和反物质怎样串起来？

可把废料送太阳能中子活化器走钋路线，或走同位素离心线路；上游有产出也不能忽略天空条件和化学输出罐。超临界移相器（SPS）结构按线圈收到的能量推进钋到反物质的转化，受输入与输出容量限制，并在刻末清除本刻收能计数。反质子核合成机则是消耗反物质的配方设备，不是 SPS 的另一个控制面。新增产线宜模拟停止供能、产物罐满以及辐射处置。见 `src/main/java/mekanism/common/tile/machine/TileEntitySolarNeutronActivator.java:103`、`src/main/java/mekanism/common/content/sps/SPSMultiblockData.java:100`、`src/main/java/mekanism/common/tile/machine/TileEntityAntiprotonicNucleosynthesizer.java:166`。

## 风力发电机的模型与动画可以怎样拆开学？

把风机架到顶端无液体、可见天空的位置；发电高度倍率和禁风维度由方块实体处理，模型不决定产能。方块 JSON 继承空模型；专用渲染贴图 `src/generators/resources/assets/mekanismgenerators/render/wind_generator.png` 实测 128×128，不透明像素众数为浅灰 `#F1F1F1`。Java 模型的底座 16×2×16，UV 起点 (10,64)；长叶片 2×32×1，共用 (20,32)，沿局部 Z 轴转动。活动时客户端每刻累加高度速度并模 360，渲染用部分刻插值，非活动不推进。另有精灵动画：富集室活动面 32×224，七个 32×32 帧，每帧 3 刻。建议换尺寸时同步层定义与 UV，测试停机不跳转。见 `src/generators/resources/assets/mekanismgenerators/models/block/wind_generator.json:2`、`src/generators/java/mekanism/generators/client/model/ModelWindGenerator.java:55`、`src/generators/java/mekanism/generators/client/model/ModelWindGenerator.java:138`、`src/generators/java/mekanism/generators/client/render/RenderWindGenerator.java:65`、`src/generators/java/mekanism/generators/common/tile/TileEntityWindGenerator.java:80`、`src/main/resources/assets/mekanism/textures/block/enrichment_chamber/front_active.png.mcmeta:3`。

## QIO 如何存取，拔下驱动器后物品在哪？

驱动器插进阵列，给阵列、面板与导入导出设备选同一频率。频率记可用驱动器、物品索引和容量，插盘时从盘载内容合入，移除时减去该盘贡献；它不是无上限的箱子，数量与类型都有容量。新增自动请求端，建议测试满类型时插入已有物品、拔掉同一物品的最后一盘及断电重载后的库存。见 `src/main/java/mekanism/common/tile/qio/TileEntityQIOComponent.java:114`、`src/main/java/mekanism/common/content/qio/QIOFrequency.java:591`。

## 量子传送装置、人用传送机和权限有什么区别？

量子传送装置双方选同一频率并配置相应侧面，库存和介质容器由有效频率提供，方块负责端口和调度；传送机则要有效门框、有可用目的地并通过能量模拟检查才传送实体。安全台管理设备安全设定，不应把知道频率名等同于有权限。做远程控制时，分别测试无频率、无框架、无目的地、能源不足与未授权。见 `src/main/java/mekanism/common/tile/TileEntityQuantumEntangloporter.java:105`、`src/main/java/mekanism/common/tile/TileEntityTeleporter.java:256`、`src/main/java/mekanism/common/tile/TileEntitySecurityDesk.java:108`。

## 模块装备与 Robit 的状态各归哪里？

把装备和模块放入改装台，能量足且模块可安装才累积工时；达到阈值后写入装备模块容器并扣除成功安装的数量，不能安装会重置进度。机甲的飞行与伤害吸收走装备逻辑；Robit 有独立实体刻、存档和菜单，不能把它的熔炼等能力当穿戴模块。设计附加模块时建议测重复安装、满级、取走装备和重连。见 `src/main/java/mekanism/common/tile/TileEntityModificationStation.java:85`、`src/main/java/mekanism/common/item/gear/ItemMekaSuitArmor.java:315`、`src/main/java/mekanism/common/entity/EntityRobit.java:492`。

## 附属与第三方兼容在哪里接？

Generators 单独注册电源、三类发电多方块及自己的化学品；Additions 注册气球、幼年怪和增补方块资源，Tools 注册多用工具、护甲、盾及配方。想看配方可用 JEI 或 EMI；脚本、配件和计算机互操作分别有 CraftTweaker、Curios、ComputerCraft 或 OC2 的条件挂接，不可假定玩家都安装了。原创建议：做一条按目的端库存启停的矿浆生产线，比较缺可选模组与完整安装两组，验证拔盘、热重载和背压后仍不丢料。见 `src/generators/java/mekanism/generators/common/MekanismGenerators.java:56`、`src/additions/java/mekanism/additions/common/MekanismAdditions.java:58`、`src/tools/java/mekanism/tools/common/MekanismTools.java:31`、`src/main/java/mekanism/common/integration/MekanismHooks.java:100`、`src/main/java/mekanism/client/recipe_viewer/jei/MekanismJEI.java:234`。

## 哪些部分还没有逐项核实？

未逐台审查发电机、配方设备、红石与传感配件、箱装搬运、装备模块、内容附属和世界生成；也未追完所有包处理、资源授权、配置默认值和第三方联动行为。配置可改变数值和失败条件；裂变事故只按源码概述，实际效果及性能未做客户端验证。可从服务端世界刻入口继续定位边缘行为：`src/main/java/mekanism/common/CommonWorldTickHandler.java:130`。
