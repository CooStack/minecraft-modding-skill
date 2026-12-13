# 气动工艺（PneumaticCraft: Repressurized）

概览：以 Minecraft **1.21.1 / NeoForge 8.2.24** 为正文基线，发行标签 `tags/8.2.24`，提交 `74ae220c0a8bc37de8562567bbf2d5653b89110c`；构建属性中的 NeoForge 是 21.1.265（`gradle.properties:12`）。项目清单无同项目的 Forge、Fabric 或 26.4 快照，不把历史兼容类当作其他加载器支持。本手册静态抽查归档和索引：1,534 份 Java，含 134 份 API 源码；主要包包括无人机拼图 98、网络 82、方块 77、客户端界面 60、注册 28；另有 529 个模型、533 张贴图、751 个配方条目。入口将方块、物品、流体等交给延迟注册，同时挂能力与游戏事件（`src/main/java/me/desht/pneumaticcraft/PneumaticCraftRepressurized.java:83`、`src/main/java/me/desht/pneumaticcraft/PneumaticCraftRepressurized.java:125`）。

## 压缩铁从哪来，油从哪找？

游戏内将配方允许的物品掉落物置于爆炸影响内，爆炸事件按受影响物品尝试合成，配方决定输入、输出和损耗；不是所有爆炸波及的物品都会变成材料。油湖则是世界生成，表层与地下有不同放置规则，不由加工机凭空产生。扩展整合包时，把入门材料来源与是否开启油湖分开验证。`src/main/java/me/desht/pneumaticcraft/common/event/MiscEventHandler.java:149`；`src/main/java/me/desht/pneumaticcraft/datagen/ModWorldGenProvider.java:59`。

## 怎样产气、稳压和控制管路？

固体燃料放进空气压缩机，接对管口；服务端按原版熔炉燃烧值补燃料，产气受速度升级和热效率影响。另有手动、液燃、太阳能、热力、静电及能量转换设备。机器气量归空气处理器，压力受容积和压力等级影响；过压存在泄漏、损坏风险。管路真连通与显示连通分开，按面装模块且同一根只允许一个串联模块；模块类型与参数保存到管段。扩展先测单机停机后储气是否仍越线，再接安全阀和支路。`src/main/java/me/desht/pneumaticcraft/common/block/entity/compressor/AirCompressorBlockEntity.java:97`；`src/main/java/me/desht/pneumaticcraft/common/capabilities/MachineAirHandler.java:126`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/tube/PressureTubeBlockEntity.java:69`。

## 怎样让物品通过压力室？

围出空腔，装阀门并连接气路；用压力室接口做自动进出料，勿把阀门本体当物品能力。结构形成时指定主阀，同室其他阀接入气路；腔内库存与配方候选由主阀处理。缺材料或压力不足不产出，完成前先模拟输出；成型时会保留压力，不能靠拆装扩容取免费气。新增配方应用混料、满仓和拆装测一次。`src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/PressureChamberValveBlockEntity.java:145`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/PressureChamberValveBlockEntity.java:358`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/PressureChamberValveBlockEntity.java:636`。

## 热量怎么搬运和利用？

接热管、散热片或涡流管，先认清暖端与冷端，别把温度当压力表。涡流管有热端、冷端及连接换热体，各自建模，冷端另行保存；默认换热体是热端。热框冷却则属于独立配方，不是任意物品接触冷面就转换。扩展时宜把各面的换热权限和环境散热分开，检查反向安装及停气后的余热。`src/main/java/me/desht/pneumaticcraft/common/block/entity/heat/VortexTubeBlockEntity.java:39`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/heat/VortexTubeBlockEntity.java:72`；`src/main/java/me/desht/pneumaticcraft/common/recipes/machine/HeatFrameCoolingRecipeImpl.java:35`。

## 炼油、热压加工与混液怎样接线？

原油进炼油控制器，旁接足够的炼油输出方块；同输入可用时，控制器优先匹配现有输出数能承载的多产物配方。热压加工厂的配方可能同时要求物品、流体、压力与温度区间；缺料或温度越界不会正常推进，成品也受输出空间限制。混液机有两入一出液罐及物品输出，按匹配配方的压力和时间加工。扩展优先写数据配方，分别测端口少一个、副产物出口满和热端断开。`src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/RefineryControllerBlockEntity.java:130`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/ThermoPlantBlockEntity.java:174`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/FluidMixerBlockEntity.java:133`。

## 电路板为什么要先曝光再蚀刻？

