# Additional Enchanted Miner / QuarryPlus

## 概览与加载入口

正文对应 Minecraft **1.21.1**、`v21.1.171`、提交 `5bd754d770e026e6863a45cbf9acbfa1cd26735f`。同一标签有 Fabric、Forge、NeoForge 三套源码和发行记录。索引收录 309 个代码条目、65 个模型、18 个方块状态、130 张纹理、138 个配方。公共代码分为机器、数据、配置、网络、渲染与配方，机器下另有采石场、泵、地标、模块、放置器、附魔搬运与储存等包。Fabric 的入口注册对象、服务端消息与传输，Forge 和 NeoForge 使用各自模组事件总线。创造栏由平台的物品注册表汇集，画面和菜单由客户端入口装配。添加内容时检查三端各自的注册与创造栏可见性。`gradle/libs.versions.toml:2`、`common/src/main/java/com/yogpc/qp/QuarryPlus.java:16`、`fabric/src/main/java/com/yogpc/qp/fabric/QuarryPlusFabric.java:13`、`forge/src/main/java/com/yogpc/qp/forge/QuarryPlusForge.java:14`、`neoforge/src/main/java/com/yogpc/qp/neoforge/QuarryPlusNeoForge.java:16`

## 普通采石场怎样开工与断电续挖

把普通采石场放在标好的矿区边，接电并给出料留相邻空间。放置时在朝向的后方和两侧找地标，找不到就划默认区。区域无有效开挖点时提示玩家并退出，合格地标会被拆下收进机器。服务器逐 tick 检查能量，按等待、清框内障碍、搭框、移钻头、破块、排液及填充等状态执行。方块实体保存范围、扫描游标、跳过点、库存和模块，加载时重建迭代器。扩展扫描路线应测同一游标在断电和读档后是否重挖或漏挖。`common/src/main/java/com/yogpc/qp/machine/quarry/QuarryBlock.java:107`、`common/src/main/java/com/yogpc/qp/machine/quarry/QuarryEntity.java:117`、`common/src/main/java/com/yogpc/qp/machine/quarry/QuarryEntity.java:146`

## 没有电网时怎样使用固体燃料采石场

打开固体燃料型的菜单，往单格燃料仓放煤等有燃烧时长的物品。它沿用普通采石状态机，额外用燃料 tick 换算发电时长，标称每 1 燃烧 tick 折合 4 FE。内部能量剩余空间不足一发电步时保留燃烧进度，燃料槽和剩余发电 tick 随方块实体存档。带容器燃料会返还废容器，槽被其他燃料占用时转入机器储存。自定义燃料宜回归堆叠燃料、满能量和读档三种情况。`common/src/main/java/com/yogpc/qp/machine/quarry/SolidFuelQuarryEntity.java:48`、`common/src/main/java/com/yogpc/qp/machine/quarry/SolidFuelQuarryEntity.java:90`

## 高级采石场怎样选范围和扫描方式

玩家放置后会收到初始操作提示，机器关闭自动启动。打开界面可调整范围、勾选铺框或逐区块扫描，然后按开始。服务端仅在等待态接受开始动作，按配置选择先搭框或直接按列开挖，末尾进入清液。默认北向迭代器和逐区块迭代器均由范围、配置和存档游标重建。增加扫描方式时宜保持游标含义稳定，并检查负坐标的区块交界。`common/src/main/java/com/yogpc/qp/machine/advquarry/AdvQuarryBlock.java:143`、`common/src/main/java/com/yogpc/qp/machine/advquarry/AdvQuarryScreen.java:78`、`common/src/main/java/com/yogpc/qp/machine/advquarry/AdvActionActionMessage.java:57`、`common/src/main/java/com/yogpc/qp/machine/advquarry/AdvQuarryEntity.java:276`

## 三类地标分别怎样划区

普通地标沿 X、Z 成直角摆放后空手右键连接，可另加垂直地标。服务端在配置范围内找尚未连线的同类地标，找不到有效组合会提示失败。灵活地标从单方块出发，按朝向展开默认范围，再在界面调各边，实体将端点限制在距离和世界高度内。区块地标用界面的加减键调边长，顶部、底部按钮单独调 Y，Shift 和 Ctrl 改变高度步长。三者把实体状态统一成 `QuarryMarker.Link` 交给采石场，扩展形制时先验证输出范围和地标回收。`common/src/main/java/com/yogpc/qp/machine/marker/NormalMarkerBlock.java:92`、`common/src/main/java/com/yogpc/qp/machine/marker/NormalMarkerEntity.java:60`、`common/src/main/java/com/yogpc/qp/machine/marker/FlexibleMarkerEntity.java:74`、`common/src/main/java/com/yogpc/qp/machine/marker/ChunkMarkerScreen.java:77`、`common/src/main/java/com/yogpc/qp/machine/marker/ChunkMarkerEntity.java:83`

