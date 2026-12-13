# Farmer’s Delight / 农夫乐事

正文以 Minecraft 1.21.1 的 NeoForge 本体为准。归档来自 `heads/1.21` 的 `dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259`，声明模组版本 1.3.4、NeoForge 21.1.219。索引收录 246 份代码、531 份配方、178 份标签、369 份模型和 429 张贴图，主要代码集中在方块、注册、物品、方块实体及数据生成。文中行号均相对于各自源码归档的根目录。`gradle.properties:13` `gradle.properties:15` `gradle.properties:20`

## 从哪里找到第一批种子？

探索时留意野生卷心菜、洋葱、番茄、稻和原版作物的野生变种。野生斑块由 configured feature 与 placed feature 拼装，生物群系过滤决定是否尝试生成。`WildCropFeature` 可先铺底层，再抽样放置主、次植物。野生稻另走专用特征，稻株基部能存活才放置。加野生作物时同时检查生物群系过滤、放置条件和采收掉落。`src/main/java/vectorwing/farmersdelight/common/world/WildCropGeneration.java:69` `src/main/java/vectorwing/farmersdelight/common/world/feature/WildCropFeature.java:20` `src/main/java/vectorwing/farmersdelight/common/world/feature/WildRiceFeature.java:44`

## 村庄、旅行商人和战利品如何补充食材？

开启对应配置后，平原、雪原、热带草原、沙漠和针叶林村庄的房屋模板池可加入堆肥堆，村庄农田也可加入本体作物。农民可用绿宝石收购洋葱、番茄、卷心菜或稻，旅行商人可卖种子或作物。部分箱子战利品和玩家击杀掉落也由独立规则追加。做整合包时分别核对生成开关、模板池权重、交易等级和战利品条件。`src/main/java/vectorwing/farmersdelight/common/world/VillageStructures.java:24` `src/main/java/vectorwing/farmersdelight/common/event/VillagerEvents.java:28` `src/main/java/vectorwing/farmersdelight/data/LootModifiers.java:47`

## 堆肥怎样养成沃土？

摆放有机堆肥，让它接受随机刻。它扫描周围 3×3×3 区域的促进方块、带水标签的流体和天空亮度，成功时提升方块状态的分解阶段，末期转成沃土。用锄在上方为空时可耕成沃土耕地。沃土按配置概率对可骨粉催熟且未被排除的植物生效，也能将上方普通红、棕蘑菇转为菌落。扩展堆肥速度先看 `COMPOST_ACTIVATORS`，扩展植物则验证骨粉条件与上下种植标签。`src/main/java/vectorwing/farmersdelight/common/block/OrganicCompostBlock.java:44` `src/main/java/vectorwing/farmersdelight/common/block/RichSoilBlock.java:43` `src/main/java/vectorwing/farmersdelight/common/block/RichSoilBlock.java:91`

## 稻、番茄藤和菌落如何收成？

稻基部需满足支撑和满量水体检查，成熟后还需上方可用空间才能长出稻穗。番茄成熟后可用空手收果，成熟度归零并继续生长。含绳的番茄可转为攀绳株，向上扩展受绳标签开关与三段高度限制。菌落用剪刀每次收一级，用刀一次收完并归零。扩展时将成长阶段、收获掉落和破坏后邻接更新一起验证。`src/main/java/vectorwing/farmersdelight/common/block/RiceBlock.java:62` `src/main/java/vectorwing/farmersdelight/common/block/TomatoBlock.java:62` `src/main/java/vectorwing/farmersdelight/common/block/TomatoVineBlock.java:24` `src/main/java/vectorwing/farmersdelight/common/block/MushroomColonyBlock.java:68`

## 案板怎样备料，发射器能代劳吗？

用主手把材料放上案板，再持对应工具处理，空主手可取回。方块实体先匹配材料和工具，命中后每次消耗一件、扣一点工具耐久，按配方概率和时运从板侧抛出产物。雕刻式摆放的工具不会被加工。配方的 `ingredients` 收一个条目，`result` 最多四项，可选 `sound`。工具可按物品、标签或能力匹配。已包裹的发射器行为对准有料案板时也会尝试加工，失败回到原行为。新增出料规则从数据包入手，再测手工和发射器是否一致。`src/main/java/vectorwing/farmersdelight/common/block/CuttingBoardBlock.java:65` `src/main/java/vectorwing/farmersdelight/common/block/entity/CuttingBoardBlockEntity.java:92` `src/main/java/vectorwing/farmersdelight/common/crafting/CuttingBoardRecipe.java:162` `src/main/java/vectorwing/farmersdelight/common/block/entity/dispenser/CuttingBoardDispenseBehavior.java:36`

