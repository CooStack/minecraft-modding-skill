# Neo Origins

本文以 Minecraft 1.21.1、NeoForge、`heads/1.21.1` 的 `4363c0b8a9d2269a76eab10fced1e7e056bba59d` 为准，清单收录发行版 `v2.2.46+1.21.1`。源码以 NeoForge 21.1.265 构建，声明最低 21.1.224；未发现独立的 Fabric 或 Forge 发行条目，能读 Origins 数据包不等于支持其加载器。26.4 是独立的 `heads/26.4` / `b70009b4e4e8348df4c127918f5de6cce4b441a6`，对应 `v2.2.46+26.4` Beta、NeoForge 26.4.0.4-beta、Java 25；其构建还注明部分兼容库暂借 26.3 API 编译，不把它们当 26.4 运行保证。以下行号均指 1.21.1，另有标注者除外。版本依据：`gradle.properties:13`、`src/main/resources/META-INF/neoforge.mods.toml:12`；26.4：`gradle.properties:13`、`build.gradle:13`、`build.gradle:85`。

1.21.1 索引有 1004 个代码文件、1308 个数据条目、49 张纹理、11 个模型和 6 个动画条目（计数含测试及示例等）；最大代码群是内置能力、兼容适配、客户端和服务逻辑。主类同时装配物品、方块、实体、效果、配方、附件、网络与专用客户端钩子。扩展前先判断需要的是数据定义、服务端能力，还是纯客户端表现，避免用渲染端状态决定玩法。`src/main/java/com/cyberday1/neoorigins/NeoOrigins.java:165`

## 初次加入怎么选种族和职业？

首次进服检查还未填的选择层；配置可跳过、自动选人类或随机分配，否则开选择界面。已有种族的回归玩家不会被当成新人。`origin` 层的成员包括人类、人鱼、鞘翅族、幻影等，职业另有 `class` 层；服务端收到选择后重查层的可用成员、定义是否存在及唯一占用，管理员创造模式有唯一占用豁免。占用属于服务器，结果属于玩家；附属应把新人提示、成员条件与唯一占用分开配置。`src/main/java/com/cyberday1/neoorigins/event/PlayerLifecycleEvents.java:293`、`src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java:975`、`src/main/resources/data/neoorigins/origins/origin_layers/origin.json:4`

## 起源球和职业球能反悔吗？

右键起源球时，服务器先按使用次数计算经验等级成本，等级不足直接拒绝；打开界面只登记待提交，首次有效选择才撤销旧能力、扣经验、消耗球并更新计数，直接退出不损失。起源球只重选种族层，职业球有自己的入口；其他层占用不应被误清。物品进原版工具与实用物品栏，也有原版数据配方。扩展新球时，测试双人争同一唯一种族和打开后退出，别在右键时先扣费。`src/main/java/com/cyberday1/neoorigins/content/OrbOfOriginItem.java:49`、`src/main/java/com/cyberday1/neoorigins/content/OrbOfClassItem.java:41`、`src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java:1017`、`src/main/java/com/cyberday1/neoorigins/content/ModItems.java:52`、`src/main/resources/data/neoorigins/recipe/orb_of_origin.json:1`

## 数据包上载后，定义按什么顺序生效？

`originpacks` 被挂为服务器数据和客户端资源的包来源。重载先读原生能力并翻译一部分旧格式，再注入兼容路线 B，之后才读种族、层、生物种族及全局能力；实体组、可复用变形、界面主题也各有管理器。定义 ID 不等于玩家已持有的状态，未知类型和嵌套图错误应从加载日志排查。扩展时先跑通一个能力和一个层成员，再补展示资源；声明包内新物品的自动注册发生在注册表冻结前，勿把 `/reload` 当注册新物品的替代。`src/main/java/com/cyberday1/neoorigins/NeoOrigins.java:222`、`src/main/java/com/cyberday1/neoorigins/NeoOrigins.java:298`、`src/main/java/com/cyberday1/neoorigins/data/PowerDataManager.java:515`

## 登录、死亡与重载后，哪些能力还在？

