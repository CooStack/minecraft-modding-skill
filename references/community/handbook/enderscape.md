# Enderscape

## 概览：这份手册适用哪个版本？

主线是 Minecraft 1.21.1、Fabric 2.1.0，`legacy/1.21.1` 提交 `759383d4c3a4c35feb1073ef9343eb19b2862191`。虽然属性文件留有 Yarn 字段，实际构建采用 Mojang 官方映射（`build.gradle:78`）；依赖 Fabric API、Mixson、Lithostitched 和 YACL（`src/main/resources/fabric.mod.json:52`）。主档索引有 422 份代码、640 份数据、845 份模型、375 份纹理、39 份动画描述；代码主要分布于注册、方块、实体与 AI、地物、客户端、Mixin 和数据生成。以下以此快照讲机制，不把代码 MIT 误读为可复用其纹理、模型或音乐。

## 玩家怎样启用重做内容，开发者从哪里接入？

Fabric 分开声明服务端可用的主入口、客户端、数据生成及 Mod Menu；主入口依次初始化物品、方块、地物、实体、网络等注册，并把创造栏交给独立注册类。五个内置数据包分别管理漂浮进度修正、配方修正、新末地城、新要塞、新地形；YACL 配置文件 `enderscape.json5` 中的默认启用值不是世界已选数据包清单。测试开关时应核对世界实际启用的包，而不是仅看配置；扩展资源时沿用独立数据包，别把世界规则绑到客户端界面。`src/main/java/net/bunten/enderscape/Enderscape.java:51`、`src/main/java/net/bunten/enderscape/Enderscape.java:101`、`src/main/java/net/bunten/enderscape/EnderscapeConfig.java:14`、`src/main/java/net/bunten/enderscape/registry/EnderscapeCreativeModeTab.java:35`

## 外岛群系、岛体与地层怎样改变？

外岛探索可遇见天穹林地、腐化荒原、磁岩原和薄雾林地等群系；Fabric 入口给这四个系分别以 0.3、0.5、0.8、0.7 接入原版高地，并关联中地和荒地，这些不是百分比。注册表另定义虚空深处、虚空天空、虚空浮岛；新地形包覆盖末地噪声设置，服务端另把模组地表规则排在原规则前。小浮岛也有独立地物，不能用单个群系权重解释岛形。新增群系应同时验证噪声、群系选择、地表规则；旧档重点看新旧区块接缝，不指望已生成岛体重写。`src/main/java/net/bunten/enderscape/Enderscape.java:44`、`src/main/java/net/bunten/enderscape/registry/EnderscapeBiomes.java:51`、`src/main/java/net/bunten/enderscape/mixin/MinecraftServerMixin.java:32`、`src/main/resources/resourcepacks/new_terrain/data/minecraft/worldgen/noise_settings/end.json:1`

## 哪里寻找矿层、植被与建筑材料？

搜索岛下与洞顶，而不只挖平地：群系修改在地下矿物阶段布置虚空页岩、维拉岩、泥石团、暗矿和星云矿，含独立的洞顶星云矿；荒原增补另按群系标签加入紫颂嫩芽、干末地植被、菌架与碎岩螨。自定义地物和配置负责树形、大型菌盖、磁岩拱塔等，植物与建材还有各自的方块状态、掉落、配方和创造栏归类。第三方末地群系可用排除标签避开全局注入；新矿建议独立配置分布与可替换底材。`src/main/java/net/bunten/enderscape/registry/EnderscapeBiomeModifications.java:124`、`src/main/java/net/bunten/enderscape/registry/EnderscapeBiomeModifications.java:143`

## 要塞、末地城和折跃门各由谁负责？

启用替换包后，找新生成的要塞和末地城。要塞是由模板池拼装的 Jigsaw 结构，起始高度选 −20 至 20、深度参数 18，结构边界内可覆盖怪物刷表；末地城的原版宝箱补充还有独立配置，钩子可把原战利品键换成合并表，和整城替换不是一回事。末地折跃门另改生成，仍将目标坐标与精确传送标志写入原版方块实体；外岛返回门特征可由群系修改移除。扩展时分别测寻路定位、结构池、宝箱及返程，而不是只看建筑外观。`src/main/java/net/bunten/enderscape/structure/EnderscapeStructures.java:57`、`src/main/java/net/bunten/enderscape/mixin/EndCityPieceMixin.java:24`、`src/main/java/net/bunten/enderscape/mixin/EndGatewayFeatureMixin.java:32`、`src/main/java/net/bunten/enderscape/registry/EnderscapeBiomeModifications.java:160`

