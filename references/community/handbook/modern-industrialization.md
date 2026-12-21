# 现代工业化（Modern Industrialization）

概览：Minecraft **1.21.1、NeoForge、2.5.14**，归档标签 `tags/2.5.14`，提交 `8f085cc9cef82169047c06f5d67c17af0fb42d76`。清单同项目仅有这条发行，未列其他加载器或 26.4；`thirdparty.fabrictransfer` 是这份 NeoForge 源码中的包名。版本见 `gradle.properties:12`，依赖见 `src/main/templates/META-INF/neoforge.mods.toml:19`。以下为静态查阅，数值只适用于该快照；引用是去掉归档首层后的路径。

## 从哪里读注册与资源？

入口按方块、物品、流体、组件、材料、配方类型、单方块、舱口和多方块组织；客户端另有菜单屏幕及几何加载器，不应从服务端代码直接调用。索引共 817 个代码条目（main Java 624、client Java 193，含包声明等）、3193 个配方、490 个标签、1108 个模型、1108 个纹理和 95 个动画元数据。玩家可从登录发放手册的路径入门；扩展应先确定是新增内容注册、重载数据还是纯客户端显示。参见 `src/main/java/aztech/modern_industrialization/MI.java:120`、`src/main/java/aztech/modern_industrialization/guidebook/GuidebookEvents.java:37`、`src/client/java/aztech/modern_industrialization/client/MIClient.java:216`。

## 从锡矿、锻锤到第一块青铜

锡等矿石通过 NeoForge 生物群系修饰器加入生成，和采石场配方是两套数据。把矿石放入锻锤菜单；加装锤类工具可改善产率、解锁配方，但扣耐久。菜单持有输入、工具和结果槽，取走整组结果才走制作回调；工具槽不收非工具标签物品。用铜、锡粉混青铜粉后熔炼；九小堆粉合一整粉。想加材料，联改矿物生成、材料零件标签及配方，共用矿石用标签匹配。参见 `src/generated/resources/data/modern_industrialization/neoforge/biome_modifier/ore_generator_tin.json:1`、`src/main/java/aztech/modern_industrialization/blocks/forgehammer/ForgeHammerScreenHandler.java:95`、`src/main/resources/assets/modern_industrialization/mi_guidebook/steam_age/making_bronze.md:15`。

## 锅炉、水泵和青铜机器如何组成起步产线？

青铜水泵靠相邻水源产水，并往输出面推送；锅炉加水和燃料，预热后才出蒸汽。燃烧组件管理温度与燃料能量缓存，补料后先检查温度。首台压缩机可先靠蒸汽桶压制机器板，再铺设混合机、粉碎机和切割机；青铜机器只接得住最高 2 EU/t 的配方。扩展锅炉时把升温、燃料补充和输出背压拆开验证。参见 `src/main/resources/assets/modern_industrialization/mi_guidebook/steam_age/water_pump.md:13`、`src/main/java/aztech/modern_industrialization/machines/components/FuelBurningComponent.java:109`、`src/main/resources/assets/modern_industrialization/mi_guidebook/steam_age/steam_machines.md:20`。

## 焦炉、炼钢与蒸汽采石场如何解锁？

焦炉用煤制焦炭，主体为控制器、砖和舱口；基础布局需物品输入、物品输出、流体输入，可加流体输出回收杂酚油，否则该概率副产物被丢弃。把焦炭粉与铁制成未熟钢粉，再用耐火黏土砖的蒸汽高炉烧钢。钢升级可潜行右击青铜机器；蒸汽采石场持续消耗钻头，按配方产矿，不消耗世界中的矿石方块。建议保留杂酚油缓冲，再按钻头供应量扩建。参见 `src/main/resources/assets/modern_industrialization/mi_guidebook/steam_age/coke_oven.md:23`、`src/main/resources/assets/modern_industrialization/mi_guidebook/steam_age/steel.md:13`、`src/main/resources/assets/modern_industrialization/mi_guidebook/steam_age/steel_machines.md:18`、`src/main/resources/assets/modern_industrialization/mi_guidebook/steam_age/quarry.md:20`。

