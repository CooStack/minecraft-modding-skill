# Energized Power

**概览。** 本手册以 Minecraft 1.21.1 / Fabric 3.0.13 标签提交 `513ab170cff201c22f619cc93a5592bb55d50be0` 为主，依据本机索引和源码归档静态核查。建议先在主世界找锡，尝试煤机或热发电机，经电缆和电池箱为加工设备供电，再接物品、液体物流。索引列出 766 个代码文件，主要包为 `block` 200、`screen` 162、`integration` 114、`item` 42、`inventory` 40、`recipe` 34、`machine` 30；另有配方 1009、状态 152、模型 587、贴图 737、动画 6、标签 117。以下路径均去掉归档首层，除版本对照外均指主样本。

## 从哪里进入科技链？

创造模式可从专用页找机器或找充满的电具样品；生存则从矿物和合成开始。Fabric 分 common、client、datagen 入口；common 先读配置，再注册组件、方块及方块实体、流体、菜单、配方和世界生成，最后接通信与事件。方块和物品形式是不同注册，新增机器不要只做一个方块 ID，也要查创造页、菜单与模型。见 `src/main/resources/fabric.mod.json:19`、`src/main/java/me/jddev0/ep/EnergizedPowerMod.java:35`。

## 锡矿、设施和村民从哪来？

在主世界向下找普通与深层锡矿；矿脉配置用两种原版可替换标签，`size` 为 8，不表示每团必有八块。工厂和小型太阳能农场另用 Jigsaw 结构，不由矿脉注入。村民职业从 POI 和职业注册进入。拓展新矿应同时查生物群系、矿脉放置及掉落；测试结构请用新生成区块。见 `src/main/java/me/jddev0/ep/world/gen/ModOreGeneration.java:12`、`src/generated/resources/data/energizedpower/worldgen/configured_feature/tin_ore.json:5`、`src/main/java/me/jddev0/ep/world/ModStructures.java:31`、`src/main/java/me/jddev0/ep/villager/EPVillager.java:34`。

## 煤引擎、热力和邻接热源如何发电？

给煤引擎放入可燃物，服务端从燃料注册表取燃烧时长，按倍率折为能量；若输出上限较低，生产过程会拉长。热力发电机另走机器配方；邻接热源的热发电机不等同于它：六面各取第一个命中流体配方并相加，每 tick 先入机内缓冲再向外推。静止、流动熔岩的配方基值分别为 25、15，还会乘配置与模块倍率；改热源优先加数据，但避免两条规则抢同一流体。见 `src/main/java/me/jddev0/ep/block/entity/CoalEngineBlockEntity.java:260`、`src/main/java/me/jddev0/ep/block/entity/ThermalGeneratorBlockEntity.java:237`、`src/main/java/me/jddev0/ep/block/entity/HeatGeneratorBlockEntity.java:141`、`src/generated/resources/data/energizedpower/recipe/heat_generator/energy_production_from_still_lava.json:3`。

## 太阳和闪电能怎样接进电网？

太阳能板留出天空，电缆接底面；天空光、天空昏暗和太阳角度决定产量，模块可引入月光贡献，电仍先进板内缓冲。闪电发电机则在上方装朝上的避雷针：只接受该邻块受激活的通知，写命中状态、预约清除，再调用方块实体入电。扩展可试间歇式发电，比较阴影、方向错误与缓冲满载时的输出。见 `src/main/java/me/jddev0/ep/block/entity/SolarPanelBlockEntity.java:139`、`src/main/java/me/jddev0/ep/block/LightningGeneratorBlock.java:92`。

## 电缆、电池箱与变压器怎么分工？

按设备朝向接电缆；网络更新时从端口发现生产者和消费者，运行由电缆实体处理，局部缓冲保存为 `energy`，连接索引不是世界存档里的一张全局图。电池箱是蓄电端，变压器是有方向与限额的转接节点，不会凭空补足弱电网。加新档位先核容量与速率；建议分别测拆线、环路、异速接口和下游拒收。见 `src/main/java/me/jddev0/ep/block/entity/CableBlockEntity.java:71`、`src/main/java/me/jddev0/ep/block/entity/CableBlockEntity.java:276`、`src/main/java/me/jddev0/ep/block/entity/BatteryBoxBlockEntity.java:70`、`src/main/java/me/jddev0/ep/block/entity/TransformerBlockEntity.java:149`。

