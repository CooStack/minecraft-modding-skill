# Applied Energistics 2 / 应用能源 2

本手册固定在 Minecraft Java 1.21.1、NeoForge 19.2.20、`tags/neoforge/v19.2.20`（提交 `ef54477d756dca07800904777b3b4b1f400f4bcb`）。清单没有同项目 Fabric 或 26.4 条目；归档的加载器描述也是 `src/main/neoforge.mods.toml:1`，不把类名里的 Fabric 字样当作发行证明。归档索引有 1,493 个代码文件、937 个配方、685 个模型、657 张纹理、41 项动画、102 项方块状态；重点区分 `appeng.api`、`me`、`parts`、`blockentity`、`crafting`、`menu`、`client` 和 `integration` 的职责。以下是静态核对；“建议”和“测试”均非上游已验证行为。

## 从陨石到可持续石英

用陨石罗盘找陨石，从核心获取起步材料；陨石放置器选萌芽石英并放置神秘方块，不要照搬旧版“找陨石箱”教程。萌芽块的服务端随机刻要抽中方向，邻格须可生长或是朝向相符的晶芽；成功成长后低品质母块仍可能退化，无瑕母块不走退化分支。生长加速器通电后给六邻接中符合标签的方块额外随机刻。做农场先保无瑕母块，附属宜通过标签接入并测遮挡和失电。`src/main/java/appeng/worldgen/meteorite/MeteoritePlacer.java:105` `src/main/java/appeng/worldgen/meteorite/MeteoritePlacer.java:221` `src/main/java/appeng/decorative/solid/BuddingCertusQuartzBlock.java:31` `src/main/java/appeng/blockentity/misc/GrowthAcceleratorBlockEntity.java:91`

## 充能、入水转换与压印

把赛特斯石英放入充能器；机器槽位和本地电量与网络分开，达到阈值且匹配配方才有机会把输入替换成输出。可充电工具走另一条分支，先吃本地缓冲、再从网取电。水中转化走独立配方逻辑。扩展优先加对应配方，测试满输出和不同输入侧。`src/main/java/appeng/blockentity/misc/ChargerBlockEntity.java:141-190` `src/main/java/appeng/recipes/transform/TransformLogic.java:184`

压印与熵操纵器据 1.21.1 `ef54477d756dca07800904777b3b4b1f400f4bcb`。压印器两次模拟都查内部结果槽 1，不查邻仓。有效任务因内槽堵塞暂停推进，不因此清进度；输入物品或组件改变会清任务和进度，纯数量变化例外。推进先试本地电量，不足改试网格，越过上限再模拟内槽。进入 smash 后不再取电；若持续调度，第 8 次回调实插无余量才耗料，PRESS 按上、下、中各一件，其他仅中料，第 16 次复位。邻仓只影响可选自动导出；不能从动画推断断网仍有调度。`src/main/java/appeng/blockentity/misc/InscriberBlockEntity.java:250-268,278-380,386-404,488-492,590-609`

## 熵操纵器会把方块变成什么？

方块使用路径要求电量严格大于 1600，并检查使用权限。服务端按模式查方块和流体状态，双模式先冷后热；冷热配方命中扣 1600，优先写方块，其次写流体对应方块，都没有就清空，另生成配方掉落。加热普通方块无匹配时尝试原地熔炼：任一掉落不可熔、熔回原方块或无结果都拒绝这一步；成功时首个非空气方块产物原地替换，没有则置空气，其余作为掉落。熔炼失败仍可尝试在邻位点火，邻位无权使用则拒绝。推论：附属优先定义明确的熵配方，不把未熔炼当作世界未变化；分别检查恰好 1600、混合掉落和仅流体输出。`src/main/java/appeng/items/tools/powered/EntropyManipulatorItem.java:73,119-198,201-215,221-279,283-314`

## 供电、缓冲与石英纤维

