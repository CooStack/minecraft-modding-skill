# Spectrum / 频谱世界

本文以 Minecraft Java 1.21.1、Fabric `heads/1.21.1-fabric` 的提交 `290af943e1b9de520fd58b44e39c9c4af4859062` 为准：配置标注模组 1.10.6、Fabric Loader 0.16.14、Parchment 2024.11.17（`gradle.properties:6`）。独立的 NeoForge `heads/1.21.1-neoforge` 提交 `2122827f27ced60788365e9c43ed9acef39e0f88` 标注 NeoForge 21.1.249、模组 `1.13.2-1.21.1-neo`，与清单列出的 1.13.1 发行版不同；其加载器与 Curios 依赖见该归档 `gradle.properties:12`、`src/main/templates/META-INF/neoforge.mods.toml:50`，不把实现混入下文。清单没有 Spectrum 的 26.4 条目，不能推出上游不存在移植。

Fabric 索引分类计数含 1770 个代码、3617 个模型、2978 个纹理、2857 个配方、200 个动画文件；大包包括注册、揭示进度、交互装置、REI/EMI、Modonomicon、生物、世界生成和客户端表现。配方、战利品、进度、结构及手册条目分属数据资源，视觉分属资产资源。以下是代表性调用链、源码静态观察和独立扩展建议，并非运行结果。

## 入口如何分开注册、存档和表现？

Fabric 分 common/client 入口，也声明 CCA、REI、EMI 入口。common 先注册内部注册表、墨色和物品数据组件，再装方块、物品、配方类型与序列化器、实体、网络及数据重载；客户端另装模型层、接收器、HUD 和粒子工厂。方块实体 NBT、物品组件、玩家/实体 CCA 与世界 SavedData 不是同一个状态源。加装置时用服务器决定产出，再同步表现；建议先以专服缺客户端类为失败用例。`src/main/resources/fabric.mod.json:31`、`src/main/java/de/dafuqs/spectrum/SpectrumCommon.java:106`、`src/main/java/de/dafuqs/spectrum/SpectrumClient.java:33`。

## 为什么发现前看不到某些颜色或配方？

通过探索和制作获得进度；基座配方可同时要求配方阶级和特定进度。配方的秘密标志另有提示文本约定，不等于服务器授权；客户端收到非入服的进度更新后处理解锁提示。揭示与染色显示也有单独客户端回调。扩展时请分开“玩家进度”“浏览器是否显示”和“机器能否执行”，测试新玩家与已解锁玩家并存。`src/main/java/de/dafuqs/spectrum/recipe/pedestal/PedestalRecipe.java:227`、`src/main/java/de/dafuqs/spectrum/api/recipe/GatedRecipe.java:50`、`src/main/java/de/dafuqs/spectrum/SpectrumClient.java:104`。

## 基座、配方板与自动出货如何配合？

右击开菜单，格子含制作材料、五种宝石粉、配方板和输出。服务端优先匹配基座配方，可按配置回退原版制作，配方板把候选限制为指定配方；结构阶级、玩家资格、容量都可能挡住制作，不能以配方浏览器显示为准。基座自己存物品、所有者、进度、经验和当前配方标识；成品可尝试送入相邻容器或成为掉落物。扩展先测错误配方板和输出塞满。`src/main/java/de/dafuqs/spectrum/blocks/pedestal/PedestalBlock.java:178`、`src/main/java/de/dafuqs/spectrum/blocks/pedestal/PedestalBlockEntity.java:284`、`src/main/java/de/dafuqs/spectrum/blocks/pedestal/PedestalBlockEntity.java:588`。

## 铁砧破碎和余烬炉何时出货？

让铁砧落向地面物品；下落伤害入口转给 `AnvilCrusher`，按配方比例乘伤害取整，最多处理当前堆数量。没匹配或取整为零不转化，成功时减地上材料，拆堆生成产物并可给经验。余烬炉用菜单投料，炉方块实体另在服务端选择专用或高炉配方、推进时间并保存当前配方标识。扩展宜分别测低落差、大堆和炉子重载，别共用产出状态。`src/main/java/de/dafuqs/spectrum/mixin/FallingBlockEntityMixin.java:21`、`src/main/java/de/dafuqs/spectrum/recipe/anvil_crushing/AnvilCrusher.java:20`、`src/main/java/de/dafuqs/spectrum/blocks/cinderhearth/CinderhearthBlockEntity.java:248`。

