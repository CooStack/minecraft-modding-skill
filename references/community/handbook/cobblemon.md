# Cobblemon / 方块宝可梦

概览：Minecraft Java **1.21.1**，归档固定为 `tags/1.8.4`、`b79dbcca802e10fb7eda89c568a874f7891a2d28`；清单列 Fabric `1.8.4F` 与 NeoForge `1.8.4NF`，本项目无 26.4 条目，不外推兼容性。版本见 `gradle.properties:11`。本地索引计 3,030 个代码文件（主要包：API 830、客户端 772、网络 332、宝可梦 125、对战 108、方块 104、实体 96、物品 91），另有数据 8,082、纹理 7,171、模型 4,322、配方 1,896、动画 1,082、标签 625、方块状态 524。以下是源码抽查手册，不是安装验证；路径均相对于归档根。MPL-2.0 的代码许可不等于角色、模型或素材授权。

## 两个加载器怎样启动同一套内容？

Fabric 先调用公共预初始化，再执行公共初始化，自行向原版注册表写入内容；NeoForge 在模组总线配置监听器，由 `FMLCommonSetupEvent` 调用公共初始化，并以客户端发行侧条件保护客户端入口。共同层启动 Showdown 与数据提供器，并订阅服务器刻驱动任务；不要把渲染或 GUI 放到两端共用的注册回调。移植附属内容时应分别检查物品、方块、实体、菜单与配方注册时序。

依据：`fabric/src/main/kotlin/com/cobblemon/mod/fabric/CobblemonFabric.kt:96`、`neoforge/src/main/kotlin/com/cobblemon/mod/neoforge/CobblemonNeoForge.kt:113`、`neoforge/src/main/kotlin/com/cobblemon/mod/neoforge/CobblemonNeoForge.kt:154`、`common/src/main/kotlin/com/cobblemon/mod/common/Cobblemon.kt:321`。

## 如何用数据包定义物种与形态？

物种注册表以命名空间 ID 和图鉴编号建索引，初始化物种、解析进化招式，再把对战所需表示送入 Showdown。定义属于注册表，具体等级、性格、招式等属于个体，别把变体外观、个体属性和新物种混为一谈。数据提供器允许生成预设、对话等重载，但物种、招式与特性标为不可重载；新增物种后不要只看客户端资源刷新，应完整重启验证，并检查引用和编号冲突。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/api/pokemon/PokemonSpecies.kt:156`、`common/src/main/kotlin/com/cobblemon/mod/common/api/pokemon/PokemonSpecies.kt:231`、`common/src/main/kotlin/com/cobblemon/mod/common/data/CobblemonDataProvider.kt:78`。

## 野外在哪里刷新？怎样用零食吸引？

自然刷新围绕玩家的生成器运行；生成动作复制属性模板，按等级区间取样，保留生成原因，设置基础亲密度、季节特征、携带物与掉落。放置可诱引的零食另走局部生成器，不选群体条目；附近没有合适玩家或没有动作时不生成，生成成功再处理进食表现与消耗。新增生态先调生成池、条件和权重，不要改实体构造来弥补生态条件；对照相邻群系及不同时间抽测。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/api/spawning/BestSpawner.kt:74`、`common/src/main/kotlin/com/cobblemon/mod/common/api/spawning/detail/PokemonSpawnAction.kt:39`、`common/src/main/kotlin/com/cobblemon/mod/common/block/entity/PokeSnackBlockEntity.kt:101`、`common/src/main/kotlin/com/cobblemon/mod/common/block/entity/PokeSnackBlockEntity.kt:149`。

## 投球命中后，什么时候才算收服？

向野生个体投球后，球实体将目标锁为忙碌，捕获计算器给出结果，事件可修改结果，调度摇晃再结算。成功分支仍检查目标存活且野生，避免把动画当作入队凭据；球实体本身不保存。战斗中由 `BattleCaptureAction` 通知界面开始、摇晃和结束，成功时另向 Showdown 写入捕获动作。做新球优先验证计算器和事件，分别测直接投掷、战中捕捉及队伍满员。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/entity/pokeball/EmptyPokeBallEntity.kt:333`、`common/src/main/kotlin/com/cobblemon/mod/common/entity/pokeball/EmptyPokeBallEntity.kt:496`、`common/src/main/kotlin/com/cobblemon/mod/common/battles/BattleCaptureAction.kt:34`。

## 如何开战、提交动作与退出？

挑战野生个体、玩家或训练师时，由构建层准备参战者和队伍；注册表创建 `PokemonBattle`，可由开战前事件拒绝，启动时把队伍打包交给 Showdown。解释器把回传消息映回游戏战局；退出、关闭战局和断线有各自入口，不能用关掉界面代替服务端结束。自定义规则先区分开战条件、Showdown 回合规则、游戏侧战后处理；测队伍不足与一方中途断线。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/battles/BattleBuilder.kt:52`、`common/src/main/kotlin/com/cobblemon/mod/common/battles/BattleRegistry.kt:197`、`common/src/main/kotlin/com/cobblemon/mod/common/battles/BattleRegistry.kt:37`、`common/src/main/kotlin/com/cobblemon/mod/common/battles/ShowdownInterpreter.kt:136`。

