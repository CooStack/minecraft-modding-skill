# Integrated Dynamics（集成动力）

主线是 Minecraft 1.21.1、NeoForge、`tags/1.21.1-1.39.1`、提交 `5d40bfa5a14f2e69caa9554503609a733c506bab`。清单仅有 NeoForge 发布证据，源码声明 NeoForge 21.1.228，没有另一个加载器快照可对照。另有标为 26.4 的 NeoForge beta，但 `heads/master-26.4` 提交 `25ac1806c336008374aa1d99140969f2e322e078` 的 `gradle.properties:7` 实际声明 26.3，因此隔离，不拿它补写下文的接口与行为。以下为静态源码与资源核对，不代表已运行验证。

## 注册从哪里进，哪些数据属于世界？

索引计入 961 个代码文件、477 个模型、315 张纹理、7 个动画元数据、66 个方块状态、300 个配方和 60 个标签；主要代码簇是求值、网络、部件和逻辑编程器。启动时独立注册网络存储、全局计数器和标签存储；公共 setup 安装值类型、转换、运算符、读写方面与部件，客户端才装世界值渲染器。附属模组应以 setup 事件为接点，不把客户端注册搬进服务端。`src/main/java/org/cyclops/integrateddynamics/IntegratedDynamics.java:102`、`src/main/java/org/cyclops/integrateddynamics/IntegratedDynamics.java:163`。

## 从 Menril 树开始，怎样获得蓝色晶体？

在主世界找 Menril，把原木送入压榨机取得树脂，再在晾干盆中结晶；也可种树苗持续供料。群系修饰器在地表植被装饰阶段加入树特征，树配置分开定义树干、树叶与加权干材；因此自然生成、树形及原木出料不是同一张表。改包时分别覆写群系分布与加工配方，不要把晶体产量写进树干放置器。`src/main/resources/data/integrateddynamics/neoforge/biome_modifier/add_feature_menril_overworld.json:2`、`src/main/resources/data/integrateddynamics/worldgen/configured_feature/tree_menril.json:35`。

## 手动压榨和晾干为什么停住？

把原料放进手动压榨机，在上面跳。服务端只认达到下落速度门槛且贴近顶面的活体，按速度推进高度，收到邻面红石则复位到高度 1。方块实体另持输入、配方缓存和液槽，可向相邻流体处理器试填再实填。晾干盆按物品与液体匹配配方，顶上要空，计时不是每 tick 必定推进；过热液体走起火分支。扩展配方时应分别测复位、流体接收失败和封顶。`src/main/java/org/cyclops/integrateddynamics/block/BlockSqueezer.java:138`、`src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntitySqueezer.java:170`、`src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntityDryingBasin.java:190`。

## 机械压榨机和机械晾干盆如何自动化？

供能并插入原料；公共机器 tick 先看供能与邻居红石，再模拟输出、扣能推进，到时结算。缓存、进度、库存和槽都在方块实体；压榨机模拟时连概率掉落也预留空间，液体装不下仍会拒绝。机械晾干盆按物品与流体匹配，底部面暴露输出罐，其他面走输入罐。做自动化时留足输出空间，把红石锁定与缺电分开测试，不要把机械机当成手动机的提速配置。`src/main/java/org/cyclops/integrateddynamics/core/blockentity/BlockEntityMechanicalMachine.java:337`、`src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntityMechanicalSqueezer.java:156`、`src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntityMechanicalDryingBasin.java:74`。

## 煤发电机、电池和网络耗电怎么配？

给发电机装燃料，接本模组网络或邻接 FE 设备；发电机在 tick 中检查能量能否被接纳，再走燃料燃烧与输出，满载时不能用燃料槽状态判断是否正在发电。空手交互电池可读现存量与容量。网络从部件所属频道扣配置倍率后的费用，倍率为零是特例；新部件应声明耗电，缺电反馈走跳过更新而不是伪造传感器零值。`src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntityCoalGenerator.java:187`、`src/main/java/org/cyclops/integrateddynamics/block/BlockEnergyBatteryBase.java:46`、`src/main/java/org/cyclops/integrateddynamics/core/network/EnergyNetwork.java:36`。

## 电缆、面部件和网络 tick 有什么关系？

