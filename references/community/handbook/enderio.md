# Ender IO / 末影接口

概览：本文针对 NeoForge 1.21.1、`v8.2.14-beta`，提交 `4c482da69e76f2b46bfeeac64ef0ac277c318eaa`。清单中同项目仅此一条，归档的加载器模板也是 NeoForge；没有同清单可对照的 Fabric、Forge 或 26.4 源码，不把旧版教程当成此版规则。索引统计 Java 1235 文件：`enderio` 1046、`endercore` 131、附属导管 58；主模组 `content` 以机器 138、导管 56、过滤 49、涂装 26、工具 19 个文件为主。资源索引有配方 2246、模型 1134、方块状态 828、纹理 645、动画 44（含生成资源，不等于独立玩法数）。下文行号按同提交归档，略去首层目录。

## 配置、数据包和物品状态分别在哪里？

装载时分别注册基础、机器、导管配置，客户端外观配置与通用配置分开。主入口依次注册方块、方块实体、菜单、配方、物品组件、流体及附件，另将导管作为带 Codec 的数据包注册表。改配方用数据包；添加新的行为类别须配套注册类型，不是只加 JSON。灵魂、液体、探针配置等随物品走的状态有独立组件，不能只改世界里的方块实体 NBT；扩展应分测放置、拾取和进服同步。`enderio/src/main/java/com/enderio/enderio/EnderIO.java:87` `enderio/src/main/java/com/enderio/enderio/EnderIO.java:140` `enderio/src/main/java/com/enderio/enderio/init/EIODataComponents.java:43`

## 怎样在同一格布线、升级或拆线？

在已有导管束上继续放置，可叠不同类型；基础目录含三级能源、流体、物品以及红石，不是一个导管切换用途。束检查容量和重复项，有替换候选时原位升级并按新规格复制连接容器、清邻接缓存；无候选且已有兼容类型则拒绝。拆除走单导管入口，连接槽库存另有掉落处理。加新品种时测满束升级拒绝、升级缓存重取与拆除退款。`enderio/src/main/java/com/enderio/enderio/init/EIOConduits.java:11` `enderio/src/main/java/com/enderio/enderio/content/conduits/bundle/ConduitBundleBlockEntity.java:514` `enderio/src/main/java/com/enderio/enderio/content/conduits/bundle/ConduitBundleBlockEntity.java:656`

## 接口、过滤、红石与探针怎么排故？

打开束的侧面连接界面，先选目标导管，再检查插入、抽取配置、颜色和过滤槽；同格并不代表各类导管会共享过滤条件，未开放菜单的类型也不能用同一套界面。束按导管和面保管连接配置及库存，探针把可复制的连接设置存到物品组件的映射中，再向另一面粘贴，不能当物品或过滤模块搬运器。扩展过滤时测试同色不同方向、红石开关与粘贴目标缺少对应类型。`enderio/src/main/java/com/enderio/enderio/content/conduits/bundle/ConduitBundleBlockEntity.java:300` `enderio/src/main/java/com/enderio/enderio/content/conduits/bundle/ConduitBundleBlockEntity.java:813` `enderio/src/main/java/com/enderio/enderio/content/conduits/probe/ConduitProbeItem.java:85`

## 区块卸载和中段断开之后，网络数据去哪里？

设备变化触发束重算邻接，再按导管或机器端点建立连接；能力缓存失效也有入口。网络查询分节点、区块终端和颜色通道的插入/抽取集合，不宜把所有机器格每刻扫一遍。世界侧 `SavedData` 持有网络、区块索引及未加载节点；束从中领取节点，与附着在束上的各面配置不是同一份数据。建议让一条跨三块区的线先卸载两端、拆中段再加载，检查未加载节点重接和旧端点不残留；不要假设未加载设备仍传输。`enderio/src/main/java/com/enderio/enderio/content/conduits/bundle/ConduitBundleBlockEntity.java:982` `enderio/src/main/java/com/enderio/enderio/content/conduits/network/ConduitNetworkSavedData.java:46` `enderio/src/main/java/com/enderio/enderio/api/conduits/network/ConduitNetwork.java:117`

## 通用机器：为什么通了电还是不动？