## 队伍、电脑与个体存档各管什么？

空手点电脑时，服务端取底座方块实体，战中拒绝打开；找到玩家的电脑存储才创建近距离链接并下发界面。个体有 NBT/JSON 序列化入口，玩家队伍加不下时尝试溢出到电脑。做远程终端应复用存储和会话校验，而不是维护第二份个体名单；测电脑满、终端拆除和重连后的所有权。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/block/PCBlock.kt:263`、`common/src/main/kotlin/com/cobblemon/mod/common/api/storage/party/PlayerPartyStore.kt:61`、`common/src/main/kotlin/com/cobblemon/mod/common/pokemon/Pokemon.kt:1415`。

## 经验、进化和招式学习怎样衔接？

获得经验后由个体按成长组计算等级门槛，并受配置等级上限约束；进化通过个体的进化控制器管理，不等于只改物种字段。升级有独立的进化类型，交换进化另在交易交换完成后检查；技能机对场上实体走物品交互。新增成长路线时分别测经验跨多级、满级、要求不满足和招式学习，别把动画成功当作服务端数据已更新。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/pokemon/Pokemon.kt:2099`、`common/src/main/kotlin/com/cobblemon/mod/common/pokemon/evolution/variants/LevelUpEvolution.kt:26`、`common/src/main/kotlin/com/cobblemon/mod/common/item/interactive/TechnicalMachineItem.kt:31`。

## 玩家之间怎么交换？

交易请求检查距离和双方队伍，掉线取消活动交易；真正交换时服务端重新确认两个个体仍在各自队伍。取出任一方失败会尝试恢复已取出的另一方；成功后根据原训练师缓存恢复或重置亲密度，再尝试交换进化。附属插件宜订阅交易前后事件，不自行复制个体；测试邀请期间离开、确认前改队伍和失败回滚。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/trade/TradeManager.kt:74`、`common/src/main/kotlin/com/cobblemon/mod/common/trade/TradeManager.kt:101`。

## 图鉴如何区分见过、拥有和新外观？

持图鉴使用进入持续使用流程，扫描由使用刻处理；图鉴记录在玩家数据管理器，不是道具的唯一属性。看见记遭遇，获得记拥有并同步技能机数据，已拥有个体外观属性变化或升级也能更新图鉴。扩充图鉴时把分类与进度分开验证；只渲染一只个体不能保证登记，跨玩家也不应共享习得信息。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/item/PokedexItem.kt:35`、`common/src/main/kotlin/com/cobblemon/mod/common/events/PokedexHandler.kt:20`。

## 牧场和治疗机怎么使用？

空手开牧场时战中拒绝，服务端以底座实体为准，计算权限并发出电脑 ID、链接、牵系上限与名单；牵系不是把玩家所有权转给方块，漫游也受区域约束。治疗机另查战斗、占用、是否需要恢复和电量，是否治疗电脑由游戏规则控制。做分享牧场或辅助治疗请复用对应权限判断，测访客、越界、空队伍与占用状态。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/block/PastureBlock.kt:257`、`common/src/main/kotlin/com/cobblemon/mod/common/block/entity/PokemonPastureBlockEntity.kt:76`、`common/src/main/kotlin/com/cobblemon/mod/common/block/HealingMachineBlock.kt:138`。

## 骑乘动作由谁决定？

与个体交互尝试骑乘时，服务端先查可骑条件和前置事件，再挂载乘客；骑乘刻处理耐力与姿态同步。行为和运动条件来自表现形态与骑乘设置，`RidingAnimation` 传输的是动画文件名与动作名，不承载移动逻辑。新增坐骑时分别测试挂载拒绝、耐力归零和姿态切换，而非只验证能播放动画。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/entity/pokemon/PokemonEntity.kt:1611`、`common/src/main/kotlin/com/cobblemon/mod/common/entity/pokemon/PokemonEntity.kt:2344`、`common/src/main/kotlin/com/cobblemon/mod/common/api/riding/RidingAnimation.kt:15`。

## 球果和树果怎样收获与变异？

与成熟球果交互会收获并重设方块状态；树果有生长刻、骨粉和变异逻辑，先汇集符合条件的变异候选，再通过事件和随机抽样决定结果。种类由数据注册表解析，植株表现不能代替品种记录。新增作物宜复用品种定义、产物表和收获事件，分别测试未成熟、成熟及相邻作物不满足条件。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/block/ApricornBlock.kt:149`、`common/src/main/kotlin/com/cobblemon/mod/common/block/BerryBlock.kt:127`、`common/src/main/kotlin/com/cobblemon/mod/common/block/BerryBlock.kt:149`。

## 篝火锅如何烹饪，鱼饵如何影响钓获？

锅菜单用九格网查有序与无序烹饪配方，预览可应用调味，实际烹饪由篝火方块实体的服务端刻处理；菜单预览不等于已产出。抛竿后浮标先抽取宝可梦生成机会，查鱼饵效果、局部生成候选与权重，再求反应窗口；缺竿或无有效玩家会中止相关分支。扩展可让原创食材同时做菜和作饵，但应验证没命中配方和没选中钓获的行为。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/block/campfirepot/CookingPotMenu.kt:161`、`common/src/main/kotlin/com/cobblemon/mod/common/block/entity/CampfireBlockEntity.kt:146`、`common/src/main/kotlin/com/cobblemon/mod/common/entity/fishing/PokeRodFishingBobberEntity.kt:360`。