## 配方为什么能显示却不启动？

单体机器服务端每 tick 调用 `CrafterComponent`，按工作状态同步外观，再经设定输出面自动抽出。配方由数据供给，`eu` 和 `duration` 都必须为正，物品、流体和加工条件分开声明；机器组件掌管当前任务和库存。在配方浏览器确认配方后，还要检查机器的加工条件、原料、能量和出货空间。扩展优先加同类型配方，测试塞满输出、补电和重载后的续跑。参见 `src/main/java/aztech/modern_industrialization/machines/blockentities/AbstractCraftingMachineBlockEntity.java:92`、`src/main/java/aztech/modern_industrialization/machines/components/CrafterComponent.java:489`、`src/main/java/aztech/modern_industrialization/machines/recipe/MachineRecipe.java:63`。

## 多方块为何不成型，舱口又归谁？

摆控制器后拿扳手看结构，按角色放舱口。控制器建匹配器监听结构变动，重匹配后回调、同步成型状态，并可向在线建造者发成型进度与 FTB Quests 事件；控制器旋转会解绑舱口，需按新朝向重连。结构成型后再核对能源舱口是否接电。扩展模板时测试允许替代的舱口、旋转、拆任一壳体，以及区块交界。参见 `src/main/java/aztech/modern_industrialization/machines/multiblocks/MultiblockMachineBlockEntity.java:64`。

## 怎样配物品管、过滤和配置卡？

最多三根管同格，不同颜色不互连。扳手改接法，潜行右击能拆；无扳手右击连接进入过滤界面，可用白名单、黑名单和优先级。方块实体存管节点与伪装，网络管理器进维度的 `SavedData`；物品网络只从允许抽出的端点取货，投递还要看目标的剩余空间。配置卡用于复制设置和伪装，副手持卡可在铺物品管时套用。扩展时为满箱回退、同级竞争和重载后过滤做测试。参见 `src/main/java/aztech/modern_industrialization/pipes/item/ItemNetwork.java:60`、`src/main/java/aztech/modern_industrialization/pipes/impl/PipeNetworks.java:42`、`src/main/resources/assets/modern_industrialization/mi_guidebook/electric_age/config_card.md:13`。

## 流体网络、筒仓和储罐有什么区别？

同一流体网只运一种流体，每段管缓冲一桶，双向 I/O 连接可把普通罐与大罐并进缓冲网络；端点支持优先级。普通青铜罐装 4 桶，可拿容器右击换液；青铜桶仓存同种物品 32 组，右击存、左击取。大罐由控制器持有流体，经控制器或大罐舱口接管，每个结构格对应 64 桶容量；别拆控制器。扩展时分别验证异液不并网、拆网后存量和大罐改尺寸。参见 `src/main/java/aztech/modern_industrialization/pipes/fluid/FluidNetwork.java:56`、`src/main/resources/assets/modern_industrialization/mi_guidebook/steam_age/tanks.md:14`、`src/main/resources/assets/modern_industrialization/mi_guidebook/electric_age/large_tank.md:19`。

## 从蒸汽涡轮到分级电网

蒸汽涡轮从输出面供电，普通蒸汽每 mB 转 1 EU、每 tick 至多 32 mB。缆线按电压等级选择已连接储能接口并分配吞吐，不能靠换根更粗的线让不匹配的机器直接接入；跨档用变压器。便携储能单元先装电池才有容量，再右击储能设备充放电，抽走电池可能丢失超容量电量。扩展能源时验证侧面、等级及 GrandPower 桥接的取整。参见 `src/main/resources/assets/modern_industrialization/mi_guidebook/electric_age/electricity.md:16`、`src/main/java/aztech/modern_industrialization/pipes/electricity/ElectricityNetwork.java:48`、`src/main/java/aztech/modern_industrialization/api/energy/EnergyApi.java:208`、`src/main/resources/assets/modern_industrialization/mi_guidebook/electric_age/portable_storage_unit.md:13`。

## 电机升级、超频和红石停机