## 刀除了切菜还能做什么？

持刀击杀特定生物时，战利品规则可增加羽毛、皮革或火腿等产物。用刀交互可切原版蛋糕和雕南瓜。带 `STRAW_HARVESTERS` 标签的工具破坏草、沙生灌木、成熟稻穗或成熟小麦时可额外掉落稻草，概率随方块而异。背刺由伤害事件检查攻击源是否在目标背后，方向点积阈值为 −0.5，再应用附魔效果。给新刀接入时检查刀具标签、工具能力及附魔支持，给新生物接入时从战利品条件入手，分别验证普通击杀和刀具击杀。`src/main/java/vectorwing/farmersdelight/common/item/KnifeItem.java:107` `src/main/java/vectorwing/farmersdelight/common/item/KnifeItem.java:152` `src/main/java/vectorwing/farmersdelight/common/item/enchantment/BackstabbingEnchantment.java:25` `src/main/java/vectorwing/farmersdelight/data/LootModifiers.java:67` `src/main/java/vectorwing/farmersdelight/data/LootModifiers.java:91` `src/main/java/vectorwing/farmersdelight/data/LootModifiers.java:164`

## 烹饪锅何时开煮，为什么会停？

把锅放在热源上，右键打开菜单，将食材放入六个输入格。`cooking` 配方对非空格做无序匹配，数量也须一致。支持 `result`、`container`、`cookingtime`、`experience` 和食谱分类等字段。服务端方块实体检查下方热源与 `LIT`，允许间接受热时可隔一层导热块。失热、无匹配或锅内成品无法继续堆叠时，进度每刻衰减两点。熟成后逐格消耗一件并处理返还物。添加菜谱时先用共用标签，再测试换料和断热。`src/main/java/vectorwing/farmersdelight/common/crafting/CookingPotRecipe.java:100` `src/main/java/vectorwing/farmersdelight/common/crafting/CookingPotRecipe.java:165` `src/main/java/vectorwing/farmersdelight/common/block/entity/HeatableBlockEntity.java:19` `src/main/java/vectorwing/farmersdelight/common/block/entity/CookingPotBlockEntity.java:209`

## 怎样盛菜、搬锅和接漏斗？

无需容器的菜会转到输出格。需容器的菜可从菜单容器格批量盛出，也可持匹配容器点锅取一份。成品和盛装容器可保存到锅物品的数据组件，带菜的锅加对应容器还可在合成格单份盛出。自动化包装器让顶面操作原料格，其他面插入容器或抽取成品。增加容器型菜品时同时检查取餐、锅物品往返及满输出格。`src/main/java/vectorwing/farmersdelight/common/block/entity/CookingPotBlockEntity.java:412` `src/main/java/vectorwing/farmersdelight/common/block/entity/CookingPotBlockEntity.java:502` `src/main/java/vectorwing/farmersdelight/common/crafting/FoodServingRecipe.java:22` `src/main/java/vectorwing/farmersdelight/common/block/entity/inventory/CookingPotItemHandler.java:41`

## 炉灶与煎锅有哪些用法？

点燃炉灶，将可用营火配方加工的食物放到炉面，各格由方块实体计时，完成后弹出。熄火后冷却进度，铲可用于灭火。煎锅可摆在热源上，用方块实体加工，也可一手持锅、另一手持食材，靠近带热源标签的方块后长按使用。手持入口另允许玩家身上着火，入锅前会拒绝水下操作。提前松手返还材料，完成后将熟食放入背包，满则掉落。扩展单料菜时先验证营火配方，再测手持与摆放两条入口。`src/main/java/vectorwing/farmersdelight/common/block/AbstractStoveBlock.java:67` `src/main/java/vectorwing/farmersdelight/common/block/entity/AbstractStoveBlockEntity.java:95` `src/main/java/vectorwing/farmersdelight/common/block/entity/SkilletBlockEntity.java:51` `src/main/java/vectorwing/farmersdelight/common/item/SkilletItem.java:128`

## 面团、大餐和派怎样取用？

工作台面团有专用配方，检查小麦及水桶标签，并把匹配水容器的副本留在合成格。可摆放的大餐用方块状态记录余份，取餐时检查容器，最后一份是否留下底盘由该餐配置决定。派用空手吃一口需满足进食条件，持刀切片会抛出物品，两条路径共同更新 `BITES`。新增桌面菜时同步制作逐份模型、比较器输出和破坏掉落，检查最后一份。`src/main/java/vectorwing/farmersdelight/common/crafting/DoughRecipe.java:23` `src/main/java/vectorwing/farmersdelight/common/block/FeastBlock.java:103` `src/main/java/vectorwing/farmersdelight/common/block/PieBlock.java:122` `src/main/java/vectorwing/farmersdelight/common/loot/modifier/PastrySlicingModifier.java:48`