## 断电、禁用与区块加载

外接电源时，公共 `PowerEntity` 保存能量及上限，按接收上限和剩余容量入账，支持先模拟再实际扣能。`EnableMap` 决定实体启用状态，独立配置可开无能量模式、调整耗电或禁止区块强制加载。采石场切入工作态时尝试强制加载机器所在区块，结束或移除时释放自己取得的加载状态。取得加载前会跳过已强制加载的区块。大型矿区扩展应单独设计远端区块的生命周期，并验证多台机器共享本地区块的情况。`common/src/main/java/com/yogpc/qp/machine/PowerEntity.java:39`、`common/src/main/java/com/yogpc/qp/config/QuarryConfigLoader.java:38`、`common/src/main/java/com/yogpc/qp/machine/quarry/QuarryEntity.java:240`、`common/src/main/java/com/yogpc/qp/machine/misc/QuarryChunkLoader.java:22`

## 机器怎样判定可挖、掉什么和耗多少电

钻头选中目标后，普通采石场取得平台的假玩家，先询问破坏事件，取消即返回失败。随后才检查模块接管、不可破坏硬度和能量。挖掘用合成的工具与附魔调用掉落流程，转换后的物品入库存，经验交给已装经验模块。掉落处理抛异常会写日志。效率参与普通采石场容量与工作耗电，耐久、时运、精准采集也参与破块成本计算。扩展时应通过平台事件及预扣能路径，回归受保护方块、方块实体战利品和附魔互斥。`common/src/main/java/com/yogpc/qp/machine/quarry/QuarryEntity.java:224`、`common/src/main/java/com/yogpc/qp/machine/quarry/QuarryEntity.java:590`、`common/src/main/java/com/yogpc/qp/machine/EnchantmentCache.java:28`

## 模块怎样安装、组合与回收

在支持模块的机器槽位里放入模块，通过同 ID 去重和各机器的允许列表。泵模块参与采石排液，基岩模块有专用安装配方并写入机器物品组件，基岩处理仍受世界高度和配置限定。重复 tick 模块提高单次服务器 tick 的工作次数。经验模块把点数随物品组件保存，取下后手持使用可领回。新增模块应先定义可装机型和重载后的状态来源，再测重复模块与拆机回收。`common/src/main/java/com/yogpc/qp/machine/module/ModuleInventory.java:39`、`common/src/main/java/com/yogpc/qp/recipe/InstallBedrockModuleRecipe.java:49`、`common/src/main/java/com/yogpc/qp/machine/advquarry/AdvQuarryEntity.java:733`、`common/src/main/java/com/yogpc/qp/machine/quarry/QuarryEntity.java:118`、`common/src/main/java/com/yogpc/qp/machine/exp/ExpModuleItem.java:31`

## 怎样丢弃特定产物并扩展筛选容量

先手持筛选模块打开菜单填写物品，再装入支持它的机器。筛选内容以 `MachineStorage.ItemKey` 列表存在模块栈的组件中，匹配者由 `ToEmptyConverter` 丢弃。默认两行，专用扩容配方在上限以内增加行数，修改的是原模块组件。做新型筛选时应确认组件敏感性、转换顺序，以及扩容是否保留原列表。`common/src/main/java/com/yogpc/qp/machine/module/FilterModuleItem.java:33`、`common/src/main/java/com/yogpc/qp/machine/module/FilterModuleItem.java:76`、`common/src/main/java/com/yogpc/qp/machine/module/ConverterModule.java:24`、`common/src/main/java/com/yogpc/qp/recipe/FilterModuleExpandRecipe.java:54`

## 高级泵怎样收集、截流或销毁液体