## 末地城试炼如何发钥匙与开宝库？

靠近末地试炼刷怪笼触发遭遇，携钥匙开对应宝库；掉落表分普通刷怪笼奖励、钥匙、宝库和鞘翅宝库。末地刷怪笼沿用原版试炼框架，但截断不祥切换；服务端每 20 tick 按坐标错峰检测玩家，记录已检测 UUID，新入列把下次出怪时间推至至少 40 tick 后，冷却期间不入列。宝库继承原版状态机，解锁阶段更换插入声。扩展遭遇先换刷怪配置及掉落表，再测两人先后入场、错钥匙和重复开箱。`src/main/java/net/bunten/enderscape/mixin/TrialSpawnerDataMixin.java:28`、`src/main/java/net/bunten/enderscape/mixin/TrialSpawnerMixin.java:15`、`src/main/java/net/bunten/enderscape/mixin/VaultStateUnlockingMixin.java:18`、`src/main/generated/data/enderscape/loot_table/end_city/spawner/key.json:1`

## 星云矿为什么会响，怎样给工具补燃料？

矿块服务端随机刻发位置声效包，客户端随机采样粒子位置，抽到完整碰撞方块就提前退出这轮粒子生成；别把粒子消失视为没矿。矿继承经验矿块，经验配置 6–12。工具燃料另存于物品堆 `current_fuel`；合成格放工具与其认可的燃料，特殊配方拒绝满仓或超出余量。新工具优先定义组件及燃料标签，再测恰满、溢出、非燃料混入。`src/main/java/net/bunten/enderscape/block/NebuliteOreBlock.java:19`、`src/main/java/net/bunten/enderscape/block/NebuliteOreBlock.java:35`、`src/main/java/net/bunten/enderscape/item/crafting/ToolFuelingRecipe.java:18`、`src/main/java/net/bunten/enderscape/registry/EnderscapeDataComponents.java:28`

## 磁岩怎样接线，磁芽为什么不工作？

布置带极性的磁岩与磁芽做物流：普通磁岩把最强邻信号写入 `POWER`，同种方块传播时衰减一级，异极邻块不传同极信号，无极性能力的电源另走允许分支。磁芽只有通电且不过热才工作，方块实体在范围内筛选可被磁力影响的实体，再吸引或排斥；吸引近端会减速，极近时清零动量以免抖动。扩展时分别配置实体可受力资格与极性，不把这条链当作原版红石线；建议测断电、相反极性和过热恢复。`src/main/java/net/bunten/enderscape/util/MagniaUtil.java:18`、`src/main/java/net/bunten/enderscape/block/MagniaBlock.java:49`、`src/main/java/net/bunten/enderscape/block/MagniaSproutBlock.java:94`、`src/main/java/net/bunten/enderscape/block/MagniaSproutBlockEntity.java:131`

## 磁岩收音机如何点歌、避免抢声？

空手右击切换开关，开启未播放时等待随机刻；附近 36 格搜索范围有播放中的收音机或唱片机，会挡住新播放。候选曲由同步曲库和群系条件筛选；通电时按最强红石信号匹配专属曲，未通电避开上一首。当前曲、上一首及播放进度由方块实体承担，不是单靠 `IS_PLAYING`。新增曲建议用数据注册，验证无匹配信号、关机与重载、相邻机器互斥。`src/main/java/net/bunten/enderscape/block/MagniaRadioBlock.java:64`、`src/main/java/net/bunten/enderscape/block/MagniaRadioBlock.java:136`、`src/main/java/net/bunten/enderscape/block/MagniaRadioBlockEntity.java:61`、`src/main/java/net/bunten/enderscape/block/MagniaRadioBlockEntity.java:154`

## 随身磁力吸引器怎样收物？

把启用的 Magnia Attractor 放在物品栏，玩家逻辑选首个可用磁具并扫描范围，按实体类型标签过滤；有拾取延迟的掉落不会被吸。磁具保存启用位、燃料和阈值计数；反复拖住实体会走额外消耗逻辑，特殊类型可用标签豁免，附魔组件另能开放向收纳袋投放。扩展筛选应优先改标签，验证双磁具优先级、燃料耗尽及满袋行为。`src/main/java/net/bunten/enderscape/mixin/PlayerMixin.java:155`、`src/main/java/net/bunten/enderscape/item/component/EntityMagnet.java:50`、`src/main/java/net/bunten/enderscape/registry/EnderscapeItems.java:211`、`src/main/java/net/bunten/enderscape/registry/EnderscapeEnchantmentEffectComponents.java:18`