## 融合神龛为什么突然散料？

搭完整多方块，直接右击投入物件，兼容容器可交互流体，潜行或空手取回末项。神龛方块实体掌管流体、交互者与计时；库存变化重算配方，服务端每 60 个制作刻复核玩家资格、世界条件、结构和露天。资格/条件失败归零；结构或露天失效则还会散料。同类仪式宜区分可等待的条件与需返还输入的结构破坏。`src/main/java/de/dafuqs/spectrum/blocks/fusion_shrine/FusionShrineBlock.java:210`、`src/main/java/de/dafuqs/spectrum/blocks/fusion_shrine/FusionShrineBlockEntity.java:147`。

## 附魔台与灵魂注入台各自检查什么？

Spectrum 附魔台先验结构，手持物品交换，经验存储物可放独立槽；潜行或空手按槽取回。普通附魔由所需经验决定工时（每点四刻），另有升级配方，冲突/超限受所有者权限约束。灵魂注入台也要求结构后交换物品，方块实体保存所有者与计时，运行中定期复核并按进度发演出；演出不能代替完成判定。新增升级先测无权限、缺经验、仪式中拆结构三条路径。`src/main/java/de/dafuqs/spectrum/blocks/enchanter/EnchanterBlock.java:92`、`src/main/java/de/dafuqs/spectrum/blocks/enchanter/EnchanterBlockEntity.java:137`、`src/main/java/de/dafuqs/spectrum/blocks/spirit_instiller/SpiritInstillerBlock.java:121`、`src/main/java/de/dafuqs/spectrum/blocks/spirit_instiller/SpiritInstillerBlockEntity.java:124`。

## 药剂工坊和发酵桶为何不共享计时？

药剂工坊投基底与试剂，由方块实体走酿造、物品制作或反应三类配方；启动前检查输出空间，数字进度用于菜单。滴定桶装入材料和液体后用彩色木板封桶，右击查询，达到配方时长后潜行右击开桶；无合格配方不能封，未到时不能开。桶的封/开时间是方块实体存的现实时间戳，不是工坊那样按游戏刻推进。扩展发酵配方应测试停服及系统时钟回拨。`src/main/java/de/dafuqs/spectrum/registries/SpectrumRecipeTypes.java:27`、`src/main/java/de/dafuqs/spectrum/blocks/potion_workshop/PotionWorkshopBlockEntity.java:119`、`src/main/java/de/dafuqs/spectrum/blocks/titration_barrel/TitrationBarrelBlock.java:105`、`src/main/java/de/dafuqs/spectrum/blocks/titration_barrel/TitrationBarrelBlockEntity.java:101`。

## 宝石采集、墨能与选色器如何衔接？

母岩随机刻生长宝石；水晶药房按周边合格方块和数据加载的模拟条目计算产出，别把所有收集都当成实体掉落吸取。选色器菜单选注册表上的墨色，方块实体另存选色与受容量约束的墨容器；空选择与墨量不足要区别于真实颜色。扩展可先增加模拟条目，另测有效邻居、没有可选墨色和容器已满。`src/main/java/de/dafuqs/spectrum/blocks/gemstone/SpectrumBuddingBlock.java:36`、`src/main/java/de/dafuqs/spectrum/blocks/energy/CrystalApothecaryBlockEntity.java:79`、`src/main/java/de/dafuqs/spectrum/blocks/energy/ColorPickerBlockEntity.java:103`。

## 晶体培养装置何时停止生长？

供给配方对应的培养液与墨色；某些配方还要催化剂，催化剂分别修正成长速度与耗墨。服务端方块实体推进阶段，无必要催化剂、介质不符或墨不足不能继续；介质、墨存量和成长阶段属于装置，不由光环决定。扩展建议按配方测试移走介质、误接墨色、重载后的边界。`src/main/java/de/dafuqs/spectrum/blocks/crystallarieum/CrystallarieumBlockEntity.java:140`、`src/main/java/de/dafuqs/spectrum/blocks/crystallarieum/CrystallarieumBlockEntity.java:244`。