把高级泵布置在液池上方，接电并为储液准备外部容器。界面可切换放框、销毁流体和向下搜索。服务器按范围和替换规则选目标，流动液与液源分开处理，抽液源前检查能耗，再根据设置储液或销毁。储量过高、能量不足或工作结束会使泵停下来，切换高度前会查看液体是否回流。选项和储量归泵实体。扩展时宜测动态回流、含水方块和管道回压，并分别核对各加载器上模块入口的界面差异。`common/src/main/java/com/yogpc/qp/machine/advpump/AdvPumpScreen.java:39`、`common/src/main/java/com/yogpc/qp/machine/advpump/AdvPumpEntity.java:82`、`common/src/main/java/com/yogpc/qp/machine/advpump/AdvPumpEntity.java:211`

## 框架怎样连接、挡水与拆除

工作中的机器能生成框架，采石排液可留下挡水状态。方块状态记六面连接和 `DAMMING`，邻接流体变化会更新挡水状态。拆掉无邻液框会在服务端遍历 26 邻域拆除相通的无邻液框，有邻液位置保留。若扩展成玩家可控的区域清理，宜把框架归属写入方案，并测试相邻工地及对角连接。`common/src/main/java/com/yogpc/qp/machine/misc/FrameBlock.java:47`、`common/src/main/java/com/yogpc/qp/machine/misc/FrameBlock.java:74`、`common/src/main/java/com/yogpc/qp/machine/misc/FrameBlock.java:120`

## 产物怎样缓冲、输出与随存档保存

给采石场相邻位置放箱子或流体接收设施，服务端机器 tick 包装器在工作步骤之外调用物品和流体推送。`MachineStorage` 按注册对象与组件补丁聚合长整数数量，Codec 保存两类条目。推送按面查询对端，实际接受多少才扣多少，无法送出的留缓存。拆下机器时专用战利品函数复制组件，机器运行游标和库存走各实体的存档路径。增加输出口时应测部分接收和无邻居，避免残量丢失或重复结算。`common/src/main/java/com/yogpc/qp/machine/quarry/QuarryBlock.java:79`、`common/src/main/java/com/yogpc/qp/machine/MachineStorage.java:185`、`common/src/main/java/com/yogpc/qp/machine/MachineStorage.java:193`、`common/src/main/java/com/yogpc/qp/machine/MachineLootFunction.java:37`

## 怎样搬运附魔和设置开挖底线

在附魔搬运器里放来源和目标，点选可搬的附魔。服务端按目标现有附魔判兼容，每次源减一级、目标加一级，耗空的附魔书消失，库存归搬运器实体。若只想调采石深度，拿 Y Setter 对支持 `YAccessor` 的机器使用，服务器打开菜单并将提交值写入 `DigMinY`。扩展宜测试目标同附魔、互斥附魔与自定义维度底部。`common/src/main/java/com/yogpc/qp/machine/mover/MoverEntity.java:132`、`common/src/main/java/com/yogpc/qp/machine/misc/YSetterItem.java:22`、`common/src/main/java/com/yogpc/qp/packet/YSetterMessage.java:59`

## 两种放置器怎样接红石

空手打开库存，放入可放置方块，持红石火把且站立点击可轮换双向脉冲、仅放、仅拆。电平变化后安排下一 tick，高电平调用放置，低电平调用拆除，各自受模式约束。普通型朝面工作，远程型可在菜单设置目标，实体将坐标随存档保留。执行经假玩家，拆下的物品进库存，溢出会在机器处掉落。自定义定位工具宜验证目标有效性、双边沿及日志中的落点。`common/src/main/java/com/yogpc/qp/machine/placer/AbstractPlacerBlock.java:44`、`common/src/main/java/com/yogpc/qp/machine/placer/AbstractPlacerTile.java:114`、`common/src/main/java/com/yogpc/qp/machine/placer/RemotePlacerEntity.java:33`

## 怎样诊断停机或搭建调试台

拿 Checker 对机器使用可读状态，普通采石场会列出状态、储存、最低 Y 与模块。能量统计由 `PowerEntity` 的 ticker 汇报，创意发电机用方块状态记录档位，只向相邻 `PowerEntity` 推送，调试储存器保存条目并在变化时同步到打开菜单的玩家。机器禁用时先核对服务端配置，诊断界面的值属于观测。扩展监控可记录每次推进失败原因，并用满仓断电组合验证。`common/src/main/java/com/yogpc/qp/machine/misc/CheckerItem.java:29`、`common/src/main/java/com/yogpc/qp/machine/quarry/QuarryEntity.java:109`、`common/src/main/java/com/yogpc/qp/machine/misc/GeneratorEntity.java:19`、`common/src/main/java/com/yogpc/qp/machine/storage/DebugStorageEntity.java:54`