## 镜子如何成为返程锚点？

用完整镜子右击磁石写入物品堆的 `LodestoneTracker`（维度及坐标），再使用镜子请求传送。服务器检查绑定、跨维许可、坐标比例、距离、燃料、身体尺寸和落脚安全；成功才走扣耐久、冷却、音画和进度统计。裂镜普通使用只有失败提示；跨维不等于无条件绕过比例限制。扩展建议保留检查顺序，分别试锚点拆除、堵死、能量不足和发射器分支。`src/main/java/net/bunten/enderscape/item/component/LodestoneTeleportation.java:186`、`src/main/java/net/bunten/enderscape/item/LodestoneTeleportationCheck.java:21`、`src/main/java/net/bunten/enderscape/item/component/LodestoneTeleportation.java:211`、`src/main/java/net/bunten/enderscape/item/CrackedMirrorItem.java:25`

## 碎岩盾、匕首与低重力怎样配合？

持碎岩盾使用时从地面跳起，服务端才尝试冲跳；液体内不触发，非创造还检查饥饿，带燃料组件的扩展品另查燃料。匕首从背后攻击时角度组件与背刺属性共同决定额外伤害，眩晕走攻击事件与独立组件，不等于每击必晕。漂栖护腿通过装备属性降低重力并增加安全下落距离；胶液瓶饮用给 400 tick 低重力，药水有普通与延长版。建议分别验证水中冲跳、背刺临界角和卸甲后的重力恢复。`src/main/java/net/bunten/enderscape/mixin/PlayerMixin.java:237`、`src/main/java/net/bunten/enderscape/item/component/DashJump.java:91`、`src/main/java/net/bunten/enderscape/mixin/ItemMixin.java:45`、`src/main/java/net/bunten/enderscape/mixin/EnchantmentHelperMixin.java:29`、`src/main/java/net/bunten/enderscape/registry/EnderscapeItems.java:139`

## Drifter 能弹跳、收胶还是繁育？

从上方下落踏中成年 Drifter 的顶部碰撞区可反弹，骑乘关联并非判据：在地面、下降速度不足、或玩家是其牵绳持有人时不会触发；摔落保护影响 Drifter 所受踩踏伤害。滴胶时用玻璃瓶采集，采后清除滴胶位；这一位由实体同步并写入 NBT，幼体不会被判为滴胶。胶块也能反弹，潜行抑制。扩展弹跳建议分离服务端碰撞与客户端表现，并测成年/幼年、潜行及牵绳。`src/main/java/net/bunten/enderscape/entity/drifter/Drifter.java:107`、`src/main/java/net/bunten/enderscape/entity/drifter/Drifter.java:168`、`src/main/java/net/bunten/enderscape/entity/drifter/Drifter.java:190`、`src/main/java/net/bunten/enderscape/block/DriftJellyBlock.java:48`

## Rustle 怎么饲养、修剪和带走？

遇到 Rustle 可喂食、用剪刀修剪，或装桶带走；睡着时喂食直接返回。睡眠由服务端 Brain 的记忆和睡点 POI 驱动，下雨入水、移动或睡点失效会醒。装桶用物品组件记录年龄、已剪状态及再生冷却，世界实体另存装桶来源、睡眠和修剪位；两种保存不是同一份快照。扩展睡点可走 POI 标签，测试剪后装桶、换区放出和拆睡点。`src/main/java/net/bunten/enderscape/entity/rustle/Rustle.java:97`、`src/main/java/net/bunten/enderscape/entity/rustle/Rustle.java:114`、`src/main/java/net/bunten/enderscape/entity/rustle/Rustle.java:173`、`src/main/java/net/bunten/enderscape/entity/rustle/Rustle.java:316`

## Rubblemite 怎样缩壳、预备和突进？

面对碎岩螨，先观察预备动作再侧移；AI 设预备记忆，突进给向前和向上的速度，随后写 40 tick 冷却；落地、水雨或乘车可终止突进。能挡的伤害类型在标签中，较小伤害可能被非闲置状态吞掉，满足条件可入壳 40 tick；外观变种读取 NBT，动画由同步状态切换。新增战斗变种建议用独立伤害标签规则，测攻击打断与空中转态。`src/main/java/net/bunten/enderscape/entity/rubblemite/Rubblemite.java:154`、`src/main/java/net/bunten/enderscape/entity/rubblemite/Rubblemite.java:216`、`src/main/java/net/bunten/enderscape/entity/rubblemite/Rubblemite.java:245`