## 饮品、食物效果与喂养怎样结算？

食饮完成后结算营养、统计及容器余物。舒适在剩余时长能被 80 整除时尝试回复 1 点生命，有再生效果或玩家仍有饱和度时跳过。滋养每刻清零玩家消耗度，保留自然回血且正在消耗饱和度的情况。狗粮、马饲料对标签接受且满足驯服等条件的活体回满血并给效果。新增食物先确定余容器策略，新增喂养对象时测试驯服前后和饲料扣减。`src/main/java/vectorwing/farmersdelight/common/item/ConsumableItem.java:49` `src/main/java/vectorwing/farmersdelight/common/effect/ComfortEffect.java:24` `src/main/java/vectorwing/farmersdelight/common/effect/NourishmentEffect.java:21` `src/main/java/vectorwing/farmersdelight/common/item/DogFoodItem.java:53` `src/main/java/vectorwing/farmersdelight/common/item/HorseFeedItem.java:53`

## 篮子、橱柜和板条箱分别适合什么？

篮子可打开存放物品，也会从开口方向的范围拾取掉落实体。服务端在启用、未冷却、有空位时尝试收取，完整收取成功后进入 8 刻冷却，部分插入会更新地面余量。橱柜由方块实体保存库存、管理开门人数与音效。板条箱及稻捆适合压缩散装作物，用配方转换。扩展收集器时检查红石禁用、比较器、部分收取和破坏掉落。`src/main/java/vectorwing/farmersdelight/common/block/entity/BasketBlockEntity.java:124` `src/main/java/vectorwing/farmersdelight/common/block/entity/Basket.java:111` `src/main/java/vectorwing/farmersdelight/common/block/entity/CabinetBlockEntity.java:39` `src/main/java/vectorwing/farmersdelight/common/registry/ModBlocks.java:65`

## 绳索、缓冲网与厨房装饰怎么用？

向已有绳段继续放置可向下延伸。允许卷绳时，潜行空手可拆回最底端一节，背包无空位时生存模式无法回收。常规空手还可沿绳向上查找钟。缓冲网会免除落地伤害并反弹，实体抑制弹跳时走原版落地流程。帆布告示牌在客户端按背景染色渲染并绘制双面文字。榻榻米、帆布地毯与绳栏各有方块注册，扩展装饰时应检查方块状态、朝向模型和连接规则。`src/main/java/vectorwing/farmersdelight/common/item/RopeItem.java:23` `src/main/java/vectorwing/farmersdelight/common/block/RopeBlock.java:65` `src/main/java/vectorwing/farmersdelight/common/block/SafetyNetBlock.java:68` `src/main/java/vectorwing/farmersdelight/client/renderer/CanvasSignRenderer.java:50` `src/main/java/vectorwing/farmersdelight/common/registry/ModBlocks.java:89`

## 腐烂番茄命中后会发生什么？

右键投掷，服务端生成投射物。命中实体发送零点投射伤害，碰撞后服务端广播碎裂事件并移除实体，客户端按事件生成粒子。扩展时可分别验证命中实体、命中方块和旁观客户端收到反馈，也应把零伤害与命中事件分开断言。`src/main/java/vectorwing/farmersdelight/common/item/RottenTomatoItem.java:27` `src/main/java/vectorwing/farmersdelight/common/entity/RottenTomatoEntity.java:44` `src/main/java/vectorwing/farmersdelight/common/entity/RottenTomatoEntity.java:59`

## 方块贴图、模型与烹饪动画怎样配合？

案板贴图 16×16，非透明像素中金褐 `#B99248`、`#C89B52` 最常见。四个一单位高的长方体在侧边留出握孔，主板从 `[1,0,1]` 到 `[12,1,15]`，顶面 UV 为 `[1,1,12,15]`。炉灶 `lit` 切换模型，点燃正面使用 16×96 六帧图，主色暖棕 `#7C4536`，每帧 3 刻且无插值。顶面使用 16×64 四帧图，主色深灰 `#3F3E42`，每帧 8 刻且插值。手持煎锅使用时的攻击键会发包，服务端写翻面时间戳，客户端在非 GUI 显示用 12 刻归一时间驱动食材抛起、转面与持锅手势。制作变体时可沿用状态切换与 UV 分工，验证非发光状态以及客户端切视角。`src/main/resources/assets/farmersdelight/models/block/cutting_board.json:11` `src/generated/resources/assets/farmersdelight/blockstates/stove.json:7` `src/main/resources/assets/farmersdelight/textures/block/stove_front_on.png.mcmeta:2` `src/main/resources/assets/farmersdelight/textures/block/stove_top_on.png.mcmeta:2` `src/main/java/vectorwing/farmersdelight/client/event/KeybindEvents.java:23` `src/main/java/vectorwing/farmersdelight/common/network/ModNetworking.java:35` `src/main/java/vectorwing/farmersdelight/client/renderer/SkilletItemRenderer.java:48`