先看电容要求、红石控制、输入是否匹配、输出是否塞满，再用 GUI 配置具体面的输入、输出或关闭；朝向会换算，不能把世界北面直接当机器的“后”。机器基类服务端 tick 管理更新和资源分发，库存、面模式及同步状态由方块实体管理；不支持该面模式时设置会拒绝。新增机器优先复用槽布局和面能力，测试旋转、锁面和掉方块后状态恢复，而不是用客户端活动指示灯判断生产成功。`enderio/src/main/java/com/enderio/enderio/foundation/block/entity/MachineBlockEntity.java:118` `enderio/src/main/java/com/enderio/enderio/foundation/block/entity/MachineBlockEntity.java:263` `enderio/src/main/java/com/enderio/enderio/foundation/block/entity/MachineBlockEntity.java:544`

## 火烧基岩、合金炉、研磨和切片如何衔接？

燧石点燃基岩上方是无限粉的入门路线；管理器由邻居通知跟踪火的位置并在服务器 tick 驱动，实际产物和条件由火焰配方匹配，不是点火立即吐出。做出机器后，合金炉根据所选熔炼/合金模式拒绝不对应的配方； SAG 磨粉机另有研磨球数据与累计损耗，切片机校验斧槽并在任务阶段消耗输入。任务和磨球损耗有存档，扩展时分别测熄火、切模式、磨球耗尽、加工中卸载和输出满格。`enderio/src/main/java/com/enderio/enderio/content/fire_crafting/FireCraftingManager.java:132` `enderio/src/main/java/com/enderio/enderio/content/machines/alloy/AlloySmelterBlockEntity.java:318` `enderio/src/main/java/com/enderio/enderio/content/machines/sag_mill/SagMillBlockEntity.java:202` `enderio/src/main/java/com/enderio/enderio/content/machines/slicer/SlicerBlockEntity.java:144`

## 怎样混合、储存、抽取与回填液体？

Vat 分输入槽罐和输出槽罐，按流体及物料匹配配方，产物必须先模拟完整填入才允许提交。普通与强化储罐使用不同布局，可对带流体能力的容器进出液，也有罐内配方和工具修复入口。Drain 按范围扫描并只处理源液；Niard 从内部罐回填，每次至少需要一桶且格子必须合格。液量由对应罐保存，扩展应测不同液体混入、非源格、半满输出和“模拟成功但执行前环境变化”。`enderio/src/main/java/com/enderio/enderio/content/machines/vat/VatBlockEntity.java:220` `enderio/src/main/java/com/enderio/enderio/content/storage/fluid_tank/FluidTankBlockEntity.java:234` `enderio/src/main/java/com/enderio/enderio/content/machines/drain/DrainBlockEntity.java:160` `enderio/src/main/java/com/enderio/enderio/content/machines/niard/NiardBlockEntity.java:99`

## 发电、并网储电和随身补电怎样选？

燃料进斯特林机；不生成且缓存未满才尝试新燃料，电容要求仍由机器检查。太阳能板检查天空、维度、天气及绑定灵魂相关条件，Soul Engine 依据灵魂数据周期性消耗合格液体，缓存不能收电时不应视为正常发电。电容库登记网络节点，侧面模式与显示可调；无线充电器只向可接收能量的物品能力充电，距离由机器范围限定。建议做遮天切换、满库燃料边界与范围内外对照。`enderio/src/main/java/com/enderio/enderio/content/machines/stirling_generator/StirlingGeneratorBlockEntity.java:86` `enderio/src/main/java/com/enderio/enderio/content/machines/solar_panel/SolarPanelBlockEntity.java:192` `enderio/src/main/java/com/enderio/enderio/content/machines/soul_engine/SoulEngineBlockEntity.java:162` `enderio/src/main/java/com/enderio/enderio/content/machines/capacitor_bank/CapacitorBankBlockEntity.java:111` `enderio/src/main/java/com/enderio/enderio/content/machines/wireless_charger/WirelessChargerBlockEntity.java:72`

## 灵魂瓶、灵魂绑定器和电动刷怪笼如何分工？