## 机器不转时，先查哪些共用设置？

先看供电、有无有效工作、红石模式、物料出口，再查界面侧面配置。工作基类管理进度及能量，掉电有显示延时分支；侧面映射按相对方向挂槽组，读回时检验组号。升级模块作用于机器声明的能力，不是把所有限制统一移除。新增机器可沿用工作循环和菜单，把自己的配方可执行条件单独实现；测试转向、断电重读和满输出。见 `src/main/java/me/jddev0/ep/block/entity/base/WorkerMachineBlockEntity.java:91`、`src/main/java/me/jddev0/ep/block/entity/base/WorkerMachineBlockEntity.java:229`、`src/main/java/me/jddev0/ep/machine/configuration/IOConfiguration.java:79`。

## 从矿物处理到板材和装配件

粉碎机、粉化机、动力熔炉、合金炉、感应熔炉、压缩机、锯机和金属压力机各有用途；按机器种类投料，不能拿普通熔炉配方推断所有设备。装配机有四个配料位及一个成品位，筛选时检查现有配方可接受的物品，完成阶段才制作并扣料。压模制作机有专用配方列表及制作请求；新板材链应核对模具、产出余量和实际配方序列化。见 `src/main/java/me/jddev0/ep/block/entity/AssemblingMachineBlockEntity.java:67`、`src/main/java/me/jddev0/ep/block/entity/AssemblingMachineBlockEntity.java:181`、`src/main/java/me/jddev0/ep/networking/ModMessages.java:37`。

## 自动合成、切石和放置方块如何避免误耗料？

自动合成器先设样板，再供实物；线程以配方存在、原料能抽取、产出能放入为工作条件，样板与槽位状态保存在机器。自动切石机按所选原版切石配方加工，末端槽塞满不会正常出货。放置机不是直接写方块 ID，而是用可翻转朝向的 `DirectionalPlaceContext` 调用 `BlockItem.place`。扩展可用带剩余容器的配方、满副产物槽、不可放目标各做一组对照。见 `src/main/java/me/jddev0/ep/block/entity/AbstractAutoCrafterBlockEntity.java:268`、`src/main/java/me/jddev0/ep/block/entity/AbstractAutoCrafterBlockEntity.java:368`、`src/main/java/me/jddev0/ep/block/entity/AutoStonecutterBlockEntity.java:157`、`src/main/java/me/jddev0/ep/block/entity/BlockPlacerBlockEntity.java:255`。

## 培育植物与晶体为什么会停？

植物舱按配方支持流体，开工还会用最大产出检查多个结果槽；晶体舱也按最大产出检查单个结果槽。配方匹配不能代替容量检查，植物舱有独立的流体存档逻辑。做新作物或随机晶体时，建议把流体选择和保底/极限产出设为数据，再用仅剩一个空位的仓格验证停机。见 `src/main/java/me/jddev0/ep/block/entity/PlantGrowthChamberBlockEntity.java:137`、`src/main/java/me/jddev0/ep/block/entity/PlantGrowthChamberBlockEntity.java:262`、`src/main/java/me/jddev0/ep/block/entity/PlantGrowthChamberBlockEntity.java:431`、`src/main/java/me/jddev0/ep/block/entity/CrystalGrowthChamberBlockEntity.java:164`。

## 物品怎么沿输送带分流、上坡并进入筒仓？

把装载器接到面朝目的地的输送带，使用合流、分流、切换或分拣节点再送入仓储。带体查下一段带或仓库的迎面物品能力，考虑上坡及下一格较低的同向下坡段；一次插入 1 个成功才提交。带上库存可同步给客户端，分拣配置单独入存档，筒仓显示长整型当前量和容量。新线路最值得测堵塞后恢复、旋转错接和不同速率汇流是否公平。见 `src/main/java/me/jddev0/ep/block/entity/ItemConveyorBeltBlockEntity.java:146`、`src/main/java/me/jddev0/ep/block/entity/ItemConveyorBeltSorterBlockEntity.java:119`、`src/main/java/me/jddev0/ep/block/entity/ItemSiloBlockEntity.java:57`。