玩家种族数据是 NeoForge 附件，走自身 Codec 并设置为死亡复制；并非每个字段都持久化，例如激活冷却是会话状态。全服数据同步时，先让在线角色对账旧、新能力，清理已不持有能力遗留的隐藏或发光记录，再重算全局授予、修复资源描述，最后送下定义、按键与主题。扩展时分别测试掉线重入、死亡、在线删能力三条路径，不要把客户端 HUD 或监听句柄存进持久数据。`src/main/java/com/cyberday1/neoorigins/attachment/OriginAttachments.java:15`、`src/main/java/com/cyberday1/neoorigins/attachment/PlayerOriginData.java:63`、`src/main/java/com/cyberday1/neoorigins/event/PlayerLifecycleEvents.java:367`

## 主动键、持续按压和事件能力怎么接？

客户端按键上送翻译键和是否持续按住，服务端拒绝未声明键，只对非连续输入做去抖，再由按键注册表分发。被动事件不经按键：`EventPowerIndex` 按玩家和事件索引回调，提供注册、撤销、事件分发及数值修饰入口。扩展者应区分按下一次、每刻按住和释放；在实际能力上处理资格、条件及冷却，撤销时解除监听，并测试旧客户端在重载后短暂发送已删除的键。`src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java:2233`、`src/main/java/com/cyberday1/neoorigins/service/EventPowerIndex.java:188`

## 怎样临时授予能力，而不替换玩家的种族？

任务、管理命令或 API 可从指定来源授予能力。`PowerGrantService` 展开组合，若没有可解析成员则拒绝；账本记录能力、来源和可选关联层。已经生效的叶能力不会因为第二个来源又触发一次授予。切换种族由 `OriginChangeService` 处理层记录、占用与相关能力，不等同于清空全部来源。全局集合还有独立的在线对账与生物生成入口，没选种族也可得到。附属务必用自己的来源 ID，测试两来源授予同能力后只撤回其一。`src/main/java/com/cyberday1/neoorigins/service/PowerGrantService.java:36`、`src/main/java/com/cyberday1/neoorigins/service/OriginChangeService.java:37`、`src/main/java/com/cyberday1/neoorigins/service/GlobalPowerService.java:45`、`src/main/java/com/cyberday1/neoorigins/event/MobOriginEventHandler.java:59`

## 人鱼的水下优势、陆地代价与出生点从哪来？

在人鱼层项确认后，服务器以种族 JSON 的能力列表实施水下呼吸、游速、浮力、水下采掘与食物偏好，同时保留陆地减速和干燥代价。它还声明主世界海洋标签并允许海底；出生定位与复活覆盖是独立服务，不是水下能力本身。全局或分层数据可以换能力而不动出生点；扩展建议用水边、陆地、无可用目标生物群系和既有重生点分别验证。经典模式另有单独变体文件，不与默认数值混读。`src/main/resources/data/neoorigins/origins/origins/merling.json:7`、`src/main/resources/data/neoorigins/origins/classic_origins/merling.json:1`、`src/main/java/com/cyberday1/neoorigins/service/OriginSpawnService.java:102`

## 战斗、移动与交互限制在哪一刻判定？

承伤、攻击、图腾、击退、投射物命中、掉落和状态效果分别挂 NeoForge 事件；摔落、破坏速度、物品使用速度有移动入口；右键方块或实体、交易、拾取、进食和换装从交互入口处理。能力配置属于数据包，当前持有与激活条件由服务端角色状态决定。做「雨天击退加成」之类的扩展应选匹配的事件和实体上下文，不要把伤害与击退混在一次数值修改里；验证无攻击者的环境伤害与投射物所有者。`src/main/java/com/cyberday1/neoorigins/event/CombatPowerEvents.java:60`、`src/main/java/com/cyberday1/neoorigins/event/MovementPowerEvents.java:22`、`src/main/java/com/cyberday1/neoorigins/event/InteractionPowerEvents.java:63`

## 配方可见就一定能制作吗？