先用空灵魂瓶对生物交互；捕获、释放及回收空瓶是独立分支，目标失效会失败。灵魂绑定器把灵魂瓶、配方材料和液态经验交给配方任务，液体在机器罐中；电动刷怪笼另存绑定灵魂和工作模式，生成模式检查实体黑白名单，捕获任务检查空瓶和输出是否可合并，不是任意灵魂都能刷。扩展可测同种但组件不同的瓶、拆装机器后保留灵魂和切模式时的占槽。`enderio/src/main/java/com/enderio/enderio/content/tools/vials/SoulVialItem.java:115` `enderio/src/main/java/com/enderio/enderio/content/machines/soul_binder/SoulBinderBlockEntity.java:251` `enderio/src/main/java/com/enderio/enderio/content/machines/powered_spawner/PoweredSpawnerBlockEntity.java:115`

## 农场与真空机器如何联动？

农业站放种子和工具并设置范围；扫描土地时先继续现有任务，再查新的任务候选，种子按象限选，电量不够不进入工作。范围与绑定灵魂在机器侧，数据重载时会更新缓存。掉落物可交给真空箱，经验球另走经验真空设备；共同基类在未被红石封锁时吸引候选实体，入箱、入罐是各子类职责。新增作物应单测错误工具、库存已满、范围外实体及滤除目标，不要只验证能否看到吸引效果。`enderio/src/main/java/com/enderio/enderio/content/machines/farming_station/FarmingStationBlockEntity.java:130` `enderio/src/main/java/com/enderio/enderio/content/machines/farming_station/FarmingStationBlockEntity.java:193` `enderio/src/main/java/com/enderio/enderio/content/machines/vacuum/VacuumMachineBlockEntity.java:62`

## 四种生物方尖碑有什么不同？

装好供电，按型号设置范围与灵魂过滤；通用基类在服务端注册区域、更新过滤状态并逐刻处理电耗。吸引碑主动找目标并驱动靠拢，规避碑和迁移碑都接生成事件但意图不同，抑制碑接传送事件而不是替代生成过滤。范围外或未激活不能按有效处理；抑制碑还覆写了过滤要求。扩展应测边界跨区块、多个区域重叠，以及移除碑后事件不再命中。`enderio/src/main/java/com/enderio/enderio/content/machines/obelisks/ObeliskBlockEntity.java:59` `enderio/src/main/java/com/enderio/enderio/content/machines/obelisks/attractor/AttractorObeliskBlockEntity.java:114` `enderio/src/main/java/com/enderio/enderio/content/machines/obelisks/aversion/AversionObeliskBlockEntity.java:68` `enderio/src/main/java/com/enderio/enderio/content/machines/obelisks/relocator/RelocatorObeliskBlockEntity.java:71` `enderio/src/main/java/com/enderio/enderio/content/machines/obelisks/inhibitor/InhibitorObeliskBlockEntity.java:68`

## 天气碑、经验碑和附魔台怎样操作？

天气碑放火箭和配方要求的流体，服务器按天气配方任务处理；不是红石一触发就一定换天气。经验碑菜单可按级取存或全量取存，背后的余额是机器罐中的液态经验；经验棒则通过目标面的流体接口交换，方向不开放不能操作。附魔器扫描槽位生成预览，取出成品才走消耗分支；不能凭预览物判断输入已扣。建议测刚好一级、只够部分、液罐上限以及预览后替换材料。`enderio/src/main/java/com/enderio/enderio/content/machines/obelisks/weather/WeatherObeliskBlockEntity.java:69` `enderio/src/main/java/com/enderio/enderio/content/machines/obelisks/xp/XPObeliskBlockEntity.java:101` `enderio/src/main/java/com/enderio/enderio/content/tools/ExperienceRodItem.java:33` `enderio/src/main/java/com/enderio/enderio/content/enchanter/EnchanterBlockEntity.java:110`

## 自动合成器与脉冲漏斗如何做成批生产？

Crafter 用幽灵格指定摆法，真实槽投料；服务器检查配方和动力、处理输出缓存，再提交合成，幽灵格不能当库存。Impulse Hopper 同样可设幽灵条件，但任务是按批转移已有物品而非产出新品；需要目标可容纳并有相应电量。新增流水线优先验证约定批次缺一件、带组件材料及目标满仓，不让机器悄悄拆批或覆盖输出。`enderio/src/main/java/com/enderio/enderio/content/storage/crafter/CrafterBlockEntity.java:131` `enderio/src/main/java/com/enderio/enderio/content/storage/crafter/CrafterBlockEntity.java:183` `enderio/src/main/java/com/enderio/enderio/content/machines/impulse_hopper/ImpulseHopperBlockEntity.java:76`