## 界面、组包和客户端同步

服务器接收设置和操作消息，针对对应维度、实体和启用状态执行适用检查。NeoForge 把处理排进 `enqueueWork`，机器的 `ClientSync` 则将渲染所需数据发给世界内客户端。普通采石场的共享标签有钻头、状态、范围和最低高度，库存及迭代器另存。写新菜单时应把显示数据和权威操作拆开，在服务端按同类操作的需要核验打开的菜单、距离和输入范围。`neoforge/src/main/java/com/yogpc/qp/neoforge/packet/PacketHandler.java:99`、`common/src/main/java/com/yogpc/qp/machine/advpump/AdvPumpSettingsMessage.java:67`、`common/src/main/java/com/yogpc/qp/packet/ClientSync.java:15`、`common/src/main/java/com/yogpc/qp/machine/quarry/QuarryEntity.java:174`

## 纹理、模型和钻头动作怎样配合

普通采石场正面为 16×16，主要可见像素为橙 `#FFAB2D` 与深绿 `#002900`。高级型正面为 32×32，主要为浅灰 `#EAEAEA` 与绿 `#8FC166`。泵侧面 16×16，主要为灰 `#CCCCCC` 与绿 `#8FC166`。泵机壳采用上下分面的立方体，工作时换顶面纹理。框架连接件从 `[4,4,0]` 到 `[12,12,4]`，底面 UV `[4,0,12,4]`，走 cutout。钻头用每帧 `tickDelta` 在前后两位置间插值，绘制随距离伸缩的横梁与竖杆，钻纹采样半幅 U。归档未发现 `.png.mcmeta`、`.bbmodel` 或独立动画文件。仿制风格时先布模型和 UV，再画边框与工作状态图。`common/src/generated/resources/assets/quarryplus/models/block/adv_pump_working.json:2`、`common/src/generated/resources/assets/quarryplus/models/block/frame_side.json:7`、`common/src/main/java/com/yogpc/qp/render/RenderQuarry.java:434`

## 跨加载器接电、接管和版本边界

在 Fabric 上用 Team Reborn Energy 和 Fabric Transfer 查能量及物液接口，泵另有只抽出的液体出口。NeoForge 用事件注册 FE 能力，调试储存有物液 handler，高级泵有专用液体 handler。Forge 同标签单独接入事件总线与能量、储存适配。归档可见 JEI 运行开发依赖与 GUI 贴图，尚未确认专用插件入口，也未独立考证附属模组。26.4 独立对应 `v26.40.177`、`3e335893c25fbbe7341a93672a9e208cee1460d4`，三加载器均有发行记录，源码的配置入口和依赖已变，26.4 的 Forge 构建目录里 JEI 坐标仍写着 `jei-1.21.1-forge`，实装结果待另核。`fabric/src/main/java/com/yogpc/qp/fabric/integration/EnergyIntegration.java:35`、`fabric/src/main/java/com/yogpc/qp/fabric/integration/StorageIntegration.java:16`、`neoforge/src/main/java/com/yogpc/qp/neoforge/integration/StorageIntegration.java:11`、`forge/src/main/java/com/yogpc/qp/forge/QuarryPlusForge.java:23`、26.4 归档的 `gradle/libs.versions.toml:2`、`gradle/libs.versions.toml:52`

## 原创玩法与验证计划

可给加工矿区增加“分区验收”模式，每完成一列汇总矿物、耗电和未通过破坏事件的坐标，产物保留现有缓冲路径。验证时造一块跨负坐标区块边界的矿场，混入流体、受保护方块和带组件战利品，以断电、暂停供电后重载以及满箱重接为测试条件，分别核对统计与实际入箱数。现有归档已有放置、掉落、能量、库存等测试入口。未逐项阅读各加载器 GameTest、生成资源、语言表、全部客户端界面和 26.4 机器实现。验证限于静态归档。`common/src/main/java/com/yogpc/qp/machine/advquarry/AdvQuarryTarget.java:71`、`common/src/main/java/com/yogpc/qp/machine/advquarry/AdvQuarryEntity.java:498`