## Pastel 网络怎样运输而不只是画连线？

连接节点与容器，支持筛选的节点右击进入菜单；解锁后可持升级件装环，潜行空手卸环。服务端用网络图求路径，按节点优先级推进有耗时的传输，路径不存在不创建传输；世界 SavedData 管理网络，客户端网络类负责呈现。适配其他库存先测节点断开、区块离线或目的端拒收，核算在途货物而非只看连线。`src/main/java/de/dafuqs/spectrum/blocks/pastel_network/nodes/PastelNodeBlock.java:124`、`src/main/java/de/dafuqs/spectrum/blocks/pastel_network/network/PastelTransmissionLogic.java:163`、`src/main/java/de/dafuqs/spectrum/blocks/pastel_network/network/ServerPastelNetworkManager.java:55`。

## 红石频道、容器权限和接口有什么分别？

给红石收发器对频道，接收端的事件条件检查染料颜色与当前频道，频道取自方块状态。心契箱另用所有者 UUID 和姓名记录身份；通用物品传输查询明确得到空存储，不应假设漏斗能代替本人。滴定桶和神龛则有定向流体接口注册。扩展自动化宜用接口白名单，测错频道和非所有者，不从 GUI 是否能开推导管道权限。`src/main/java/de/dafuqs/spectrum/blocks/redstone/RedstoneTransceiverBlockEntity.java:82`、`src/main/java/de/dafuqs/spectrum/blocks/chests/HeartboundChestBlockEntity.java:93`、`src/main/java/de/dafuqs/spectrum/SpectrumCommon.java:262`。

## 如何进入 Deeper Down，维度配置在哪？

指南以破开基岩后出现暗色门作为线索；实际碰撞传送只在服务端允许过门且无冷却时处理。地狱中另有上下基岩层互通路径；Deeper Down 用独立噪声、多噪声生物群系配置，晶体花园、龙腐沼泽等是不同键。维度配置归数据包，冷却归实体。新增入口应测试重入冷却、阻塞落点和返回路径；不要把地狱顶底互通当作进入深层的通用规则。`src/main/resources/assets/spectrum/lang/en_us.json:2522`、`src/main/java/de/dafuqs/spectrum/blocks/DeeperDownPortalBlock.java:119`、`src/main/resources/data/spectrum/dimension/deeper_down.json:4`。

## 夜间流星、钓鱼和玉藤由谁推进？

正常世界刻每逢能被 100 整除、且在夜间和配置维度列表内才尝试刷流星；流星实体另存品种、剩余敲击次数及硬化标志。专用钓竿再次使用收回浮标，潟湖、熔融与基岩各有浮标类型。玉藤根用最后生长时刻限制跨日再长；不要误作真实时间发酵。扩展探索奖励宜分别测试禁用时钟、错介质和同日重复触发。`src/main/java/de/dafuqs/spectrum/registries/SpectrumEventListeners.java:164`、`src/main/java/de/dafuqs/spectrum/entity/entity/ShootingStarEntity.java:415`、`src/main/java/de/dafuqs/spectrum/items/tools/SpectrumFishingRodItem.java:31`、`src/main/java/de/dafuqs/spectrum/blocks/jade_vines/JadeVineRootsBlockEntity.java:49`。

## 特殊流体、原初火和衰变影响哪些状态？

四种流体各注册静止态和流动态，映射到墨色；遇其他液体的结果由具体方块决定，在极热维度还可改成替代方块。扔物品进原初火会由原初火配方处理物品实体；衰变方块另用计划刻扩散，有是否可传播到方块实体的参数。三者数据归属分别是流体/世界方块、配方/物品实体和世界方块/计划刻。扩展先测不匹配配方、方块实体保护与液体接触方向。`src/main/java/de/dafuqs/spectrum/registries/SpectrumFluids.java:57`、`src/main/java/de/dafuqs/spectrum/blocks/fluid/SpectrumFluidBlock.java:84`、`src/main/java/de/dafuqs/spectrum/blocks/PrimordialFireBlock.java:152`、`src/main/java/de/dafuqs/spectrum/blocks/decay/DecayBlock.java:100`。