外部 FE 接能源接收器后注入 ME 能源服务，能源元件做缓冲；振动室也可燃烧燃料发电，剩余燃烧时间由机器存档。网络分别结算设备待机和频道消耗，不等于所有设备随时有频道。石英纤维连接两边能源服务，可让子网共用供电而不直接合成一个库存网络。开发用能源服务的模拟与提交语义，测试只接纤维时两个库存仍彼此不可见。`src/main/java/appeng/blockentity/networking/EnergyAcceptorBlockEntity.java:58` `src/main/java/appeng/blockentity/misc/VibrationChamberBlockEntity.java:130` `src/main/java/appeng/me/service/EnergyService.java:209` `src/main/java/appeng/parts/networking/QuartzFiberPart.java:80`

## 布线、频道和控制器为什么会掉线

按默认模式，小网没有控制器可用八频道；大型网络从合法控制器铺线，普通线通常八频道、致密线三十二。放多块控制器须检查整体结构，而不是把彼此冲突的控制器组当成扩大容量；路径服务在服务器刻末重算，将频道用量写回节点。供电正常却掉设备时先排查瓶颈，再看控制器和频道模式。附属设备只声明实际需求，回归测试用同一布线分别切断干线和电源。`src/main/java/appeng/me/pathfinding/ControllerValidator.java:69` `src/main/java/appeng/me/service/PathingService.java:92` `guidebook/ae2-mechanics/channels.md:1`

## 同一线缆格安装多个部件与外观层

对准线缆或相邻方块的面放终端、总线或面板；线缆宿主按面组织部件，外观板另存，不是把整格替换成装饰方块。容器把部件和外观分别写入 NBT，也分别同步给客户端；安装面占用、形状碰撞和外观遮挡应独立诊断。自定义部件优先走 `IPartItem`、宿主接口和部件能力注册，测试装拆外观前后同一面交互与掉落是否一致。`src/main/java/appeng/parts/CableBusContainer.java:169` `src/main/java/appeng/parts/CableBusContainer.java:791`

## 磁盘、驱动器、ME 箱与容量

磁盘放驱动器可加入网络存储；ME 箱装单盘，也可直接看盘内容。驱动器向存储服务挂载磁盘仓，盘内键和数量由盘物品持久化，而不是由终端保存。排查“还有字节但存不进”时，同时看类型上限、每类型开销和分区；物品与流体不能按同一个显示单位换算。附属新介质走存储盘注册与键类型接口，测试最后字节和最后一种键。`src/main/java/appeng/blockentity/storage/DriveBlockEntity.java:385` `src/main/java/appeng/init/internal/InitStorageCells.java:74` `src/main/java/appeng/me/cells/BasicCellInventory.java:187` `src/main/java/appeng/me/cells/BasicCellInventory.java:337`

## 分区、批量倒盘和回收

用元件工作台改盘的过滤和升级，配置保存在盘侧；用 ME IO 端口按方向在盘与网之间搬运，按满空条件把盘移到输出槽。断网、满盘或接收端拒绝时，测试不应假定在一刻内倒完。便携盘可从手持或快捷键开自己的菜单，不能当成远程联网终端。物质聚合器则按设置销毁输入或累积资源产出，输出槽满要保留待转化余量；附属扩展先测试模拟调用不改库存。`src/main/java/appeng/blockentity/misc/CellWorkbenchBlockEntity.java:141` `src/main/java/appeng/blockentity/storage/IOPortBlockEntity.java:264` `src/main/java/appeng/items/tools/powered/AbstractPortableCell.java:64` `src/main/java/appeng/blockentity/misc/CondenserBlockEntity.java:105`

## 一张网怎样读写外部库存

把存储总线朝外部箱子或流体设备，用优先级、过滤和访问模式决定网络能看到及能写入什么。相邻库存仍属外部设备；总线更新目标后把适配库存挂给网络。网络写入逐优先级处理，同级先问偏好接收该键的库存，并阻止递归重入。附属以 `MEStorage` 或 NeoForge 能力接入，测试变更相邻面、能力失效和总线接接口时的循环风险。`src/main/java/appeng/parts/storagebus/StorageBusPart.java:327` `src/main/java/appeng/parts/storagebus/StorageBusPart.java:454` `src/main/java/appeng/me/storage/NetworkStorage.java:93`

