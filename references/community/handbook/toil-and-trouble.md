# Toil and Trouble

概览：用原版炼药锅酿药、浸箭和加工材料。正文以 Minecraft 1.21.1 `heads/1.21.1`、提交 `03b3e7ed731b6808f9917af83f249fe835a5a267` 为准；源码版本 1.6.3，Stonecutter 声明 Fabric 和 NeoForge 两个目标（`gradle.properties:9`、`settings.gradle.kts:25`）。本地索引有 41 个代码文件、61 份配方、25 份模型、1 份方块状态、9 份标签、12 张纹理（含文档图及图标）、2 份动画元数据；代码主要分为方块与方块实体、交互核心、配方、注册、加载器入口、Mixin、渲染与联动。以下为源码静态核读，不等同于实机表现。

## 普通炼药锅怎么开始酿造？

先放原版炼药锅，倒水后拿原料右击；不必另造一口模组锅。Mixin 只在原版 `useItemOn` 返回默认交互 PASS 时接管，原版已经处理的操作优先。接管后空锅、水锅和熔岩锅可换为模组锅，水锅保留原来的层数，熔岩按三剂初始化；粉雪锅不在这个转换分支。新附属不宜直接覆盖全部原版锅交互，应先验证原版桶操作仍然优先。入口见 `src/main/java/cc/cassian/cauldrons/mixin/AbstractCauldronBlockMixin.java:21`，状态转换见 `src/main/java/cc/cassian/cauldrons/core/CauldronModEvents.java:48`。

## 抛料、取料和自动化有什么限制？

把材料抛入空锅或水锅，服务端检测到物品实体年龄超过 10 tick 才尝试换锅并投料，且该原版转换可在配置中关闭；已经转换的模组锅仍有自己的物品进入逻辑。普通材料一次收一件，连续堆叠可逐 tick 投入；清单最多九项，空手右击先取最早的一项。返回物优先填空手，其次交给玩家物品栏；没有玩家则默认向上抛出。虽实现 `WorldlyContainer`，但 `getSlotsForFace` 返回全零数组，不应视为九个正确映射的漏斗槽；做自动化建议从实体投料入手，测试返还容器是否重新入锅。见 `src/main/java/cc/cassian/cauldrons/mixin/BlockBehaviourMixin.java:30`、`src/main/java/cc/cassian/cauldrons/mixin/LayeredCauldronBlockMixin.java:41`、`src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java:379`、`src/main/java/cc/cassian/cauldrons/core/CauldronModEvents.java:146`。

## 什么时候开锅，什么算热源？

默认等待时间 3 秒，默认不全局强制加热，但单条配方可以要求加热。方块实体每 tick 查锅正下方 `heats_cauldrons` 方块标签，默认接受火、灵魂火、岩浆块、两种营火及可选的 Farmer’s Delight 热源标签；没检查营火的点燃属性。热锅阈值乘 `heatAmplification`（默认 1），实际比较为进度严格大于阈值；未匹配时重置进度而不清空材料，之后可再尝试。扩展热源应加标签；若要做点燃检测，应另测熄火、断热和恢复。见 `src/main/resources/data/toil_and_trouble/tags/block/heats_cauldrons.json:2`、`src/main/java/cc/cassian/cauldrons/config/ModConfig.java:16` 和 `src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java:344`。

## 药剂按什么顺序匹配，怎么做喷溅和滞留药？

材料入锅并等到计时结束，依次查专用 `brewing`、专用 `alchemy`，然后才在只剩一项材料时走喷溅/滞留标签，最后按配置调用当前世界 `potionBrewing()`。喷溅与滞留分别改锅实体的互斥标志；装瓶才形成对应药水。专用 `brewing` 只检查第一项和锅液，并不要求恰好一项，命中会清除原投料，因此不要把无关材料一起投入；新增配方应测试与原版后备、其他数据包重叠时的行为。见 `src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java:173` 和 `src/main/java/cc/cassian/cauldrons/recipe/BrewingRecipe.java:40`。

## 怎样倒药、装瓶和批量浸箭？