## 化石复原机在哪些条件下开始、谁能领取？

监视器、分析仪和复原罐组成结构，由分析仪位置充当控制端。投入化石与有机材料，解析出有效结果且达到料量才从等待转为倒计时；空手可以在尚未运行且未产出时取回化石。产出后持球领取，在保护期内会检查操作者归属，结果进入玩家队伍。加新化石优先配数据，而不是复制多方块控制器；测试缺料、不匹配组合和他人领取。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/block/multiblock/FossilMultiblockStructure.kt:102`、`common/src/main/kotlin/com/cobblemon/mod/common/block/multiblock/FossilMultiblockStructure.kt:404`。

## 训练师、对话与世界生成在哪里扩展？

训练师是独立 NPC 实体，交互入口与对战配置均不等于野生个体；数据入口分列 NPC 模板、职业、对话、队伍池与队伍组成，对话可重载而 NPC 模板、职业不可按同一契约重载。地物生成与野生个体刷新也不同：NeoForge 修改器以可选群系标签筛选已放置特征。做地区任务可组合原创对话、训练师配置和地标，并用新区块验证地物，不拿老区块无变化判定失效。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/entity/npc/NPCEntity.kt:625`、`common/src/main/kotlin/com/cobblemon/mod/common/data/CobblemonDataProvider.kt:93`、`neoforge/src/main/kotlin/com/cobblemon/mod/neoforge/worldgen/CobblemonBiomeModifiers.kt:46`。

## 模型、纹理和动作为什么要分开？

以妙蛙种子原档只作观测：解析器按 aspects 组合选 poser、模型和贴图；普通 PNG 为 **64×64**，不透明像素中常用青绿 `#3FA29D`、`#47B4A5`、浅青绿 `#62D5B4` 和叶绿 `#6AB236`。雄性几何有 62 根骨，躯干盒 `8×6×10`，UV 起点 `[0,0]`。poser 按站立、战斗、行走、睡觉选循环；濒死以主动画播 3 秒，眨眼是约 0.1667 秒的随机点缀，叫声动作 1 秒。原创生物应先拆骨架与 UV，再画贴图，并测同姿态战斗切换、缺变体资源及动画骨名对齐。

依据：`common/src/main/resources/assets/cobblemon/bedrock/pokemon/resolvers/0001_bulbasaur/0_bulbasaur_base.json:4`、`common/src/main/resources/assets/cobblemon/bedrock/pokemon/models/0001_bulbasaur/bulbasaur_male.geo.json:56`、`common/src/main/resources/assets/cobblemon/bedrock/pokemon/posers/0001_bulbasaur/bulbasaur.json:7`、`common/src/main/resources/assets/cobblemon/bedrock/pokemon/animations/0001_bulbasaur/bulbasaur.animation.json:387`、`common/src/main/resources/assets/cobblemon/bedrock/pokemon/animations/0001_bulbasaur/bulbasaur.animation.json:625`。

## 联机同步、附属兼容与原创测试怎么安排？

界面按包显示战况、存储与效果，网络表分 S2C、C2S 并绑定解码及处理器；新增界面只能提交玩家意图，个体归属和资格须从服务器状态校验。源码有 JEI 的树果变异、酿造与篝火锅类别、Adorn 木材变体接入，NeoForge 客户端有 AppleSkin 安装检查；这些是接入线索，不是整合包兼容结论。原创玩法建议做「夜间苔湾观察站」：仅在指定水域令原创种类响应特定饵，扫描只记遭遇、正式获得才记拥有；在两种加载器上分别设计无附属、带 JEI、双人交易中断及重连的对照测试，不照搬原角色或贴图。

依据：`common/src/main/kotlin/com/cobblemon/mod/common/CobblemonNetwork.kt:301`、`common/src/main/kotlin/com/cobblemon/mod/common/integration/jei/CobblemonJeiPlugin.kt:35`、`common/src/main/kotlin/com/cobblemon/mod/common/integration/AdornCompatibility.kt:15`、`neoforge/src/main/kotlin/com/cobblemon/mod/neoforge/client/CobblemonNeoForgeClient.kt:241`。

未逐项阅读：全物种与生成池、所有 AI 传感器和行为、Showdown 指令与特殊战斗机制、MoLang 内建函数、外观叠层与特效、命令权限、存储后端与数据修复、各加载器可选依赖矩阵；未运行上游代码、客户端或专服，未验证附属的实际联机兼容性。