给紫外箱供压，放空板；曝光越高，每提升一点所需间隔越长，速度升级可缩短间隔。曝光值写在板的物品组件里，移出不丢；蚀刻槽接受已曝光的板，在酸槽中推进蚀刻，结束时取曝光值参与随机判定，并非提前取出也必定成功。扩展可比较提早取板的期望产量与满曝光耗时，避免只比较单块最快速度。`src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/UVLightBoxBlockEntity.java:202`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/EtchingTankBlockEntity.java:104`。

## 装配线怎么识别平台、机械臂和程序？

给控制器装钻孔、激光或组合程序并供气，按程序配平台、输入输出机及机械臂。程序在控制器槽中，协作机器由控制器重新发现；缺件、重复机器或校验失败会挡住执行，正常时程序逐步执行并决定耗气。想做新工艺时优先复用装配配方；新步骤应验证缺机器、本轮换程序和回原位相互不串。`src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/AssemblyControllerBlockEntity.java:89`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/AssemblyControllerBlockEntity.java:105`。

## 怎样给无人机写程序，而不是只放一架机器？

在编程器摆拼图，用坐标、过滤条件、变量和跳转组成任务，再写入可编程物品；非创造模式需要足量拼图片，不足即终止。编辑板、物品里的程序和实体的执行上下文是三层数据：AI 管理器把控件接成流程、保存变量，切换活跃控件并调度目标。可编程控制器和专用物流、采收、警戒、拾取型无人机不宜视为同一套操作。扩展新控件先测空参数、跳转环、返回原点及保存重载。`src/main/java/me/desht/pneumaticcraft/common/block/entity/drone/ProgrammerBlockEntity.java:233`；`src/main/java/me/desht/pneumaticcraft/common/drone/ai/DroneAIManager.java:229`。

## 物流框怎样分配物品与流体？

把提供与请求框贴到对应库存或罐，配过滤与优先级，再让物流无人机覆盖。管理器按框查找请求与供应，能优先投递手上已有货物；流体先模拟排出或填充，有无人机访问约束时跳过被挡的框。货物在实际处理器里，框只描述如何供需，任务也还要复查有效性。扩展测两个同优先级请求者轮转，以及匹配后容器被移走的情况。`src/main/java/me/desht/pneumaticcraft/common/drone/LogisticsManager.java:66`；`src/main/java/me/desht/pneumaticcraft/common/drone/LogisticsManager.java:168`。

## 阿马德龙为什么能接单却不一定交货？

用交易平板绑定物品、液体收付位置再打开订单；绑定位置和购物车由平板保存。报价管理器把活跃、定期、村民及玩家报价编入交易，另有库存、补货与出售款项处理；报价和库存变化不是改客户端界面就会生效。为自动商店扩展报价时，请分别测试物品和流体目标失效、库存不足及退款路径，不把报价列表当交付证明。`src/main/java/me/desht/pneumaticcraft/common/item/AmadronTabletItem.java:82`；`src/main/java/me/desht/pneumaticcraft/common/amadron/AmadronOfferManager.java:173`；`src/main/java/me/desht/pneumaticcraft/common/recipes/amadron/AmadronPlayerOffer.java:155`。

## 装备和远程接口怎么补气？