## 旅行权杖、锚点和远端界面有什么边界？

设置锚点名称、图标和可见性；手持权杖潜行尝试短传送，普通使用先尝试目标传送，失败再试目标交互。只有成功且非创造玩家才在服务端扣资源，成功分支设冷却。锚点侧登记目标；Enderface 是远端界面，另受世界特性开关及方块交互资格检查，并非任意容器的万能遥控器。扩展应测被遮挡、无能量、落点无效和关闭特性时的无副作用。`enderio/src/main/java/com/enderio/enderio/content/travel/TravelStaffItem.java:63` `enderio/src/main/java/com/enderio/enderio/content/travel/travel_anchor/TravelAnchorBlockEntity.java:104` `enderio/src/main/java/com/enderio/enderio/content/enderface/EnderfaceBlockEntity.java:88`

## 涂装、导管外罩、装饰和暗钢装备如何区分？

涂装机把可涂载体和合格方块外观交给配方任务，输出涂装物；不能涂的输入在槽校验里拒绝。导管外罩另由束保管和同步，只改变外观选择，拆时走外罩掉落逻辑。注册表另有暗钢梯、各类玻璃与合金装饰，不宜假定它们共享涂装逻辑；暗钢剑则由命中入口判定目标的头颅候选，普通目标不保证有掉落。建议分别测试双面外观、遮罩后端口选择及物品拾取再放。`enderio/src/main/java/com/enderio/enderio/content/machines/painting/PaintingMachineBlockEntity.java:101` `enderio/src/main/java/com/enderio/enderio/content/conduits/bundle/ConduitBundleBlockEntity.java:1134` `enderio/src/main/java/com/enderio/enderio/init/EIOBlocks.java:153` `enderio/src/main/java/com/enderio/enderio/content/armory/DarkSteelSwordItem.java:30`

## 导管外观怎么画，什么时候会动？

像素实测：能源导管图 64×64，图集像素高频白 `#FFFFFF`，深灰 `#2C2D2D` 为壳色、珊瑚红 `#FF6666` 为辨识色；连接器 32×32，以 `#3C3D3D` 暗灰为主。核心模型是方块 16 单位内居中的 3×3×3 立方体，六面用归一尺度 UV `[10,10,16,16]`；不是整张贴图都映到每一面。物品与末影流体导管均有 64×1280 的二十帧条，图集元数据每两刻推进一帧，顺播 0→19 再倒回 1，周期 76 刻。这里核实的是贴图时序，不是每次交易触发的动画；换图时检查接头对齐，别让帧变化暗示真实输送。`enderio/src/main/resources/assets/enderio/models/block/conduit_core.json:3` `enderio/src/main/resources/assets/enderio/textures/block/conduit/item.png.mcmeta:3` `enderio/src/main/resources/assets/enderio/textures/block/conduit/ender_fluid.png.mcmeta:3`

## 附属兼容怎么开，怎样验证一座完整工厂？

附属 `enderio_modded_conduits` 在运行期只初始化实际装载的 AE2、Mekanism 或 Refined Storage 模块，并分别生成有条件的导管定义和配方；不存在的模组不应成为基本导管的硬依赖。Athena 另走主模组客户端资源包入口，不会改变服务器输送。原创测试建议：做一座“停电保种”温室，以白天太阳能供农场、物品导管入仓，经验真空入罐，晚上红石控制停机；保存退出后换端口与切断中段，核对库存、电量、流体余额及无附属环境不丢基本线。`enderio-modded-conduits/src/main/java/com/enderio/modded_conduits/common/ModdedConduits.java:39` `enderio-modded-conduits/src/main/java/com/enderio/modded_conduits/common/ModdedConduits.java:59` `enderio/src/main/java/com/enderio/enderio/EnderIO.java:144`

未读部分：各版本迁移分支、导管各传输算法的绩效与公平性、机器每档数值、主动充电器与 Mind Killer 的交互细节、冷火和部分杂项工具、逐品种过滤/农业任务、配方与模型全表、第三方兼容内部实现及完整 GameTest 集。以上为静态源码与资源核对，未启动客户端或执行上游测试。