普通单体电机工作会逐步积累超频效率，也可拿润滑油容器右击；换用高阶机壳后，须按机器新的电压等级检查供电。超驱模块在停工时以原工作耗电维持效率，断电则照常衰减。机器自身持有升级、功率上限、朝向和库存，菜单负责显示与调整；扩展 GUI 时要显示停工期间维持效率的耗电量。参见 `src/main/java/aztech/modern_industrialization/machines/blockentities/ElectricCraftingMachineBlockEntity.java:125`、`src/main/resources/assets/modern_industrialization/mi_guidebook/electric_age/basic_machines.md:21`、`src/main/resources/assets/modern_industrialization/mi_guidebook/midgame/upgrades.md:15`。

## 铝、不锈钢、原油和柴油如何接续？

电高炉接有效能源舱口，烧铝土粉制铝，之后烧不锈钢粉成热锭，再用真空冷冻机冷却。离心机分料、化学反应器处理物料与流体，蒸馏机一次取一种馏分，蒸馏塔按层取多种。石油钻机用钻头和电产原油，需物品输入和流体输出；油品可炼燃料或进橡胶链。投资柴油发电前按等级摆好缆线，别让满罐副产物拖垮整条线；扩展可加分级储油、回流和溢出旁路。参见 `src/main/resources/assets/modern_industrialization/mi_guidebook/electric_age/ebf.md:24`、`src/main/resources/assets/modern_industrialization/mi_guidebook/midgame/stainless_steel.md:20`、`src/main/resources/assets/modern_industrialization/mi_guidebook/electric_age/oil_processing.md:18`。

## 大锅炉、高压蒸汽和耐爆部件

满温大蒸汽锅炉可达 256 mB/t，但低负载会损失大部分未消耗热量。钛制加压机能在常压与高压水、蒸汽之间转换；高压蒸汽每 mB 对应 8 EU。内爆压缩机消耗工业炸药，制备钨、耐爆合金等进阶材料。扩展应把锅炉燃烧和流体输出分开检查，给高压线独立缓冲，并把内爆原料单列在配方中。参见 `src/main/java/aztech/modern_industrialization/machines/blockentities/multiblocks/SteamBoilerMultiblockBlockEntity.java:110`、`src/main/resources/assets/modern_industrialization/mi_guidebook/electric_age/large_steam_boiler.md:20`、`src/main/resources/assets/modern_industrialization/mi_guidebook/midgame/high_pressure.md:24`、`src/main/resources/assets/modern_industrialization/mi_guidebook/midgame/implosion_compressor.md:17`。

## 裂变反应堆怎样产汽和育料？

选堆芯尺寸，放燃料和核流体舱口，再接水、排汽；可产钚，亦能制后续用的氘、氚。控制器成型后从舱口重建网格，红石控制允许与否决定是否用燃料；网格模拟快慢中子吸收、散射和热传递。结构失效则关闭运行指示并清统计，仅切断红石时，成型结构仍可继续模拟余热。扩展燃料应回归空格漏失、不同布局及冷却中断。参见 `src/main/java/aztech/modern_industrialization/machines/blockentities/multiblocks/NuclearReactorMultiblockBlockEntity.java:114`、`src/main/java/aztech/modern_industrialization/nuclear/NuclearGridHelper.java:102`、`src/main/resources/assets/modern_industrialization/mi_guidebook/midgame/nuclear_reactor.md:25`。

## 聚变与 UU 物质怎样消化终局电力？

将氘、氚或氦-3 按配方分槽供入聚变堆，起反应需高功率，等离子体交给涡轮。另一条路线用奇点参与电解生产 UU 物质，复制机读取样品并为每份成品试扣 100 mB；黑名单、非空物品容器、黑名单流体和放不下的输出都要处理。扩展别允许通过容器变相复制受限内容；单测模拟操作不扣料。参见 `src/main/java/aztech/modern_industrialization/machines/blockentities/multiblocks/FusionReactorBlockEntity.java:43`、`src/main/java/aztech/modern_industrialization/machines/blockentities/ReplicatorMachineBlockEntity.java:123`、`src/main/resources/assets/modern_industrialization/mi_guidebook/lategame/replicator.md:13`。

