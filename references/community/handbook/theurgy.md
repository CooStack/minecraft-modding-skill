# Theurgy

范围：Minecraft 1.21.1，NeoForge，`heads/version/1.21.1`，提交 `f41c065934bd2b0340cb7d9d678bfccbcf978535`；清单发行号为 `1.21.1-neoforge-1.80.1`。同项目清单仅此记录；归档有 NeoForge 元数据，无 Fabric、Quilt 或独立 Forge 入口，未见 26.4 样本。索引计 511 个代码文件（玩法 276、数据生成 114、集成 50、注册 26、网络 18），另有配方 1777、标签 99、模型 516、贴图 205、方块状态 25、动画类资源 13。构造器注册物品、方块实体、流体、配方、数据组件和菜单，并分派网络及数据生成事件：`src/main/java/com/klikli_dev/theurgy/Theurgy.java:94`。以下为静态源码和资源阅读，测试建议均未实跑。

## 从哪里开始：赫尔墨斯之书和炼金原料

在 Theurgy 创造栏找《The Hermetica》；生存可顺着书的起步页搭设备，参考投影摆放后，还要在运行时核对设备是否成型。书由 Modonomicon 生成书物品和阅读条件。世界生成把盐铵矿分别替换到石头和深板岩可替换标签，矿团配置大小 9；检查矿物生成时优先选新区块。新增矿可先比对生成阶段和岩层标签。`src/main/java/com/klikli_dev/theurgy/datagen/book/TheurgyBookProvider.java:49`、`src/main/java/com/klikli_dev/theurgy/datagen/worldgen/ConfiguredFeatures.java:28`

## 盐铵累积器和储罐怎样供应溶剂？

把累积器放在盐铵储罐上方，右键倒入水，需要提速时可加入盐铵晶体。累积器持有输入水，配方先模拟产液是否能完整进入输出罐，再实际灌注并扣水；罐满或无法接收时先排空，不要继续加料。储罐单独存盘并同步液位。扩展时可加一条慢速无催化剂的备用配方，对照满罐和仅差少量空间的行为。`src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/SalAmmoniacAccumulatorCraftingBehaviour.java:73`、`src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/SalAmmoniacTankBlockEntity.java:84`

## 火盆怎样把热送给设备？

设备置于火盆之上，对火盆右键喂燃料，也可用漏斗或管道供给。火盆实体持有燃料槽、剩余燃烧时间与 HeatProvider，点燃时扣燃料并处理容器余物；火盆显示 `LIT` 后，还要检查目标机器能否读取热量。接入新热源宜注册热能力，并测试缺燃料、燃料容器及目标被拆除。`src/main/java/com/klikli_dev/theurgy/content/apparatus/pyromanticbrazier/PyromanticBrazierBlockEntity.java:114`、`src/main/java/com/klikli_dev/theurgy/registry/CapabilityRegistry.java:246`

## 煅烧炉怎样提取炼金盐？

把炉放到火盆上，持原料右键或漏斗进料。炉的输入与输出槽分开，由煅烧行为查询配方的数量和用时；停机时依次检查热量、原料匹配和输出空间。扩展某类盐宜先加对应配方并核对来源提示，硫磺走另一道工序。`src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationCraftingBehaviour.java:30`、`src/main/java/com/klikli_dev/theurgy/datagen/book/apparatus/spagyrics/CalcinationOvenEntry.java:46`

## 蒸馏器怎样提取炼金汞？

像煅烧一样在火盆上放机器，右键或用漏斗投对应料；蒸馏实体把储存、热接收和蒸馏配方配成独立行为，保存热接收器、库存及进度。配方产物从物品槽取出，无法用桶抽取；若停机先看热与输出槽。扩展时可用同一份原料做不同产率的煅烧和蒸馏，检查两者不会串查配方。`src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerBlockEntity.java:43`、`src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerBlockEntity.java:105`

## 液化坩埚怎样提取炼金硫磺？

坩埚架在热源上，先右键倒入溶剂，再右键投入原料。配方输入同时读取坩埚的物品槽和溶剂槽；基础物品合成失败即退出，成功后才执行扣液。溶剂不匹配时应换液，数量不足时应补液，再检查加热状态。配方包可做多种溶剂路线，先测不同液体在同一物品标签下是否准确区分。`src/main/java/com/klikli_dev/theurgy/content/apparatus/liquefactioncauldron/LiquefactionCraftingBehaviour.java:24`、`src/main/java/com/klikli_dev/theurgy/content/apparatus/liquefactioncauldron/LiquefactionCraftingBehaviour.java:55`