即时 `inserting` 配方先于硬编码分支，按物品及组件、当前锅液匹配，成功时按 `amount` 增减剂量，只接受 0～3。无命中时，持瓶可从药剂锅装瓶：恰好两空瓶且锅中两剂时一次装两瓶，有至少三空瓶且三剂时装三瓶，其他满足条件的情况默认一瓶。普通箭从 16 支和一剂起，可达 32 支/两剂、恰好 64 支/三剂；该分支只检数量和液位，不检是否为药液。其他带药剂组件的物品可在容量允许时回倒，同种基础药水增加一剂，不同种类可清空锅而非混合。自定义容器用独立即时配方，并验证创意模式：即时配方跳过扣料，硬编码浸箭、取瓶直接改手持数量。见 `src/main/java/cc/cassian/cauldrons/core/CauldronModEvents.java:77`、`src/main/java/cc/cassian/cauldrons/core/CauldronModEvents.java:100`、`src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java:132`。

## 炼金怎样产出物品或把锅变成方块？

水里放泥土是内置示例，命中后用物品结果替换锅中清单，随后走排空；不要假定产物一定能留在同一锅里再取，零剂路径还会换回原版空锅，值得专测。`alchemy` 用无序材料集合匹配，同时要求非空项目数等于配方需求数；旧 `dipping` 为类型与序列化别名。`place_as_block` 分支可解析注册方块或方块物品（后者可带方块状态组件）；`copy_components` 存在于 `assemble`，但锅实体调用的是 `getResultItem()`，不能仅凭字段就承诺实战复制。见 `src/main/resources/data/toil_and_trouble/recipe/alchemy/mud.json:2`、`src/main/java/cc/cassian/cauldrons/recipe/AlchemyRecipe.java:44`、`src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java:182`。

## 蜂蜜、奶和黏液怎么用？

牛奶桶给空锅灌满；蜂蜜可用瓶填装或加热融化蜜脾；黏液球要求热源，从空锅融出一剂，也有往已有黏液液体中续量的配方。生物进入模组锅时，水熄火，获准交互才消耗液位；熔岩伤害独立于药效开关。启用 `cauldronsApplyEffects` 后，能受药效的生物在奶中清除效果，在黏液中获得渗浆或 Slime Time 效果，其他药液逐次施加一 tick 的对应效果，保留等级。新液体不等于新浸泡行为：可先用 `custom_effects` 表达，再测免疫目标和离锅持续时间。见 `src/main/resources/data/toil_and_trouble/recipe/filling/fill_empty_with_milk_bucket.json:15`、`src/main/resources/data/toil_and_trouble/recipe/filling/slime_ball_melt.json:9`、`src/main/java/cc/cassian/cauldrons/blocks/BrewingCauldronBlock.java:114`。

## 剂量、药效、存档和红石各由谁负责？

比较器读取方块状态的 0～3 剂，克隆取原版锅；`contents` 枚举只负责粗分类，具体药液 ID、原版药水、颜色、附加效果、配方增量与名称属于 `CauldronContents`，由锅方块实体保存。NBT 保存材料、进度、药液和喷溅/滞留及粒子状态，更新包使用同一份序列化数据；两处关键解码直接取结果，扩展存档时应测缺键和坏数据。雨雪分支空锅转原版水/粉雪锅，已有液体时名为 `raiseFillLevel` 的方法实际减一，不能承诺雨中补剂。见 `src/main/java/cc/cassian/cauldrons/core/CauldronContents.java:23`、`src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java:73`、`src/main/java/cc/cassian/cauldrons/blocks/BrewingCauldronBlock.java:161`、`src/main/java/cc/cassian/cauldrons/blocks/BrewingCauldronBlock.java:208`。

## 锅中物品、液面和冒泡是怎么画的？