## 工具、飞行装备与联机菜单怎样工作？

蒸汽钻要水和固体燃料；柴油钻吃流体燃料，可潜行右击切掉落模式；喷气背包要按键启飞，燃料决定速度。重力胸甲改用 EU，可右击储能单元或变压器充电，手册列出的功能为飞行和防摔。键位上传、机器组件同步与槽位调整分为不同消息；机器组件归方块实体，操作从玩家当前菜单发起。扩展要测试空燃料、换装和多人同时开菜单。参见 `src/main/java/aztech/modern_industrialization/network/MIPackets.java:72`、`src/main/resources/assets/modern_industrialization/mi_guidebook/steam_age/forge_hammer.md:26`、`src/main/resources/assets/modern_industrialization/mi_guidebook/electric_age/jetpack.md:17`、`src/main/resources/assets/modern_industrialization/mi_guidebook/lategame/gravichestplate.md:15`。

## 机器外壳、UV 和动态外观如何拼？

青铜壳 PNG 实测 16×16，不透明像素主色为金黄 `#D5BC2B`、橙黄 `#D69C14`；模型继承 `cube_all`，六面共用材质。客户端用烘焙外壳加各面贴层，垂直面的 UV 随朝向转、底面反向修正，输出面可显示独立图标。普通静止蒸汽纹理实测 16×256，16 帧、每帧 2 tick、满速 32 tick 循环，主色浅灰 `#B8B8B8`、`#B1B1B1`。蒸汽涡轮激活正面是 16×64 暗灰四帧，每帧 2 tick；运行状态选择 active sprite，帧序由 `.mcmeta` 控制，无需骨骼关键帧。新增壳体应检查六面 UV、转向和停止时回退。参见 `src/generated/resources/assets/modern_industrialization/models/block/bronze_machine_casing.json:2`、`src/client/java/aztech/modern_industrialization/client/machines/models/MachineBakedModel.java:141`、`src/generated/resources/assets/modern_industrialization/textures/fluid/steam_still.png.mcmeta:3`、`src/main/resources/assets/modern_industrialization/textures/block/machines/steam_turbine/overlay_front_active.png.mcmeta:3`。

## 整合包从哪接配方、兼容和可视化？

GrandPower、GuideME 为声明必需；AE2、KubeJS、JEI 为可选。AE2 附属有 ME 网线管与能源 P2P 能力；KubeJS 有材料、机器、注册及配方事件；客户端按 EMI／JEI／REI 适配配方浏览，并有 Jade、Sodium、GuideME 路径，另有 Almost Unified、Argonauts、FTB Teams／Quests 兼容包。流体燃料、管道升级、机器升级等为数据映射，和配方或视觉资源职责不同。扩展优先走数据或公开 API；缺可选模组时应只跳过其扩展而不丢基础内容。参见 `src/main/templates/META-INF/neoforge.mods.toml:25`、`src/main/java/aztech/modern_industrialization/compat/ae2/MIAEAddon.java:82`、`src/main/java/aztech/modern_industrialization/compat/kubejs/MIKubeJSPlugin.java:50`、`src/main/java/aztech/modern_industrialization/MI.java:240`。

## 可做什么原创产线实验？

测试方案（未实跑）：搭建“浮动负载微型炼厂”：主桶满时向备用桶分流，红石允许的周期内重启精炼，记录每次交接的库存、EU 与副产物；再跨区块拆接、保存后重载，核对总量守恒。逐个拔能源舱口、堵满流体目标，检查外观、菜单和真实进度是否一致。测试重点来自 `src/main/java/aztech/modern_industrialization/pipes/fluid/FluidNetwork.java:137`、`src/main/java/aztech/modern_industrialization/machines/multiblocks/MultiblockMachineBlockEntity.java:69`。

**未逐项读完：** 全量配方与进度、矿物分布表、村民交易、各舱口模板、创意储存、量子装备、兼容模块内部、着色器和测试夹具；未加载客户端或验证整合包中的替代配方。