## 输入输出总线、接口与红石控制

输入总线定期从外设拉货，输出总线按槽配置发指定键，有合成卡时可转为请求；接口可对外暴露库存或维护配置的本地缓冲。库存或能源发信器把观察值和阈值变成红石，可拿来控制总线或开关总线。过滤、请求和缓冲属于各部件；缺货、外机堵塞与红石禁用应分别排查。扩展以服务端调度及相邻能力为界，测试缺货补产时不会重复提交任务。`src/main/java/appeng/parts/automation/ImportBusPart.java:57` `src/main/java/appeng/parts/automation/ExportBusPart.java:122` `src/main/java/appeng/helpers/InterfaceLogic.java:411` `src/main/java/appeng/parts/automation/AbstractLevelEmitterPart.java:158`

## 成型面板与破坏面板如何同世界交互

在子网上把成型面板朝目标格安装，它本质是可挂载的写入目标，按筛选把网络物资放入世界；破坏面板则通过碰撞或网格刻尝试回收，按物品或流体策略将产物送进网。配置归部件，方块状态归世界；网仓拒收、目标被占、方块或流体不适配都应覆盖。原创玩法可做“蓄水池回收线”，先测试仓库满时不吞流体、清空后能恢复。`src/main/java/appeng/parts/automation/FormationPlanePart.java:232` `src/main/java/appeng/parts/automation/AnnihilationPlanePart.java:227` `src/main/java/appeng/parts/automation/AnnihilationPlanePart.java:302`

## P2P 调谐与量子桥不是同一种连接

借调谐物把 P2P 端改成 ME、物品、流体、红石等类型，再用内存卡配输入和输出；部件保存频率，当前网络的 P2P 服务按频率找端点。ME P2P 重建端点连接，但中转网本身不等于承载网。量子桥是两套完整多方块配成对奇点，按正负频率找远端且两边活动才建网格连接，失效则拆连接。扩展时测试频率冲突、错型、卸载和断电。`src/main/java/appeng/parts/p2p/P2PTunnelPart.java:179` `src/main/java/appeng/me/service/P2PService.java:137` `src/main/java/appeng/parts/p2p/MEP2PTunnelPart.java:162` `src/main/java/appeng/me/cluster/implementations/QuantumCluster.java:71`

## 有线、无线终端与服务端校验

有线终端浏览网络库存，合成终端多一个工作台界面；无线终端先与接入点绑定并充电，增强卡提升覆盖。手持终端的组件保存绑定维度与坐标，服务端由接入点找网；使用时另查范围及供电，绑定成功不等于随处可用。操作包也拒绝已切换菜单的容器编号。扩展菜单用服务端库存和链路校验，测试换维度、旧包和原接入点被拆。`src/main/java/appeng/items/tools/powered/WirelessTerminalItem.java:145` `src/main/java/appeng/helpers/WirelessTerminalMenuHost.java:213` `src/main/java/appeng/core/network/serverbound/MEInteractionPacket.java:43`

## 怎样编码样板并接外部机器

用样板编码终端选择合成、处理、锻造或切石，编码将输入和产出写入样板物品，再把盘状样板放至供应器，供网络登记可生产项。合成样板可由邻接分子装配室执行；处理样板由供应器发料给外机，需要另外安排有效回流，不会替任意机器理解配方。供应器记录阻塞与锁定，装配室也可因槽位或输出堵塞停顿；扩展先做会拒收的机器，验证半批发料不会造成重复。`src/main/java/appeng/menu/me/items/PatternEncodingTermMenu.java:342` `src/main/java/appeng/helpers/patternprovider/PatternProviderLogic.java:304` `src/main/java/appeng/blockentity/crafting/MolecularAssemblerBlockEntity.java:146`

## 自动合成如何规划、执行和取消