液面依 `contents`、剂数及 `brewing` 选模型，例：一剂工作态引用原版 `template_cauldron_level1`，锅底、侧、内衬及锅沿沿用原版贴图；本模组模型不另写元素或 UV，精确几何和 UV 应查 1.21.1 原版父模板，代码液面高度三档为 9、12、15/16。旋水和牛奶 PNG 均为 16×512，按 32 张 16×16 帧解释；旋水常见灰 `#B5B5B5`、`#A9A9A9`，可再由锅实体着色，默认每帧 1 tick；奶以 `#E8E8E8`、`#E9E9E9` 为主，每帧 2 tick。物品渲染器把第一件平放中央，其余沿四向分两层固定绘制，并无骨骼动画；成功分支设 20 tick 冒泡计时，优先专用粒子、其次药效粒子、否则交替气泡和破泡，音效借原版酿造台。做材质扩展先保留父模板 UV，核对三种高度和渲染色。见 `src/main/resources/assets/toil_and_trouble/models/block/active_cauldron_level1.json:2`、`src/main/resources/assets/toil_and_trouble/textures/block/milk_still.png.mcmeta:3`、`src/main/java/cc/cassian/cauldrons/client/renderer/CauldronRenderer.java:42`、`src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java:315`。

## 数据包、信息面板和其他模组怎样接入？

纯工艺先用 `data/<命名空间>/recipe/` 的 `brewing`、`alchemy` 或 `inserting`，主分支分别注册类型、JSON Codec 和网络 Codec；插入材料精确比物品组件，不是标签原料，`add_potion_components` 有编解码但当前交互没消费该字段。EMI/JEI 注册酿造、炼金两类，以原版锅为工作站，不代表所有即时交互或后备配方都可浏览；Jade 与 WTHIT 的信息体复用客户端提示，药液显示剂数及名称，按 Shift 展开效果。Chorus Honey 有双加载器条件配方，热蜂蜜加紫颂果可制带漂浮效果的紫颂蜜；Farmer’s Delight 有奶瓶条件配方。可选联动应同时验证“没装”和“装了”，特别要核对相同桶＋奶液的两条即时配方。仓库给出 Maven 坐标范例，但示例版本不是本文版本。见 `src/main/java/cc/cassian/cauldrons/core/CauldronModRecipes.java:15`、`src/main/java/cc/cassian/cauldrons/client/CauldronModClient.java:23`、`src/main/resources/data/toil_and_trouble/recipe/chorus_honey.json:19`、`docs/depending-on-toil-and-trouble.mdx:20`。

## 哪些加载器和版本可以对照？

主分支 Fabric 初始化依次触发方块、物品、锅实体、声音、配方注册；NeoForge 源码用分支预处理，在 `RegisterEvent` 按注册表触发。目录的 1.21.1 Fabric 发布是 1.6.3，NeoForge 发布则是 1.4.3；后者另有 `tags/v1.4.3` / `208c9b7fb6fff92ccf79592a3b07fc80c7fbfea0`，虽同样声明 1.21.1 双加载器，却还构建 1.21.8/1.21.10，不能用主分支功能代替老发行包。另一个条目把 Fabric `1.6.4+26.4-rc-1-fabric` 配到 `heads/26.1` / `bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe`；其归档 `settings.gradle.kts:25` 只声明 26.1/26.2/26.3，故隔离为版本冲突线索，不能当 26.4 源码或依赖合同。主样本入口见 `src/main/java/cc/cassian/cauldrons/fabric/CauldronModFabric.java:15`、`src/main/java/cc/cassian/cauldrons/neoforge/CauldronModNeoForge.java:26`。

## 可以怎样设计一条原创工艺并验证？

建议制作一条仅加热才成立的“夜航墨”配方，用荧光墨囊把水转成具有新颜色与短暂效果的液体，再用 `inserting` 规定专用瓶按剂取出；这是设计建议，不是现有玩法。以 `src/main/java/cc/cassian/cauldrons/recipe/BrewingRecipe.java:122` 和 `src/main/java/cc/cassian/cauldrons/recipe/InsertingRecipe.java:94` 为字段依据，优先测试冷锅失败、热锅成品、0/1/3 剂、混投顺序、普通玻璃瓶不能误取、两次抛料和返瓶不自循环；再对比保存重载前后、同步客户端着色与双加载器的数据包重载结果。若新 ID 回退到通用药液模型且查看器不显示专用图标，应分开解决表现层，而非把模型或预览当作配方成功的凭证。

未读或未验证：未逐条审查全部配方、语言和全部模型变体，未展开原版父模型逐面 UV，未核实发布 JAR 与归档逐文件对应、26.4 RC 的确切源码或任一加载器的实机表现；漏斗、降水及炼金排空只记录了静态边界。