## 末地天空、音乐、提示和网络怎样分工？

进入不同群系可看到天空颜色过渡；客户端对群系颜色采样，亮度可按 gamma 缩放。服务器按结构识别和广播结构变化，客户端切音乐；传送屏幕特效、矿声、盾冲跳及末影人凝视也走各自 S2C 包，入服和离服清临时数据。群系参数、收音机曲目和结构音乐是同步数据注册表，燃料 HUD 和提示是显示层。扩展时别使服务端依赖渲染类，回归跨维、退服重连和淡出清理。`src/main/java/net/bunten/enderscape/client/world/EnderscapeSkybox.java:43`、`src/main/java/net/bunten/enderscape/sound/StructureMusicHandler.java:61`、`src/main/java/net/bunten/enderscape/client/registry/EnderscapeClientNetworking.java:159`、`src/main/java/net/bunten/enderscape/registry/EnderscapeRegistries.java:18`

## 美术样本：贴图、UV 和动作如何对应？

成年 Drifter 贴图实测 128×80，非透明像素主色为粉紫 `#E97FFF`、亮粉 `#FF91F7`、紫 `#CD70F5`。伞盖是 32×16×32 盒、UV 起点 (0,0)，侧面四片 32×32 零厚度挂丝共用 (0,48)，柄是十字面；客户端按年龄正弦与步态驱动关节，不是游戏碰撞。Rubblemite 的突进动画 0.25 秒循环，预备 0.5 秒不循环，由实体同步状态启动相应动画；Rustle 睡眠 3.8333 秒循环。星云矿 16×32 图集主色 `#D5DA94`，动画帧时长 60 tick、插值；别用贴图节拍替代服务端状态。绘制原创品时先按几何与 UV 排图，再检查透明挂丝和发光帧。`src/main/java/net/bunten/enderscape/client/entity/drifter/DrifterModel.java:49`、`src/main/java/net/bunten/enderscape/client/entity/drifter/DrifterModel.java:92`、`src/main/java/net/bunten/enderscape/client/entity/rubblemite/RubblemiteAnimations.java:9`、`src/main/java/net/bunten/enderscape/client/entity/rustle/RustleAnimations.java:9`、`src/main/resources/assets/enderscape/textures/block/nebulite_ore.png.mcmeta:3`

## 附属兼容与其他版本有哪些界线？

主档没有核实到第三方附属 API；能确认的是 Mod Menu/YACL 入口、原版燃料/堆肥/去皮/发射器/战利品接入，以及旧 ID 别名（如 `magnia_crags` → `magnia_fields`、`driftlet` → Drifter），不能当作完整存档迁移。NeoForge 1.21.1 是 1.0.9 beta、`722d658dfb8867c603c8f2253f7d3fdc2e5e8e54`，实际为 `@Mod` 入口、含 TerraBlender 依赖版本声明，勿照抄 Fabric 初始化。26.4 是 Fabric 3.0.7、`6d1f0cb7b9dd08145c237858d0bfb51d50554bef`，包名改为 `net.penumbra`，入口另列 JEI 与 RRV；不能倒推主档支持。附属应逐基线核对注册与标签。`src/main/java/net/bunten/enderscape/registry/EnderscapeCompatibility.java:46`、`src/main/java/net/bunten/enderscape/registry/EnderscapeCompatibility.java:73`；NeoForge 档 `src/main/java/net/bunten/enderscape/Enderscape.java:27`、`gradle.properties:19`；26.4 档 `src/main/resources/fabric.mod.json:34`、`src/main/resources/fabric.mod.json:47`

## 原创玩法怎样测试，哪些证据还缺？

建议设计“失联浮岛信标”：不同群系的同频道信号使原创装置开闸，末地试炼掉落的钥匙可绕过频道谜题，镜子仅用于返回已绑定安全点；频道/奖励用数据，开闸状态留在服务端。试验矩阵：两人异步到场、一人离线时续播、旧区块接新地形、同极断线和堵死目标；先用静态数据核对标签、连接件、掉落与坐标门槛，再由玩家实测，不把建议写成现有玩法。参考 `src/main/java/net/bunten/enderscape/block/MagniaRadioBlockEntity.java:61`、`src/main/java/net/bunten/enderscape/mixin/TrialSpawnerDataMixin.java:41`。未逐一细读全部 NBT 模板、建材和植被变体、全量配方/战利品、音频及各渲染 Mixin；其他两档仅核基线和入口，未验证联机、旧存档边界或实际客户端效果。