## 液路如何抽取、过滤和储存？

泵要供电且工作槽有圆石；它记录扫描偏移，先检查目标能被桶抽取以及机内可接液，再尝试从世界抽取。管道按侧发现输入、输出端，扳手可改变接法；液罐有流体过滤与忽略 NBT 配置，另有创造型。过滤厂、灌装/排液机、转注机、冻结机及石头液化/凝固机是不同处理节点；转注机根据方向模式匹配流体且要留出物品输出位。扩展建议先测满罐、不同流体或组件、抽取完成前目标更换。见 `src/main/java/me/jddev0/ep/block/entity/AbstractFluidPumpBlockEntity.java:257`、`src/main/java/me/jddev0/ep/block/FluidPipeBlock.java:124`、`src/main/java/me/jddev0/ep/block/entity/FluidTankBlockEntity.java:119`、`src/main/java/me/jddev0/ep/block/entity/FluidTransposerBlockEntity.java:300`。

## 玩家经验可以作为流体使用吗？

在经验排口附近站立，蹲下可跳过玩家抽取；它还扫描经验球。服务端尝试将经验换成液态经验并输出，只有成功回调才扣玩家点数，容量不足则尝试较小数量。经验存储界面用点数显示；不要拿经验等级当作等差刻度。新终端可做限额领取，先测多人同时站上排口、旁观者与满罐。见 `src/main/java/me/jddev0/ep/block/entity/XPDrainBlockEntity.java:46`、`src/main/java/me/jddev0/ep/block/entity/XPStorageBlockEntity.java:52`。

## 便携电池、背包充电和电池矿车怎么补能？

将电具放入充电机或者携带经过充电站；充电站在服务端按范围查玩家并扫描物品栏，跳过死亡中的玩家。充电机与反向放电机不是同一个方向的设备；还有电池矿车及沿轨充/放电装置。物品电量由组件存储，电池矿车自有实体存档，不应用菜单数字替代。库存煤引擎还能从物品栏 tick 工作。新设备可测同类物品堆叠、满电和多个玩家竞争。见 `src/main/java/me/jddev0/ep/block/entity/ChargingStationBlockEntity.java:99`、`src/main/java/me/jddev0/ep/entity/AbstractMinecartBatteryBox.java:37`、`src/main/java/me/jddev0/ep/item/InventoryCoalEngineItem.java:122`、`src/main/java/me/jddev0/ep/EnergizedPowerMod.java:71`。

## 传送、时间、天气与灯光如何受控？

传送先给矩阵绑定地点，再装入并充满；服务端拒绝旁观者、未绑定及未满电，维度规则还有独立配置。时间和天气支持菜单请求及红石；天气信号 15/14/13 对应晴/雨/雷，持续天气升级需要逐 tick 供电，缺电清除选中状态。电灯由自己的 ticker 工作。扩展世界控制时先测权限、跨维度禁用、近乎满电和中途断电。见 `src/main/java/me/jddev0/ep/item/TeleporterMatrixItem.java:68`、`src/main/java/me/jddev0/ep/block/entity/TeleporterBlockEntity.java:196`、`src/main/java/me/jddev0/ep/block/entity/TimeControllerBlockEntity.java:70`、`src/main/java/me/jddev0/ep/block/entity/WeatherControllerBlockEntity.java:112`、`src/main/java/me/jddev0/ep/block/PoweredLampBlock.java:61`。

## 菜单、指南书、配置和数据生成各管什么？

玩家操作按钮发 C2S 意图，机器侧为权威；电、液、物品、侧配置和当前配方有 S2C 类型，扩菜单建议补菜单归属与输入范围检查。指南书页由 JSON 重载器读入，可移除页面，坏类型有错误分支。配置另有校验与默认写出；datagen 注册掉落、配方、模型、语言、标签、成就、书页和世界注册等提供器。必需 Mixin 配置单列共用和客户端目标，不能拿客户端 UI 入口代替专服初始化。见 `src/main/java/me/jddev0/ep/networking/ModMessages.java:19`、`src/main/java/me/jddev0/ep/loading/EnergizedPowerBookReloadListener.java:40`、`src/main/java/me/jddev0/ep/config/Config.java:79`、`src/main/java/me/jddev0/ep/datagen/EnergizedPowerDataGenerators.java:17`、`src/main/resources/energizedpower.mixins.json:5`。

