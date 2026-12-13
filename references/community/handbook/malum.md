# Malum / 灵灾

概览：以 Minecraft 1.21.1、NeoForge 21.1.228、`heads/1.21.1` 提交 `1b42436afa375ef073bcf828d3f740854f53d7bb` 为准。归档声明模组版本 1.9.0，清单记录的 NeoForge 发行版为 1.8.2，两者不等同；清单无该项目的其他加载器或 26.4 快照。构建目标明确为 1.21.1，但依赖模板使用的范围在归档属性里写作 `[1.21,1.21.1)`；未验证发行包的实际元数据，不据此扩展兼容性。`gradle.properties:8`、`gradle.properties:18`、`src/main/templates/META-INF/neoforge.mods.toml:27`

索引共 1210 项代码、1886 项配方、334 项标签、1898 项模型、1774 项贴图、23 项动画类资源；代码集中于机关方块、奇物装备、秘典界面、教徒和仪式。入口在模组事件总线上注册内容、附件、粒子、配方、世界事件及灵魂、仪式效果、契约专用类型。以下以归档中的实际代码和资源为证，未运行游戏。`src/main/java/com/sammy/malum/MalumMod.java:48`

## 如何打碎和收集灵魂？

先以能打碎灵魂的攻击打出资格，再击杀目标。死亡事件读取目标的生物灵魂附件；取消死亡、玩家目标、配置判定无魂的刷怪笼生物都会提前退出。合格目标结算后标为无魂，掉落量可由实体灵魂数据和默认配置调整。配置决定用普通掉落物还是带优先收集者的浮动物；后者服务端收取、客户端绘制轨迹，拾取事件可拒绝，背包放不下则掉回世界。扩展应改实体掉落数据，不在粒子回调里发物品。`src/main/java/com/sammy/malum/core/handlers/SoulHarvestHandler.java:38`、`src/main/java/com/sammy/malum/core/handlers/SoulHarvestHandler.java:194`、`src/main/java/com/sammy/malum/common/entity/reaping/SpiritItemEntity.java:47`

## 从哪里打开秘典，为什么看不到配方？

启用击杀赠书配置时，从符合灵魂收割条件的亡灵身上取得百科；进度附件记录玩家是否已领过。手持书使用，由客户端打开 Arcana 进度界面。JEI 的隐藏逻辑另读隐藏标签和配置，不应把「界面没显示」误诊成服务端没有注册配方。新增教学条目时分开测试首获、重登和关闭隐藏。`src/main/java/com/sammy/malum/core/handlers/SoulHarvestHandler.java:92`、`src/main/java/com/sammy/malum/common/item/codex/EncyclopediaArcanaItem.java:16`、`src/main/java/com/sammy/malum/compat/jei/HiddenRecipeHandler.java:35`

## 注灵祭坛如何投料和加速？

与祭坛交互放主料和灵魂，额外材料按配方所需收取；服务端重算候选配方并在有进度时尝试消耗额外投入，最后扣主料、产出成品。没有匹配或额外材料不满足时不能完成。方块实体分别保存主槽、灵魂槽和额外槽；附近 Arcana 塔按可用灵魂提供加速，耗用由塔自己记账。扩展建议用配方定义材料、让加速器只影响处理速率，测试施工中撤塔和抽料。`src/main/java/com/sammy/malum/common/block/curiosities/sorcery/spirit_altar/SpiritAltarBlockEntity.java:157`、`src/main/java/com/sammy/malum/common/block/curiosities/sorcery/spirit_altar/SpiritAltarBlockEntity.java:228`、`src/main/java/com/sammy/malum/common/block/curiosities/obelisk/rite_pylon/ArcanaPylonBlockEntity.java:197`

## 符文工作台为什么不是普通合成台？

台上放第一种物品，再持第二种使用。服务端检查双输入配方，匹配后扣原料并保存本次输入，计到 20 tick 再走成品逻辑；不匹配不启动。灵魂碎片还可决定制作粒子颜色。做自定义符文时先加配方，验证双方数量、物品交换顺序以及卸载后恢复，不把特效帧当作产出时钟。`src/main/java/com/sammy/malum/common/block/curiosities/sorcery/runic_workbench/RunicWorkbenchBlockEntity.java:66`