## 注册、生成数据和旧存档怎样连起来？

模组构造器在事件总线上注册方块、物品、组件、方块实体、配方、菜单、进度、粒子与世界生成等，并在客户端挂接界面相关初始化。创造栏遍历 `ModItems.CREATIVE_TAB_ITEMS`。数据生成分别写服务端标签、配方、掉落和数据映射，以及客户端模型与音效。旧 `basket` 有物品与方块别名，旧锅的 `BlockEntityTag` 有组件化迁移。增加新物品或更名时同时检查创造栏可见性、缺失资源与旧存档读回。`src/main/java/vectorwing/farmersdelight/FarmersDelight.java:26` `src/main/java/vectorwing/farmersdelight/common/registry/ModCreativeTabs.java:16` `src/main/java/vectorwing/farmersdelight/data/DataGenerators.java:42` `src/main/java/vectorwing/farmersdelight/common/registry/RegistryAliases.java:7` `src/main/java/vectorwing/farmersdelight/common/mixin/datafix/ItemStackComponentizationFixMixin.java:18`

## 附属兼容及原创玩法如何验证？

JEI 展示烹饪、切割、堆肥，还可向锅菜单传入六格原料，EMI 有独立工作站与配方处理器，CraftTweaker 有锅与案板的管理入口。新菜优先走配方、标签和掉落。原创测试可以设计「卷心菜叶包饭」加工线，逐次核对案板的多产物、断热后锅进度、错碗不出菜、装锅搬迁保留余份，以及篮子接取溢出食物时总量守恒。查看器中的显示、配方同步与服务端的真实消耗分别验证。资产复用前核对许可与目标归档。`src/main/java/vectorwing/farmersdelight/integration/jei/JEIPlugin.java:44` `src/main/java/vectorwing/farmersdelight/integration/jei/JEIPlugin.java:86` `src/main/java/vectorwing/farmersdelight/integration/emi/handler/CookingPotEmiRecipeHandler.java:1` `src/main/java/vectorwing/farmersdelight/integration/crafttweaker/managers/CookingPotRecipeManager.java:1` `LICENSE:1`

## Fabric 1.21.1 和 26.4 能套用哪些说明？

Fabric 1.21.1 Refabricated 的 `heads/fabric/1.21.1-3.0.0` 提交 `50c7eefaf2f73150d43ac582fa7b5423ba5a8f15` 声明 1.21.1-3.3.6，由 `ModInitializer` 初始化。两份 1.21.1 归档同一菜谱位置展示了卷心菜卷择一原料的不同写法，Fabric 用 `fabric:any`，NeoForge 用 `neoforge:compound`。`gradle.properties:13`（Fabric 1.21.1） `src/main/java/vectorwing/farmersdelight/FarmersDelight.java:28`（Fabric 1.21.1） `src/generated/resources/data/farmersdelight/recipe/cooking/cabbage_rolls.json:10`（两个 1.21.1 归档）

26.4 归档仅核到 Fabric Refabricated 的 `heads/fabric/latest/26.4` 提交 `e3e94d5eabc0465455f50c2790eca292fb367fad`，声明 3.6.31。该菜谱出现 `#` 标签简写，锅配方编解码使用 `ItemStackTemplate`。跨分支移植时以目标归档逐项核对原料、输出、加载入口与联动。以下定位均属 Fabric 26.4。`gradle.properties:5` `gradle.properties:13` `src/generated/resources/data/farmersdelight/recipe/cooking/cabbage_rolls.json:6` `src/main/java/vectorwing/farmersdelight/common/crafting/CookingPotRecipe.java:182`

## 还有哪些内容待核对？

本篇对菜谱、进度、掉落、结构、模型与贴图按机制抽样，未逐个校阅每道菜和所有装饰变体。炉灶和煎锅的动画已从资源和渲染源码核对，其他粒子帧、音频时长、旧版迁移分支及其他附属实机组合仍待验证。Fabric 两个版本只做了版本、入口和选定配方比对。所有章节均为静态核对，游戏内时序和整合包实际兼容仍待测试。`src/main/java/vectorwing/farmersdelight/client/event/ClientSetupEvents.java:93`