终端点击请求后，合成服务先发起依赖计算，再提交给合适的 CPU，多方块 CPU 的存储容量和并行组件影响调度。CPU 暂存原料，向供应器派发并按等待清单接回产物；取消不是把外机已经拿走的材料倒带，而是结束任务并尽力回存 CPU 内剩余物资，主存满则余量仍留 CPU。原创测试做两级依赖，在途取消后填满磁盘，再腾空间验证库存守恒。`src/main/java/appeng/me/service/CraftingService.java:347` `src/main/java/appeng/crafting/execution/CraftingCpuLogic.java:181` `src/main/java/appeng/crafting/execution/CraftingCpuLogic.java:362`

## 空间塔、空间存储与区块锚

空间塔围出有效区域，将空间元件送入空间 IO 端口再脉冲触发。端口在服务器队列处理跨世界切换；只有节点活动、区域有效、电量试算通过且事件未取消才尝试空间移动，成功才正式扣电并换槽。区块锚另行登记和释放需要加载的区块，不是空间存储的一部分。附属有方块实体要考虑移动策略；测试断电、输出占用、事件拒绝和搬运后数据恢复。`src/main/java/appeng/blockentity/spatial/SpatialIOPortBlockEntity.java:126` `src/main/java/appeng/blockentity/spatial/SpatialAnchorBlockEntity.java:332` `src/main/java/appeng/init/internal/InitBlockEntityMoveStrategies.java:1`

## 工具配置、注册与集成从哪里接

用内存卡复制支持的设备配置，通用导出以物品数据组件保存，目标导入时只消费支持的字段；P2P 有独立的频率用途。注册先走 `AppEngBase` 的方块、物品、配方与格网服务入口，稳定后再初始化磁盘、调谐、升级；部件能力事件区分 NeoForge 原生能力和 AE2 网格。EMI、REI 有配方适配源码，Curios 有独立集成，Jade、WTHIT、TOP 有提示模块；只证明代码存在，不保证某组版本能同装。建议以“外部流体加工机 + Jade 状态”验证缺依赖也能加载、装依赖才出现联动。`src/main/java/appeng/items/tools/MemoryCardItem.java:80` `src/main/java/appeng/core/AppEngBase.java:123` `src/main/java/appeng/core/AppEngBase.java:204` `src/main/java/appeng/init/InitCapabilityProviders.java:61` `src/main/java/appeng/integration/Integrations.java:27`

## 从模型 UV 与动画识别设备是否运行

充能器用 64×64 图集，非透明像素主色含银灰 `#D5D6DC`、蓝灰 `#4D4D67`、深灰 `#413F54`，另有紫色 `#915DCD`。模型上盖 `[2,14,2]` 到 `[14,16,14]`，朝上 UV `[0,0,3,3]`；下盖、侧夹和后柱另切 UV，别用整方块替代。控制器灯纹理 16×192，十二帧默认顺序、每帧 25 刻并插值；分子装配室灯 0–11、每帧 3 刻，工作中物品的动态渲染另读装配室状态，不用图集帧推算产出。扩展可原创“堵塞琥珀灯”，测失电、运行、满输出三态；上游模型贴图受授权范围限制，不要直接搬用。`src/main/resources/assets/ae2/models/block/charger.json:31` `src/main/resources/assets/ae2/textures/block/controller_lights.png.mcmeta:2` `src/main/resources/assets/ae2/textures/block/molecular_assembler_lights.png.mcmeta:3` `src/main/java/appeng/client/render/crafting/MolecularAssemblerRenderer.java:61`

## 阅读缺口

未逐项通读数据生成、全部资源、完整配方/进度/村民表、其它供电变体、工具和装饰、所有客户端效果及每个第三方适配的初始化与回调；方块实体迁移策略与保存恢复也未穷尽。村民入口见 `src/main/java/appeng/core/AppEngBase.java:160`。未运行客户端、自动化测试或任何附属组合；没有在本清单外推断其他加载器或 26.4 行为。