## 图腾柱怎么启动或取消仪式？

底座正上方必须有图腾柱，使用底座开始组装；激活后再次交互可关闭。服务端按柱序找重载数据中的仪式，未匹配即退回关闭。无指向仪式的柱绑定节拍为 0、20、40、68、94 tick，第 240 tick 尝试激活；组装中重复使用不会再启一次。底座保存方向、仪式和状态。扩展优先写匹配数据或效果类型，分别测试柱序颠倒和组装中拆柱。`src/main/java/com/sammy/malum/common/block/curiosities/totem/TotemBaseBlockEntity.java:29`、`src/main/java/com/sammy/malum/common/block/curiosities/totem/TotemBaseBlockEntity.java:140`、`src/main/java/com/sammy/malum/common/block/curiosities/totem/TotemBaseBlockEntity.java:176`

## 如何用灵魂火盆立约或解约？

备齐灵魂绑定配方后，持 Ether 点火立约，持 Paracausal Flame 则开始解约；无配方或已运作时不会启动。可在活跃时交互加入自己，火盆也每 20 tick 搜寻膨胀四格范围内带虚弱的生物。它保存参与者 UUID，结束只处理仍能解析为生物的目标；契约由目标附件记录、按属性限定容量，失败可造成业力伤害。扩展用契约类型实现效果，在生物 tick 更新属性，测满槽、重复立约和完成前离线。`src/main/java/com/sammy/malum/common/block/curiosities/sorcery/soul_brazier/SoulBrazierBlockEntity.java:215`、`src/main/java/com/sammy/malum/common/block/curiosities/sorcery/soul_brazier/SoulBrazierBlockEntity.java:310`、`src/main/java/com/sammy/malum/common/data/attachment/soul_data/GeasSoulData.java:67`

## 坩埚、催化器和增幅件怎样配合？

向核心置入驱动物、灵魂及所需增幅件，附近独立催化器可以供给修正。核心保存库存、进度、预排裂纹等，服务端每 tick 推进聚焦周期，按配方时间结算、花费灵魂并对驱动物计耐久；不符合配方时不能继续，不稳定度可加重磨损。影响器有可用性和数量判定，催化器也有自己的燃烧记录。扩展时把速度、稳定性与幸运作为独立修正，测移除催化器后的重算和裂纹反馈。`src/main/java/com/sammy/malum/common/block/curiosities/artifice/spirit_crucible/SpiritCrucibleInternals.java:37`、`src/main/java/com/sammy/malum/common/block/curiosities/artifice/spirit_catalyzer/SpiritCatalyzerCoreBlockEntity.java:90`、`src/main/java/com/sammy/malum/core/systems/artifice/ArtificeInfluenceData.java:44`

## 修复塔怎样找到并修好物品？

给修复塔填材料和灵魂，把待修物放入附近受支持的设备。塔扫描专用物品访问接口，保存目标坐标并在结算前复检；目标移除、无需修复或配方不适用就不应继续。完成时扣塔库存并把结果写回目标槽，不是在塔里凭空生成副本。新增可修设备应实现该访问接口，测试修理动画中换入另一件物品的结果。`src/main/java/com/sammy/malum/common/block/curiosities/artifice/repair_pylon/RepairPylonCoreBlockEntity.java:202`、`src/main/java/com/sammy/malum/common/block/curiosities/artifice/repair_pylon/RepairPylonCoreBlockEntity.java:246`

## 炼金炉与晶化机的输入输出有什么不同？