不一定。起源门槛配方仍可被配方书或浏览器展示，但实际 `matches` 不通过就不能制作；这是保证资格而不隐藏索引的做法。骨粉、附魔、熔炼、锻造、铁砧另有事件或结果槽处理，不应期待一个合成回调就能覆盖。配方定义归资源包，结果判定结合当前玩家；建议让同职业、无职业及刚换职业的玩家分别操作，还要测没有玩家上下文的自动化。`src/main/java/com/cyberday1/neoorigins/recipe/OriginGatedRecipe.java:67`、`src/main/java/com/cyberday1/neoorigins/event/CraftingPowerEvents.java:156`

## 精华进化如何出现、拒绝和更换能力？

击杀非玩家生物会累计精华，服务端按配置门槛决定是否提示下一阶。玩家可用进化接受或拒绝命令，拒绝的阶记录在玩家数据里，不会在每次超过同一阈值的击杀后重复弹出。升阶按 `tier_powers` 的 `add` 和 `remove` 重算，例如人鱼二阶用潮涌相关能力替换部分低阶能力。原创附属可设计「退潮进阶」：先给水下移速，升阶换成潮涌，测试刚好跨阈值、拒绝后重登、换种族时旧阶效果是否残留。`src/main/java/com/cyberday1/neoorigins/evolution/EssenceEvolutionManager.java:36`、`src/main/java/com/cyberday1/neoorigins/evolution/EssenceEvolutionManager.java:162`、`src/main/resources/data/neoorigins/origins/origins/merling.json:36`

## 生物起源怎样生成、持久化和掉落？

生成定型时先查生物附件，已有起源不重掷；定制刷怪蛋标记优先于普通生成规则，未知标记记警告并结束该分支，否则按实体类型取规则候选并以稳定顺序考察。赋予与移除只执行声明支持生物的能力，并同步观察者；掉落有独立的全局掉落修饰器注册。建议用同一个起源分别试自然生成、特制刷怪蛋、刷怪笼、区块卸载再载入，以及无适配的玩家专用能力。`src/main/java/com/cyberday1/neoorigins/event/MobOriginEventHandler.java:65`、`src/main/java/com/cyberday1/neoorigins/service/MobOriginService.java:27`、`src/main/java/com/cyberday1/neoorigins/event/MobOriginLootModifiers.java:20`

## 骑乘别的玩家，谁能接受？

发起玩家骑乘后，服务端按配置即时允许、按队伍判定或向目标发请求；团队模式没有 FTB Teams 或 OpenPAC 时会自动允许，不是默认拒绝。待处理请求按目标玩家保存在服务端，接受时取出并检查请求、发起方在线存活和距离（超过 32 格拒绝），再开始骑乘。整合包若需要人人确认，应选择要求确认的策略，并测卸载队伍模组后的行为。`src/main/java/com/cyberday1/neoorigins/service/MountConsentManager.java:41`、`src/main/java/com/cyberday1/neoorigins/service/MountConsentManager.java:78`

## 资源条、主题和编辑界面分别由谁控制？

资源值与能力归服务端；重载后 `ResourcePower` 恢复持有者的资源元数据，禁用资源条时退出。客户端收到资源包后绘制 HUD，可自定义布局；服务器可通过 `data/<命名空间>/neoorigins/active_theme.json` 声明主题并在登录、重载时同步，实际贴图和客户端主题重载分离。扩展新条先确认数值、最大值与展示是否同步，不要用主题颜色判断可用性；建议测多个条同时出现和资源包缺图。`src/main/java/com/cyberday1/neoorigins/power/builtin/ResourcePower.java:282`、`src/main/java/com/cyberday1/neoorigins/client/ResourceHudOverlay.java:54`、`src/main/java/com/cyberday1/neoorigins/NeoOrigins.java:331`

## 如何区分变形的外观与实际体型？