## 孵化器怎样把三路衍生物重组为原料？

在带热的孵化器侧边放汞、盐、硫各一个容器，分别右键或漏斗输入。三个容器拥有各自槽位，中心扫描邻接实体，重建三库存配方输入并持有输出；缺一种容器或任一槽空都不启动，不要求照着书面示意固定朝向。开发新配方时优先测试换边、半途拆容器和重新放下。`src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorBlockEntity.java:118`、`src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorBlockEntity.java:185`

## 硫磺、盐和硝石怎样区分来源与等级？

查看衍生物名称、来源图标和提示，区分来源、类型和等级；不同硫磺能否互换要看配方接受的来源。硫磺物品可由实际物品或标签构建，公共衍生物类控制罐图标、命名及提示策略；分级变化依赖实际配方。添加兼容材料先复用来源标签，再检查空标签、同名异物及禁用自动生成表。`src/main/java/com/klikli_dev/theurgy/content/item/sulfur/AlchemicalSulfurItem.java:38`、`src/main/java/com/klikli_dev/theurgy/content/item/derivative/AlchemicalDerivativeItem.java:108`、`src/main/java/com/klikli_dev/theurgy/datagen/SulfurMappings.java:290`

## 发酵桶如何把硫磺做成可改造的硝石？

开盖装入硫磺、含糖材料（以所选配方为准）和水，空手潜行右键合盖。库存与液体由桶实体持有，服务端仅在关闭时加工；闭盖时取放受限，可配合红石控制盖子，再衔接物流。扩展时可加入另一种糖源，分别验证开盖不推进、闭盖不进料和循环取货。`src/main/java/com/klikli_dev/theurgy/content/apparatus/fermentationvat/FermentationVatBlockEntity.java:80`、`src/main/java/com/klikli_dev/theurgy/datagen/book/apparatus/transmutationandexaltation/FermentationVatEntry.java:65`

## 消解桶如何调整硝石等级？

开盖放入配方指定的硝石、常见辅料纯化金与液态盐铵，再空手潜行右键封盖。消解独立匹配物品和流体；桶的 OPEN 状态决定是否推进，方块另分红石开合输入与有成品输出，红石控制开合，不提供热量。扩展可设置阶梯式升级成本，验证只有配对等级被接受。`src/main/java/com/klikli_dev/theurgy/content/apparatus/digestionvat/DigestionVatBlockEntity.java:81`、`src/main/java/com/klikli_dev/theurgy/content/apparatus/digestionvat/DigestionVatBlock.java:95`

## 汞催化器和远程热流怎样配合？

右键向汞催化器投入汞碎片；转换行为保存待转库存量和当前速率，红石禁用时仍可转化，但不向邻块输出。用汞魔杖绑定热流发射器目标；发射器实体存目标和汞通量，每 20 tick 检查一个目标，消耗 100 通量供热 120 tick。红石禁止、目标无效、已热或储能不足时不会补热；扩展可独立测试转换、输送和断线三段。`src/main/java/com/klikli_dev/theurgy/content/apparatus/mercurycatalyst/MercuryCatalystCraftingBehaviour.java:56`、`src/main/java/com/klikli_dev/theurgy/content/apparatus/caloricfluxemitter/CaloricFluxEmitterBlockEntity.java:57`

## 硫流发射器与重构阵列如何复制样品？

给发射器供汞通量，用汞魔杖连接目标台、源台和成品台。目标台放想复制的样品，源台放消耗材料，成品台留空；发射器负责组合配方输入和服务端计时，成功时扣汞通量和源台材料。无有效组合、样品或足量来源时不启动，书上的布置只是示例。可新增跨来源配方，并测试多个源台的扣料分配。`src/main/java/com/klikli_dev/theurgy/content/apparatus/reformationarray/SulfuricFluxEmitterBlockEntity.java:195`、`src/main/java/com/klikli_dev/theurgy/content/apparatus/reformationarray/ReformationArrayCraftingBehaviour.java:43`、`src/main/java/com/klikli_dev/theurgy/datagen/book/apparatus/reformation/ReformationArrayEntry.java:85`

## 线缆拓扑、频率与实际搬运如何分层？

用线缆依次右键两个端点，再把抽取、插入节点配成同频，目标贴到对的能力面。线材首端记录在物品里；同点、超距、跨维度拒绝。`Logistics` 保存无向图，`Wires` 单独存线并同步给观看区块的客户端，连通网络再按能力与频率索引端点。拆线后要重新检查网络连通性，并实际取放物品验证库存路线。`src/main/java/com/klikli_dev/theurgy/content/item/wire/WireItem.java:122`、`src/main/java/com/klikli_dev/theurgy/logistics/Logistics.java:338`、`src/main/java/com/klikli_dev/theurgy/logistics/LogisticsNetwork.java:37`