两者右键由服务端打开菜单，继承同一炉类抽象；炼金炉匹配多输入和燃料，晶化机用单输入配方，并可把产物生长写到上方晶体而不只入输出槽。晶化机专用燃料由物品数据映射定义；有晶体条件的配方还验证上方晶体种类与生长状态，完成时不会覆盖别的非空气方块。扩展配方时测试顶面占用、成熟和重载后的燃料判定。`src/main/java/com/sammy/malum/common/block/curiosities/artifice/furnace/alchemical/AlchemicalFurnaceBlockEntity.java:43`、`src/main/java/com/sammy/malum/common/block/curiosities/artifice/furnace/crystallarium/ConjunctureCrystallariumBlockEntity.java:71`、`src/main/java/com/sammy/malum/registry/common/MalumDataMaps.java:20`

## 怎么布置波形电路、灵魂链路和风道？

用波形器件调红石节拍：二极管方块实体持有频率和待生效输入/输出，波形发生器另有反相状态；Soul Link 用方块实体提供输出及检查间隔。风系装置则从红石供能的阵风点火器连接风道，服务端汇总受作用生物；未供电不推进，风道可以限制强度。两种调参界面发不同的服务端包；扩展建议在服务端验证距离、方块类型和上下限，再测断电、拆段和重登。`src/main/java/com/sammy/malum/common/block/curiosities/artifice/waveform/WaveformDiodeBlockEntity.java:37`、`src/main/java/com/sammy/malum/common/block/curiosities/artifice/soul_link/SoulLinkBlock.java:32`、`src/main/java/com/sammy/malum/common/block/curiosities/artifice/elemental_artifice/aerial/GustIgniterBlockEntity.java:81`、`src/main/java/com/sammy/malum/registry/common/MalumPayloadTypes.java:19`

## 镰刀、蓄力法杖和灵魂护盾怎样区分职责？

镰刀近战接扫击事件；右键优先尝试 Rebound 掷镰，其次 Ascension。法杖松手按蓄力比换算弹数，服务端生成弹体；次数不足或魔法伤害为零只响失败声。灵魂护盾是生物附件，受击前按物理/魔法比例、当前储量和完整度扣减，绕盾标签直接跳过。新武器可复用投射物和伤害类型，不直接写护盾 HUD；测试同一攻击的零蓄力、绕盾和见底。`src/main/java/com/sammy/malum/common/item/curiosities/weapons/scythe/MalumScytheItem.java:47`、`src/main/java/com/sammy/malum/common/item/curiosities/weapons/staff/AbstractStaffItem.java:129`、`src/main/java/com/sammy/malum/core/handlers/SoulWardHandler.java:33`

## 如何获取树液，地底又有哪些资源？

用玻璃瓶点带采液映射的方块，命中后拦截原交互，在服务端发装瓶产物；无映射的方块不会被接管。地底晶洞是独立结构，层配置、放置高度和晶层判定归结构代码与数据所有，晶簇按邻接空位及朝向落点；林木另有 Runewood、Soulwood 特征。扩展树液用数据映射，扩展资源层则用结构配置，测无空面不刷簇。`src/main/java/com/sammy/malum/core/handlers/BlockTappingHandler.java:26`、`src/main/java/com/sammy/malum/common/worldgen/geode/MalumGeodeStructure.java:129`

## 枯萎地从哪里来，遭遇战和世界事件如何区分？

探索可见世界生成的枯萎地；另有主动事件以地点、延迟和强度列表推进，列表耗尽结束。可疑装置另接坩埚周期并能触发该类事件；实际地形改变受可替换标签等条件限制。教徒不是同一个计时器：独立注册祭坛、信徒、基路伯、枢机、传道者及弹体。扩展可先给事件加受保护地形夹具，再检验教徒遭遇的实体与弹体，不把视觉脉冲当作方块已变化。`src/main/java/com/sammy/malum/common/worldgen/blight/BlightFeature.java:70`、`src/main/java/com/sammy/malum/common/worldevent/ActiveBlightWorldEvent.java:37`、`src/main/java/com/sammy/malum/common/block/curiosities/artifice/spirit_crucible/SpiritCrucibleInternals.java:83`、`src/main/java/com/sammy/malum/registry/common/entity/MalumCultistEntityTypes.java:22`

## 接触哭泣之井的浆液会怎样？