## 工具、饰品和防护怎样处理失败与重生？

自然法杖使用时从数据加载器查询目标方块转换；没有对应目标时不能凭客户端预览改世界。全能加速器完成蓄力后仅由服务器玩家路径生成弹体，缺弹或不能支付会响失败音。灰烬头环在允许伤害事件里检查装备和冷却；Azure Dike 防护属于实体 CCA，玩家克隆自定义恢复，击杀记录却明确不复制。扩展前分别测空材料、快速重复触发和死亡重生。`src/main/java/de/dafuqs/spectrum/items/magic_items/NaturesStaffItem.java:117`、`src/main/java/de/dafuqs/spectrum/items/tools/OmniAcceleratorItem.java:55`、`src/main/java/de/dafuqs/spectrum/registries/SpectrumEventListeners.java:355`、`src/main/java/de/dafuqs/spectrum/cca/SpectrumComponentInitializers.java:11`。

## 怎样读贴图、模型和两类动画？

培养装置方块贴图实测 128×128，完全不透明像素最高频为深灰 `#47464C`、灰褐 `#5E5A5C`、浅灰粉 `#C9BDBC`。模型为多件长方体；内沿 `b-inner` 从 `[15,16,15]` 到 `[1,15,1]`，北面显式 UV `[9.75,2.125,8,2]`，用材质槽 `#1`。客户端按 `INACTIVE`/`ACTIVE`/`IDLE` 以 30/15/13 刻平滑切换，渲染器用部分刻驱动光环并另画液面和催化剂；未建动画器则跳过。纯净流星贴图是 16×48 的三帧条带，主色含 `#85FBFF`、`#85FFA8`、`#A6CFFF`，每帧 600 刻、插值。原创素材建议先独立建模及展 UV，再用状态区分空仓、待机和工作。`src/main/resources/assets/spectrum/models/block/crystallarieum.json:8`、`src/main/java/de/dafuqs/spectrum/blocks/crystallarieum/CrystallarieumBlockEntity.java:392`、`src/main/java/de/dafuqs/spectrum/render/animation/FlowAnimator.java:35`、`src/main/resources/assets/spectrum/textures/block/pristine_shooting_star.png.mcmeta:2`。

## 附属该接数据包、浏览器还是可选集成？

优先添加配方、标签、世界生成或 reload 监听器已有的数据资源，沿服务端配方执行验证，再加 EMI/REI 浏览；Modonomicon 提供游戏内手册。Fabric 集成包按模组已加载、且不在配置跳过名单时启用，Alloy Forgery、Traveler’s Backpack 有注册调用；Create、AE2、Botania 的调用在该快照被注释，不能仅凭类或资源存在认定已启用。附属应分别测本体、两者同装、缺可选依赖、专服，NeoForge 另审。`src/main/java/de/dafuqs/spectrum/SpectrumCommon.java:215`、`src/main/java/de/dafuqs/spectrum/compat/SpectrumIntegrationPacks.java:29`、`src/main/java/de/dafuqs/spectrum/compat/emi/SpectrumEmiPlugin.java:122`、`src/main/java/de/dafuqs/spectrum/compat/REI/REIClientIntegration.java:109`。

## 原创实验与未读范围

建议做一台原创调色气象仪：首次采样只授予发现，后续才允许用带标签的天气样本和指定墨色换滤片，物流只搬滤片。借鉴神龛的定期复核与基座输出检查：双玩家在同台测试权限隔离，将输出塞满、切换天气、卸载区块后重启，核算输入、在制品和产出，确认失败时只有客户端提示而不会多扣料。建议测试而非上游功能。`src/main/java/de/dafuqs/spectrum/blocks/fusion_shrine/FusionShrineBlockEntity.java:147`、`src/main/java/de/dafuqs/spectrum/blocks/pedestal/PedestalBlockEntity.java:332`。

未逐项读完装饰、作物、食物、雕像、头颅、记忆、爆炸配置、每种生物 AI、结构模板、全配方与全部兼容标签；未做 NeoForge 玩法差异审计、资产许可证审查或任何客户端、专服运行验证。