先铺电缆，再在要检测或驱动的面装部件；邻接变化、放下和拆除都从电缆方块进入连接生命周期。存档网络的 NBT 读取延后到网络第一 tick，服务端 Post tick 先跑保证更新，再按安全模式决定是否跑普通逻辑；有效元素按自己的计时器更新，失效部件会被强制卸载。新增部件应声明更新间隔，并测拔线、卸载后重连与拆除前仍开着界面的情况。`src/main/java/org/cyclops/integrateddynamics/block/BlockCable.java:174`、`src/main/java/org/cyclops/integrateddynamics/core/network/Network.java:185`、`src/main/java/org/cyclops/integrateddynamics/core/network/Network.java:379`、`src/main/java/org/cyclops/integrateddynamics/core/TickHandler.java:42`。

## 单向和全向连接器该怎么选？

将单向连接器面对面放置：入网时沿安装方向在配置距离内寻找未绑定对端，双方记录偏移、重建网络，拆下不会把偏移装回物品。要把分散位置组成同一逻辑网，先合成同组的全向连接器再分别放置；组号随物品组件和部件存档保留，运行时连接表只跟踪已加载位置。扩展时应明确区分组号和网络 ID，测一端卸载不等于解除永久分组。`src/main/java/org/cyclops/integrateddynamics/part/PartTypeConnectorMonoDirectional.java:55`、`src/main/java/org/cyclops/integrateddynamics/part/PartTypeConnectorMonoDirectional.java:117`、`src/main/java/org/cyclops/integrateddynamics/part/PartTypeConnectorOmniDirectional.java:151`。

## 读取器怎么把方块、箱子或世界变成卡？

选红石、方块、实体、库存、液体、机器、网络、世界、跨维度或音频读取器，对准目标，在界面所需方面插空卡取出结果。槽预览向运行中的部件请求当前值，无电显示 `NO POWER`；记录的方面卡是对部件与方面的引用，不是屏幕数值的快照。面板打不开或部件已拆时不要用旧预览当真；扩展应注册新方面及其类型、属性和更新方式。`src/main/java/org/cyclops/integrateddynamics/inventory/container/ContainerPartReader.java:171`、`src/main/java/org/cyclops/integrateddynamics/inventory/container/ContainerPartReader.java:206`、`src/main/java/org/cyclops/integrateddynamics/part/aspect/read/AspectReadBase.java:52`。

## 编程器如何写常量、运算和表达式？

打开方块或便携编程器，选元素类型，填值、放所需输入卡或编辑表达式，再把变量卡放进写入槽。容器只在元素满足写入条件时回写；卡携带变量封装，已有自定义名字可继承成世界变量标签。运算封装按输入 ID 查依赖并验证类型；表达式树必须没有空节点，引用还要能在网络求值。扩展一类运算应同时定义输入输出类型、校验和显示，而非只拓展界面分页。`src/main/java/org/cyclops/integrateddynamics/inventory/container/ContainerLogicProgrammerBase.java:425`、`src/main/java/org/cyclops/integrateddynamics/core/item/OperatorVariableFacade.java:104`、`src/main/java/org/cyclops/integrateddynamics/core/item/ExpressionVariableFacade.java:111`。

## 为什么成品卡在手上，却找不到它的输入？

把被引用的卡放进同一网络的变量存储器，成品卡则插入要消费它的部件。存储器只收带变量能力的物品；服务端库存变更会刷新变量并发更新事件，网络从变量容器汇集 ID 映射。拔出依赖、拆网或尚未完成加载时引用可能暂不可用；新容器应该提供能力并触发缓存刷新，不能只在 UI 中复制一张卡的可见文本。`src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntityVariablestore.java:96`、`src/main/java/org/cyclops/integrateddynamics/core/network/PartNetwork.java:121`。

## 代理、延时和物化各解决什么问题？

代理方块给下游一个稳定入口：换其槽位输入而不重写所有引用，状态维护代理 ID，且明确拒绝直接引用自己。延时器按配置间隔在服务端取样，方块实体保留有界队列并输出同类型列表；类型变化清历史，输入消失清空，无网络不追加。物化器则把当前求得的值写成值类型卡，求值失败返回空；想保存某刻快照用物化，不要误把代理当缓存。扩展时独立验证接线环、容量裁剪和重载后的结果。`src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntityProxy.java:137`、`src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntityDelay.java:225`、`src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntityMaterializer.java:134`。

## 如何用一张卡驱动输出、显示或灯光？