接触原初浆液后，生物记入井状态附件；更新流程处理排斥态、重力和玩家弹离，并由服务端发送排斥表现。别把井的外壳方块当作交互入口。另有 Void Favor 单输入配方及其 JEI 类别；这里未将全部祭品转换条件追到执行点。扩展建议分测普通生物、玩家和浮动物，以及离开液体后是否清理重力修正。`src/main/java/com/sammy/malum/core/handlers/WeepingWellRejectionHandler.java:36`、`src/main/java/com/sammy/malum/common/recipe/VoidFavorRecipe.java:13`

## 怎样换外观、存物或让生物坐下？

织工台菜单放本体和外观物，服务端产出后扣槽；同皮肤不重复应用，仅有已应用皮肤的本体时可移除，外观保存在物品组件。箱柜由服务端开菜单，方块实体库存保存并暴露槽访问。玩偶枕可染色或作为座位，潜行或假玩家不会走普通坐下逻辑，牵引生物另受座位排除标签约束。扩展测试换皮后原组件保留、漏斗与开盖同时操作、枕头已有乘客。`src/main/java/com/sammy/malum/common/block/curiosities/weavers_workbench/WeaversWorkbenchBlockEntity.java:48`、`src/main/java/com/sammy/malum/common/block/storage/coffer/CofferBlockEntity.java:106`、`src/main/java/com/sammy/malum/common/block/curiosities/poppetry/PoppetPillowBlockEntity.java:55`

## 如何复刻贴图、几何和动画的分工？

祭坛 64×64 贴图最常见不透明色 `#2D2024`，其深褐紫底座从 `[1,0,1]` 到 `[15,4,15]`，北面 UV 为 `[4,8.75,7.5,9.75]`，粒子贴图走木板；不要只缩放贴图而不重排 UV。信徒 64×64 图集主色 `#484541`，冠骨有 15×7×1 盒、UV 起点 `(32,0)`；走路臂速率 0.65、腿 0.8，分别用正弦入和出入缓动。井面 16×1440，主色黑、次色 `#080008`，每帧 5 tick 并插值；法杖叠层 16×64，以粉红为主，每帧 32 tick 并插值。客户端动态表现不负责推进配方；换材质时分开测 UV、光照、动画以及收取后粒子消失。`src/main/resources/assets/malum/models/block/spirit_altar.json:5`、`src/main/java/com/sammy/malum/client/model/mob/believer/BelieverModel.java:42`、`src/main/java/com/sammy/malum/client/model/mob/believer/BelieverModel.java:84`、`src/main/resources/assets/malum/textures/block/enscription/weeping_well.png.mcmeta:3`、`src/main/resources/assets/malum/textures/item/unwinding_chaos_overlay.png.mcmeta:3`

## 装入附属后有哪些变化，如何做原创验证？

清单无单独附属条目。实际依赖有 Lodestone、Curios，Fusion 可选。JEI 注册注灵、转化、聚焦、修复、虚空馈赠和符文工作类别；没装 Create 时补注册铜粒，农夫乐事接入两种刀，AttributeLib 的示例修饰器注册代码被注释，不宜声称完整支持。原创测试设想：做「断供复位」试炼，以新图腾配方开启自动修复线，中途抽掉灵魂、换驱动物并双客户端重连；只允许服务端扣料一次，观察两个客户端的状态和短效粒子能否恢复或结束。该玩法不是上游现有内容。`src/main/templates/META-INF/neoforge.mods.toml:33`、`src/main/java/com/sammy/malum/compat/jei/JEIHandler.java:35`、`src/main/java/com/sammy/malum/compat/create/CreateCompat.java:27`、`src/main/java/com/sammy/malum/compat/farmersdelight/FarmersDelightCompat.java:23`、`src/main/java/com/sammy/malum/compat/attributelib/AttributeLibCompat.java:17`

未逐项读取：全部仪式、契约、饰品、附魔和盔甲的数值与效果，教徒完整 AI/地牢结构、虚空馈赠执行端、秘典所有进度与隐藏标签、子配方和自动化能力的全量组合、各渲染器和着色器、全部资源与发行包差异。静态证据不等同联机或实际画面验证。