能力可通过 ID 引用实体类型、变体 NBT、比例组成的命名变形；数据包可覆盖命名定义。客户端在玩家渲染前处理替身，还单独处理手部与影子；服务端碰撞相关事件不能用客户端替身大小推断。附属应分别验证第三人称、第一人称、持物、其他客户端观察和狭窄空间碰撞，缺实体或外部模型时不要把外观变化当成能力成功。`src/main/java/com/cyberday1/neoorigins/data/MorphDataManager.java:109`、`src/main/java/com/cyberday1/neoorigins/client/MorphRenderHandler.java:97`、`src/main/java/com/cyberday1/neoorigins/event/MorphHitboxEvents.java:1`

## 球体序列帧与龙卷风的动画怎么做？

起源球贴图为 128×512 纵向图集，可读作四帧 128×128，`frametime: 8`，默认循环一轮 32 刻；非透明像素主色为奶黄 `#FEFEDC`、赭金 `#C29D60` 和陶橙 `#CF724F`。幽灵剑的 16×16 底图全白，JSON 单骨有四盒，刀身 2×14×1、护手 6×1×1，盒 UV 均 `[0,0]`，不能据纯白底图推断游戏中最终颜色。龙卷风是 512×1024 盒 UV 图，漏斗骨首盒 UV `[0,0]`，碎屑另有子骨；渲染器按 `tickCount + partialTick` 插值绕 Y 旋转，基础 6°/刻乘 3，黑洞是 9°/刻。这条旋转链是代码控制，不是骨骼关键帧。做替代视觉时保留 UV 对应，并检验缩放后的可见范围不被误当命中范围。`src/main/resources/assets/neoorigins/textures/item/orb_of_origin_anim.png.mcmeta:3`、`src/main/resources/assets/neoorigins/geo/spectral_sword.geo.json:18`、`src/main/resources/assets/neoorigins/geo/tornado.geo.json:18`、`src/main/java/com/cyberday1/neoorigins/client/renderer/TornadoRenderer.java:44`、`src/main/java/com/cyberday1/neoorigins/content/TornadoVfxEntity.java:31`、`src/main/java/com/cyberday1/neoorigins/client/renderer/BlackHoleRenderer.java:27`

## 管理员如何编辑、保存和上线？

入口有 `/neoorigins` 及 `/origin` 命令树，也有玩家与生物创作界面。保存是提交草稿，服务端检查是否有创作权限、限频、解析并验证后写自定义包；应用则单独请求数据重载，一次只许一个重载在途，并在服务线程回传结果。不要把「草稿已保存」当成「已生效」；附属可先用临时 ID 检查校验错误、无权限与同时应用的结果，再发布给多人存档。`src/main/java/com/cyberday1/neoorigins/command/OriginCommand.java:75`、`src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java:767`、`src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java:810`

## Fabric Origins 附属、脚本和其他软兼容怎么核对？

先拿一个附属的层、种族、能力、条件和动作分别对照。路线 A 翻译并解码，路线 B 补编译事件等类型，缺字段的实现会跳过，不能承诺全部 Apoli 行为。KubeJS 有主动/被动注册及可重载脚本的清理入口；Ars Nouveau、FTB Quests、FTB Ultimine 按安装状态挂接，AppleSkin 仅物理客户端接食物预估钩子，The One Probe 走模组间消息。测试矩阵至少包含仅本体、单个附属、重载及专用服务端；不要用 API 桩或编译成功代替联机验证。`src/main/java/com/cyberday1/neoorigins/compat/OriginsCompatPowerLoader.java:209`、`src/main/java/com/cyberday1/neoorigins/compat/kubejs/JsPowerRegistry.java:141`、`src/main/java/com/cyberday1/neoorigins/NeoOrigins.java:238`

## 尚未逐项核对的部分

未逐项穷举 183 个内置能力索引项、全部配置开关、兼容条件与动作参数、Mixin 注入优先级、第三方资源许可或每套附属组合；26.4 只做版本与部分依赖差异核对。回归测试文件只用作定位，未执行上游代码或启动客户端；读者可从单个现成功能的 Codec、注册和调用者继续追查。`src/main/java/com/cyberday1/neoorigins/data/PowerDataManager.java:404`、`src/test/java/com/cyberday1/neoorigins/service/PowerReloadReconcilerTest.java:1`