把类型匹配的卡放进目标写入方面，红石、库存、机器、实体、音频和效果各有自己的写入部件；写入 tick 只有在活动变量存在且方面无错时才执行，异常记录到部件，等待依赖恢复。显示面板保留显示值，变化后通知客户端，动态发光面板把值映射成亮度，布尔与整数有各自的转换。扩展显示值类型时同时核对物化、客户端表现和错误后复位，不要沿用输出端的写入逻辑。`src/main/java/org/cyclops/integrateddynamics/part/aspect/write/AspectWriteBase.java:48`、`src/main/java/org/cyclops/integrateddynamics/core/part/panel/PartTypePanelVariableDriven.java:107`、`src/main/java/org/cyclops/integrateddynamics/part/PartTypePanelLightDynamic.java:72`。

## 扳手、偏移和伪装怎样改变同一根电缆？

潜行使用扳手切模式，再对部件应用默认、偏移、目标面或配置操作；扳手组件存工作模式和待应用的选取/配置，动态偏移另由部件的三个整数变量槽计算。用方块配制伪装件后对电缆使用，物品组件存的是被模仿的方块状态，经伪装能力安装。更换外观不等于改网络；扩展时要单测射线命中、碰撞轮廓以及偏移失效后的恢复。`src/main/java/org/cyclops/integrateddynamics/item/ItemWrench.java:77`、`src/main/java/org/cyclops/integrateddynamics/core/part/PartStateOffsetHandler.java:50`、`src/main/java/org/cyclops/integrateddynamics/item/ItemFacade.java:49`。

## 配方、指南书、进度和附属兼容怎么接？

打开《On the Dynamics of Integration》可按附录浏览机器配方与方面；书在公共 setup 从 XML 注册，附录按实际配方类型和方面注册表构建，不应另维护一套配方真值。创建变量与部件活动另有进度条件代码。NeoForge 元数据要求 Cyclops Core 和 Common Capabilities；机械机向后者公开配方处理能力。构建以 shadow 引入 Integrated Dynamics Compat，不能从主模组快照推断兼容清单或把附属传输/自动合成当核心自带。`src/main/java/org/cyclops/integrateddynamics/infobook/OnTheDynamicsOfIntegrationBook.java:34`、`src/main/resources/META-INF/neoforge.mods.toml:17`、`src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntityMechanicalSqueezer.java:82`、`build.gradle:134`。

## 机器模型、液体纹理与开机动画怎么对齐？

手压机底板从 `[0,0,2]` 到 `[16,1,14]`，顶面 UV 为 `[8,10,16,16]`，不能拿整面方块 UV 套用；压榨时模型高度随方块状态步进，物品渲染高度取方块实体的压入值，液面渲染随储量变高。PNG 非透明像素统计：树脂静止贴图 16×320，常见青蓝 `#5FBBD5`，索引从 0 到 19 再回 1，每帧 2 tick；流动贴图 32×512，每帧 3 tick。机械压榨机 `lit=true` 才用开机模型，其 16×96 侧面条带多见深蓝 `#1C3F50` 和暗棕 `#2D2720`，1 tick 一格，重复第 5 帧形成停顿。这是贴图帧序，不是骨骼动画；重画时先核对 UV 与帧数，再核对停机图，不要把贴图时钟当机械配方时钟。`src/main/resources/assets/integrateddynamics/models/block/squeezer.json:10`、`src/main/java/org/cyclops/integrateddynamics/client/render/blockentity/RenderBlockEntitySqueezer.java:124`、`src/main/resources/assets/integrateddynamics/textures/block/menril_resin_still.png.mcmeta:3`、`src/main/resources/assets/integrateddynamics/blockstates/mechanical_squeezer.json:4`、`src/main/resources/assets/integrateddynamics/textures/block/mechanical_squeezer_x_on.png.mcmeta:3`。

## 怎样做一套能暴露故障的玩法试验？

建议搭一个树脂加工报警站：液体读卡进延时器，用表达式比较当前量和历史样本，红石写入让机械晾干停机，显示面板显示当前读数，另用物化保留一次诊断快照。依次封死输出、断电、拔引用卡、卸载同组连接器一端再返回，分别记录暂停、报错、历史窗口、显示恢复以及是否重复出料。这是原创组合测试，未实跑；可借仓库的队列和网络计时测试组织断言，也可从诊断命令入口做性能观察。`src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntityDelay.java:225`、`src/main/java/org/cyclops/integrateddynamics/command/CommandNetworkDiagnostics.java:46`。

未逐项阅读：全部运算符、方面属性及编码分支，全部配方、数据标签、美术资源与进度条件，配料索引的并发细节、诊断协议和附属兼容包实现；26.4 冲突快照和客户端表现均未验证。