## 纹理、模型与可见动画怎么对应？

热发电机为原版整立方体父模型，上下用顶图、四侧用侧图；侧图为 16×16，常见像素为橙 `#E77C56`、深橙 `#C15A36` 与深灰 `#2A2A2A`。基本输送带图为 16×256、灰 `#5F5F5F` 与锈橙 `#C65C35`，对应 16 张 16×16 的纵向帧。平带是 Y=1 的双面零厚平面，上面 UV `[16,16,0,0]`；升坡 Y=9 绕 X 轴 −45° 并 rescale。基本/快速 `.mcmeta` 分别写 2.5/1.5 且不插值（数值为归档声明，实际解码未验证）；静态液态经验按 0→19→1、每帧 2 tick 往返。带面贴图循环与实体渲染器绘制货物属于两层；样本未见这些对象使用骨骼控制器。见 `src/generated/resources/assets/energizedpower/models/block/heat_generator.json:2`、`src/main/resources/assets/energizedpower/models/block/item_conveyor_belt_flat_template.json:15`、`src/main/resources/assets/energizedpower/models/block/item_conveyor_belt_ascending_template.json:30`、`src/main/resources/assets/energizedpower/textures/block/item_conveyor_belt.png.mcmeta:4`、`src/main/resources/assets/energizedpower/textures/block/liquid_xp_still.png.mcmeta:3`、`src/main/java/me/jddev0/ep/block/entity/renderer/ItemConveyorBeltBlockEntityRenderer.java:33`。

## 附属兼容与四条发行线应如何区分？

Fabric 声明 EMI、JEI、REI 配方查看插件入口，CC:Tweaked 通过可用性判断再注册；缺附属时不要把其类放进必经路径。Fabric 以 Team Reborn Energy/Transfer 事务工作。1.21.1 NeoForge 3.0.13（`ed3e7650bb5aeca135113b56c979df7fe8039734`）改用 `IEnergyStorage` 和能力注册事件；26.4 Fabric 3.0.13（`411ebd685d3aa0c731a4cfdb07b7bc529aadd415`）仍导入 Team Reborn Energy；26.4 NeoForge 3.0.16 beta（`9a22f2c4ba9bee21cfd514ef3c6c1400d8c4aa12`）改为 `EnergyHandler`。四套仅核源码边界，不合并 API、配方或平衡数据；清单无该项目 Forge 样本。见主样本 `src/main/resources/fabric.mod.json:29`、`src/main/java/me/jddev0/ep/EnergizedPowerMod.java:67`；其余三样本分别见 `src/main/java/me/jddev0/ep/util/EnergyUtils.java:4`、`src/main/java/me/jddev0/ep/util/EnergyUtils.java:3`、`src/main/java/me/jddev0/ep/util/EnergyUtils.java:4`。

## 一个原创产线怎么验收？

可设计「断电不停货、余热慢重启」挑战：加工线由日照供电，电池经变压器保留余量，停供时把物品分拣进筒仓；夜间以邻接熔岩为回充源。先记录产物、带上货物、仓内库存和电池量，再断电、占满出口、拆下一段线路后重新连接；预期是物品守恒，且不因满槽继续消耗原料。这是建议测试，不是模组现成任务。参照 `src/main/java/me/jddev0/ep/block/entity/AbstractAutoCrafterBlockEntity.java:368`、`src/main/java/me/jddev0/ep/block/entity/ItemConveyorBeltBlockEntity.java:181`。

**未逐项核读：** 所有机器等级数值、每项配方与战利品、结构模板内容、各浏览器插件类别和 CC 外设方法、各工具手势、全部存档键和 Mixin 注入体、26.4 全量差异及素材独立权利。未运行构建或客户端，未验证动画解析、具体并行吞吐及跨版本存档。