将支持压力能力的装备放到充气站，服务端寻找可充对象并处理；气动护甲的储气和升级随物品，跳跃、挖掘、喷气靴姿势、目标警示等由玩家事件驱动。空中接口绑定玩家，可给库存里的设备供气，与实体是否在线、维度黑名单、禁用标签及设备工作条件有关。扩展升级应验证离线、换维度、满充和无气，再决定是否额外显示状态。`src/main/java/me/desht/pneumaticcraft/common/block/entity/utility/ChargingStationBlockEntity.java:115`；`src/main/java/me/desht/pneumaticcraft/common/event/PneumaticArmorHandler.java:225`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/utility/AerialInterfaceBlockEntity.java:265`。

## 升降、抽液和输送各自怎么自动化？

升降机由基座、框架和呼叫器配合，基座计算共享信号、最大高度并移动台面上的实体；结构刷新与可达高度不是红石电平本身。气举泵放入管材并供压，以抽液或收管模式运行，泵存深度和流体；中途断管会被检查。空气炮则从 GPS 槽取目标、按触发发射游戏内载荷，不是物流框的无实体传送。扩展可在途断红石、停气或拆目的地，分别检查恢复行为。`src/main/java/me/desht/pneumaticcraft/common/block/entity/elevator/ElevatorBaseBlockEntity.java:378`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/utility/GasLiftBlockEntity.java:132`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/utility/AirCannonBlockEntity.java:206`。

## 刷怪核心和真空陷阱怎么接成链？

刷怪笼提取器可推进核心提取，运行中可能出现防御者；核心装入增压刷怪机后，有足够压力且红石允许才尝试生成，碰撞及附近实体数均可能阻止生成。真空陷阱另行筛选附近实体、吸收并维护自己的物品和经验液库存。扩展时先测满槽、无效核心和过量实体，再考虑自动排空经验液。`src/main/java/me/desht/pneumaticcraft/common/block/entity/spawning/SpawnerExtractorBlockEntity.java:147`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/spawning/PressurizedSpawnerBlockEntity.java:102`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/spawning/VacuumTrapBlockEntity.java:155`。

## 通用传感器和安全站怎样约束远程控制？

通用传感器按所选设定、范围及升级更新状态和红石输出，部分事件另走事件入口。安全站持有所有者、信任名单和入侵状态，可在玩法界面攻防；遥控器编辑另外检查所链接的安全设置。新增远程控件别仅隐藏按钮：菜单和服务端也要判断目标、权限与当前可编辑性。建议测安全站重启时持有旧遥控器、跨区块和改权限。`src/main/java/me/desht/pneumaticcraft/common/block/entity/utility/UniversalSensorBlockEntity.java:129`；`src/main/java/me/desht/pneumaticcraft/common/block/entity/utility/SecurityStationBlockEntity.java:385`；`src/main/java/me/desht/pneumaticcraft/common/item/RemoteItem.java:135`。

## 界面按键、数据保存与配方如何扩展？

玩家界面按钮经网络注册的载荷抵达服务端，通用按钮只交给当前实现相应接口的菜单；这不是允许客户端任改方块实体。机器状态留在方块实体、便携状态走物品组件、配方经独立类型和序列化器注册，能力提供自动化端口。扩展时将存档字段、界面同步字段和操作请求分开，验证关界面后的请求及换存档重载。`src/main/java/me/desht/pneumaticcraft/common/network/NetworkHandler.java:59`；`src/main/java/me/desht/pneumaticcraft/common/network/PacketGuiButton.java:54`；`src/main/java/me/desht/pneumaticcraft/CapabilitySetup.java:23`。

## 贴图、UV 与机械动画怎样互相对应？

默认无人机图集 128×128，非全透明像素最常见的颜色为深灰褐 `#363130`、淡蓝 `#DCECFA`、白 `#FFFFFF`。模型以 128×128 烘焙，机身主盒 8×4×24，盒 UV 原点 `(0,93)`；四翼各挂旋翼子件。转速每 tick 按分支加减 0.04、夹至 0–1，累加到角度；客户端用前后帧插值，两组旋翼方向相反。装配钻头同样有旧角度，渲染时按部分刻插值；压室墙 16×16，主色深灰褐 `#423D3B`，普通窗 16×16 与 Fusion 128×128 资源分目录。做新外观先保留旋翼枢轴并核查 UV，另测跨一整圈时是否跳帧。`src/main/java/me/desht/pneumaticcraft/lib/Textures.java:248`；`src/main/java/me/desht/pneumaticcraft/client/model/entity/drone/ModelDrone.java:61`；`src/main/java/me/desht/pneumaticcraft/client/model/entity/drone/ModelDrone.java:165`；`src/main/java/me/desht/pneumaticcraft/common/entity/drone/DroneEntity.java:535`；`src/main/java/me/desht/pneumaticcraft/client/render/blockentity/AssemblyDrillRenderer.java:104`。

## 哪些附属兼容有接入证据？

管理器按配置与已加载模组发现兼容，区分显式和隐式初始化。玩家可从 JEI 查机器配方、Patchouli 看手册、Jade 看压力与红石等信息；Curios、CC:Tweaked、AE2、Mekanism、Create、Fusion、FTB 系列与 Cold Sweat 也有当前发现入口或桥接。源码内注释掉的旧对接不算可用，列名也不等于任何对方发行版均匹配。新增桥接应验证缺依赖时能加载，再测装上依赖后能力与交互，不把第三方类强绑到通用入口。`src/main/java/me/desht/pneumaticcraft/common/thirdparty/ThirdPartyManager.java:67`；`src/main/java/me/desht/pneumaticcraft/common/thirdparty/ThirdPartyManager.java:111`。

## 原创玩法：如何设计会停机但能恢复的供板站？

提案，非现有玩法：做一套「限压交付」实验，让压力室供板、槽中处理、物流框分发；低压先停止新单，保留在制板，恢复后再提交。用同一批编号输入，分别注入低压、满输出、封物流路径、重载存档四种故障；观察是否保留在制品、解除故障后是否恢复且无重复交付。以压力室模拟输出和任务二次有效性判断为设计参照，不要求跨设备共享事务或直接读对方内部状态。`src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/PressureChamberValveBlockEntity.java:358`；`src/main/java/me/desht/pneumaticcraft/common/drone/LogisticsManager.java:267`。

## 未逐项阅读与验证的范围

静态核对覆盖入口及代表性实现，未逐条阅读全部拼图、管模块、护甲升级、村民/战利品、半方块、装饰设备、枪械、实体黑客条目、数据生成、第三方安装组合与资源许可；未执行上游或运行客户端。若要补全攻防类与世界规则，先沿游戏事件注册复查实际触发，不用旧分支补齐空缺。`src/main/java/me/desht/pneumaticcraft/PneumaticCraftRepressurized.java:91`。