## 物品与流体抽取器、过滤器怎么调试？

设置节点朝向、启停和频率，并在两端按需装列表或属性过滤器；过滤配置在过滤物品，搬运从节点的 Capability 缓存找端点。物品和流体抽取间隔均为 20 tick，上限分别为 64 个和 5000 mB；会先模拟再按实际接受量扣源，目标已满或过滤不符时不搬。扩展建议给回收支路配不同频率，测试满仓、卸载区块、空过滤与部分插入。`src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsitemconnector/extractor/LogisticsItemExtractorBehaviour.java:146`、`src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsfluidconnector/extractor/LogisticsFluidExtractorBehaviour.java:142`

## 探矿杖和汞魔杖各自负责什么？

探矿杖对目标调谐后长按使用；它以数据组件保存目标方块或标签及距离，客户端限时扫描，完成后回传结果，服务端按使用结算耐久。无链接会提示；限时扫描未命中时，先核对绑定目标与距离，再换位置复查。汞魔杖则从物品组件取模式并分派滚轮和点击、显示 HUD，选择消息与状态提示分方向注册。新增模式应测试空选、换手和取消，分别核对 HUD 提示和模式执行结果。`src/main/java/com/klikli_dev/theurgy/content/item/divinationrod/DivinationRodItem.java:255`、`src/main/java/com/klikli_dev/theurgy/content/item/mercurialwand/MercurialWandItem.java:35`、`src/main/java/com/klikli_dev/theurgy/network/Networking.java:27`

## 如何扩展配方、容器能力与存档？

整合包从配方类型、序列化器、标签和条件入手；交互输入与自动化都归机器实体的槽或罐。共享工序仅在有输入时查缓存，条件和输出检查通过才推进，否则停止。标签产物会解析为物品并附带组件；若产物是带错误名称的屏障，检查目标标签是否为空。设计新设备时把持久状态、客户端更新和侧面能力分开测试，尤其关注配方重载、满输出及重进世界。`src/main/java/com/klikli_dev/theurgy/content/behaviour/crafting/CraftingBehaviour.java:97`、`src/main/java/com/klikli_dev/theurgy/content/recipe/result/TagRecipeResult.java:81`、`src/main/java/com/klikli_dev/theurgy/registry/ConditionRegistry.java:19`

## 机器如何用模型、贴图和动画报告状态？

观察蒸馏器启停：`src/main/resources/assets/theurgy/textures/block/distiller.png` 实测 128×128，主色暗灰 `#3A3E3E`、`#434646`，有棕铜 `#884D3C`；煅烧炉也是 128×128，以 `#727279`、`#606066` 为主，点缀亮橙 `#EB5728`。蒸馏器骨架分 `all`、`base`、`top`，例如底座 14×2×14，盒式 UV 起点 `[0,0]`，上部 6×2×6 盒从 `[73,0]` 取样。控制器读取同步加工状态，启动 1.8 秒接 2 秒工作循环，停止 1.5 秒接静置循环；动画不驱动合成。改模型先固定 UV 与转轴，快速断热或中途加载时，分别核对动画状态和输出槽产物。`src/main/resources/assets/theurgy/geo/distiller.geo.json:31`、`src/main/resources/assets/theurgy/animations/distiller.animation.json:4`、`src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerAnimationBehaviour.java:32`

## 附属兼容和原创测试怎样安排？

GeckoLib 和 Modonomicon 必需；JEI、Jade、Almost Unified 为声明可选项，归档另有 EMI、KubeJS 与 Occultism 集成源码。JEI/EMI 查工序、Jade 看汞通量；Occultism 存储抽取有专用分支，未处理时才走普通搬运。清单中未见单列的附属项目。原创测试可做「闭路回收站」：蒸馏、发酵、消解和彩色线网串联，红石等待出料，刻意塞满结果台、拆中继并卸载区块；逐站记录物料、液量与通量，再分别关闭各可选集成复测。`src/main/resources/META-INF/neoforge.mods.toml:42`、`src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsitemconnector/extractor/LogisticsItemExtractorBehaviour.java:134`

**未逐项读完：** 生成配方与语系全表、各菜单和所有控制包分支、子仪器的全部 VoxelShape/UV、兼容插件的全方法与实际运行矩阵；没有 26.4 或其他加载器样本可交叉运行，也未启动客户端。
