# Mutant Monsters（突变怪物）

本页对应 Minecraft Java 1.21.1 的 `heads/1.21.1`，提交 `15e00d5b8cacfffeafc484a28743897ba03cec13`。清单列出 Fabric 与 NeoForge 的 `v21.1.1-1.21.1` 发行，源码包含两套入口，Forge 子项目在设置中注释。清单没有本项目的 26.4 记录。索引收录 131 个代码条目、31 个模型、46 张贴图、12 条配方类资源及 26 项标签。`world` 放实体、物品、方块及战斗逻辑，`handler` 接世界事件，`data` 生成数据，`client` 管理模型、特效和界面。以下引文均为归档内相对路径，结论来自静态核对。`settings.gradle:11` `gradle.properties:11`

## 模组入口和玩家物品在哪里注册？

Fabric 的 `onInitialize` 与 NeoForge 的模组构造器都进入 Puzzles Lib 的 `ModConstructor`。公共构造触发注册表，并挂接酿造、交互、受伤、生成、掉落和玩家 tick。创造栏以末影之手为图标，把武器、骨件、护甲、刷怪蛋和药水归到同一页。新增生物时一起检查类型、属性、刷怪条件及客户端渲染绑定，注册表里有 ID 只是其中一步。`Fabric/src/main/java/fuzs/mutantmonsters/fabric/MutantMonstersFabric.java:11` `NeoForge/src/main/java/fuzs/mutantmonsters/neoforge/MutantMonstersNeoForge.java:27` `Common/src/main/java/fuzs/mutantmonsters/MutantMonsters.java:71` `Common/src/main/java/fuzs/mutantmonsters/MutantMonsters.java:160`

## 如何酿造突变药剂，哪些目标会变身？

浓稠药水配末影之手、巨人之锤、苦力怕碎片或突变骷髅头骨中的任意一种可酿出化学 X。效果命中合格生物时服务端生成骷髅灵，追到目标后附着倒计时。目标为成年且配置中有对应变体时，掷出 75% 概率的成功分支后尝试转换实体。转换成功会要求实体持久化并清理新体型占位的可破坏方块。未通过概率或变体条件时产生不破坏地形的爆炸。Boss、配置中的突变结果、小苦力怕和末影分身不进入附着流程。可在服务端配置增加实体映射，重载会警告并忽略无法解析的结果 ID，新变体还应验证类型及大体型占位。`Common/src/main/java/fuzs/mutantmonsters/MutantMonsters.java:90` `Common/src/main/java/fuzs/mutantmonsters/world/effect/ChemicalXMobEffect.java:23` `Common/src/main/java/fuzs/mutantmonsters/world/entity/SkullSpirit.java:99` `Common/src/main/java/fuzs/mutantmonsters/config/ServerConfig.java:28`

## 如何控制野外遭遇与临时实体数量？

野外的突变苦力怕、末影人、骷髅及僵尸分别借各自原版种类的生物群系生成条目，默认权重乘数为 `0.05`，正权重计算后至少为 1，每组 1 只。禁刷群系标签、权重设 0、缺少原版条目均形成边界。服务端生成回调另数当前世界已加载实例，骨件和末影灵魂碎片各限 128，幼体蛋限 32。猫科生物加载时会回避突变苦力怕，村民和流浪商人回避突变僵尸。扩展数据包时先测有无原版条目的群系，再单独测临时实体的上限。`Common/src/main/java/fuzs/mutantmonsters/handler/BiomeModificationsHandler.java:24` `Common/src/main/java/fuzs/mutantmonsters/config/CommonConfig.java:9` `Common/src/main/java/fuzs/mutantmonsters/handler/SpawningPreventionHandler.java:21` `Common/src/main/java/fuzs/mutantmonsters/handler/EntityEventsHandler.java:37`

## 突变苦力怕如何蓄能、扑击和死亡爆炸？

目标进入战斗后，AI 可选跳扑、蓄能或生成小苦力怕。跳扑落地由服务端引爆，普通半径 4，带电为 6。蓄能可被命中次数打断，蓄满 100 tick 的治疗分支恢复 30 点生命，另有引雷分支。死亡倒计时把附近实体往内拉，满 100 tick 后才以威力 8 或 12 爆炸结算。攻击提示取充能闪烁、跳跃叠色与死亡放大，可据此给新招式安排独立的可读预警。`Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantCreeper.java:220` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantCreeper.java:293` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantCreeper.java:413` `Common/src/main/java/fuzs/mutantmonsters/client/renderer/entity/MutantCreeperRenderer.java:29`

## 怎样孵蛋、养小苦力怕并操作追踪器？

打开生物掉落且击杀记账保留到死亡结算时，突变苦力怕会生成绑定玩家 UUID 的蛋。可右键把蛋顶在头上携带。蛋计时到零后要等所有者在线且距蛋小于 64 格才孵化，带电状态会继承，驯养钩子可以取消认主。主人喂火药回血或提高生命上限，TNT 用于成长与提高爆炸半径。追踪器用碎片和铁锭合成，可改名，切换破坏方块、显示名称及上肩。宠物保存自身选项，客户端界面发包请求修改。扩展界面时应在服务端校验发件人的所有权和交互条件。`Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantCreeper.java:318` `Common/src/main/java/fuzs/mutantmonsters/world/entity/CreeperMinionEgg.java:109` `Common/src/main/java/fuzs/mutantmonsters/world/entity/CreeperMinionEgg.java:169` `Common/src/main/java/fuzs/mutantmonsters/world/entity/CreeperMinion.java:295` `Common/src/main/java/fuzs/mutantmonsters/world/entity/CreeperMinion.java:505` `Common/src/main/java/fuzs/mutantmonsters/client/gui/screens/CreeperMinionTrackerScreen.java:118` `Common/src/main/java/fuzs/mutantmonsters/data/ModRecipeProvider.java:18`

## 爆炸过滤、盾牌与碎片如何交互？

突变爆炸经过自定义伤害计算器及引爆事件过滤，突变苦力怕被排除，骷髅灵爆炸还按目标是否附着和受药资格筛选。盾牌挡住突变苦力怕爆炸时，扑击分支禁盾，其他分支额外磨损盾牌，随后有半伤尝试。充电苦力怕或幼体的爆炸击杀可追加受害生物对应的头颅。碎片近战回充，有概率使非创造玩家中毒，右键耗充产生爆炸，放空时回退到普通使用。新爆炸应分别验证命中对象、盾牌结算及能否破坏地形。`Common/src/main/java/fuzs/mutantmonsters/world/level/MutatedExplosionHelper.java:22` `Common/src/main/java/fuzs/mutantmonsters/handler/EntityEventsHandler.java:98` `Common/src/main/java/fuzs/mutantmonsters/world/item/CreeperShardItem.java:51`

## 突变末影人何时投掷、尖啸和分身？

战斗有凝视、近战、拾方块投掷、传送、传送砸击、尖啸和分身。空闲战斗时才调用举块逻辑，实体维护手臂、所持方块与传送位置。尖啸在动画第 40 tick 结算范围效果，结束后写入 600 tick 冷却。分身目标维护克隆列表，移除死亡或异维度的分身，招式结束清理剩余分身并把仇恨转回本体。想增加招式时可沿用「Goal 持目标、实体持计时、渲染读状态」的分工，并验证目标在招式中途离开。`Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantEnderman.java:137` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantEnderman.java:443` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantEnderman.java:1245` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantEnderman.java:1360`

## 如何收集末影灵魂并给末影之手充能？

突变末影人的延时死亡会释放灵魂碎片。右键碎片驯服并让它跟随，未驯服的碎片会倒计时爆炸。只有属于自己的碎片能在投掷物品事件中被吸收，扫描范围是玩家包围盒向外扩 8 格。扔出末影之眼可转成末影之手，扔出受损的末影之手可维修，每枚计 60 耐久。设计同类奖励时可单独测试不同玩家归属、倒计时和存档重进后的跟随。`Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantEnderman.java:853` `Common/src/main/java/fuzs/mutantmonsters/world/entity/EndersoulFragment.java:102` `Common/src/main/java/fuzs/mutantmonsters/handler/PlayerEventsHandler.java:101`

## 末影之手与可投掷方块怎样共用规则？

末影之手普通右键尝试举起方块，会检查黑名单及交互权限。潜行使用按服务端配置射线搜索，默认最远 256 格，未命中方块时提示失败，成功后扣 4 耐久并冷却 200 tick。`ThrowableBlock` 保存原方块状态和持有者信息，也承接突变末影人与雪傀儡的投掷。撞击后的落块和掉落受玩家建造权限、生物破坏与实体掉落规则约束。自定义保护块宜先通过对应免拾取标签处理，并验证摔落物不会绕过保护。`Common/src/main/java/fuzs/mutantmonsters/world/item/EndersoulHandItem.java:59` `Common/src/main/java/fuzs/mutantmonsters/config/ServerConfig.java:19` `Common/src/main/java/fuzs/mutantmonsters/world/entity/projectile/ThrowableBlock.java:267` `Common/src/main/java/fuzs/mutantmonsters/data/tags/ModBlockTagProvider.java:19`

## 骷髅的弩箭、收肋与碎骨怎样结算？

突变骷髅在近战横扫、收肋夹击、单发和跃起齐射之间切换。单发到第 26 tick 且目标存活才创建 `MutantArrow`，可附毒、饥饿或缓慢，齐射在第 24–27 tick 分段安排。死亡用碎裂伤害与散落的骨件实体表达，靠近右键骨件时由服务端按部位战利品表出物，再移除骨件。关闭实体掉落时不会产物。新增骨件要对齐部位索引、渲染和战利品键。`Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantSkeleton.java:161` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantSkeleton.java:273` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantSkeleton.java:365` `Common/src/main/java/fuzs/mutantmonsters/world/entity/MutantSkeletonBodyPart.java:143`

## 骨甲和可摆放头骨保留哪些能力？

骨件合成肋笼、臂件和各部位护甲。穿胸甲会加快弓的拉弦，戴突变骷髅头时给无多重射击的弓临时套用该附魔。靴子和护腿分别刷新跳跃提升和速度。头骨既可装备也可摆放，方块实体在物品和方块之间传递自定义名称、耐久、附魔及修理费。扩展时可用摆放后拆回、再用铁砧的方法核对组件往返。`Common/src/main/java/fuzs/mutantmonsters/data/ModRecipeProvider.java:24` `Common/src/main/java/fuzs/mutantmonsters/handler/PlayerEventsHandler.java:33` `Common/src/main/java/fuzs/mutantmonsters/world/item/SkeletonArmorItem.java:22` `Common/src/main/java/fuzs/mutantmonsters/world/level/block/entity/SkullWithItemComponentsBlockEntity.java:72`

## 如何打断突变僵尸的复活？

突变僵尸的投摔会抛起目标后追击，咆哮在第 10 tick 产生近身冲击，随后周期性寻找可召唤僵尸的地面。它初始有 3 次额外生命，每次倒地等 140 tick 以四分之一生命站起。可在尸体未着火且不在水中或雨中时用打火石或火焰弹点燃，清空额外生命。实体保存剩余次数，最终死亡才走掉落，战利品表包含巨人之锤。调整复活机制时应覆盖点燃、雨天、倒地存取及掉落只结算一次。`Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantZombie.java:129` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantZombie.java:224` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantZombie.java:454` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantZombie.java:760` `Common/src/main/java/fuzs/mutantmonsters/data/loot/ModEntityTypeLootProvider.java:40`

## 巨人之锤和僵尸砸地如何传播地震波？

锤子右键朝上的面，按玩家朝向生成地震波，设 25 tick 冷却并扣耐久。僵尸第 8 tick 定向、第 12 tick 建波。双方共享地面采样与方块效果，怪物用自己的波列表，玩家用实体附件队列，每 tick 消费波段。影响地形受条件及游戏规则约束，流体专走客户端粒子包。扩展波形可独立验证台阶、悬空、流体和无破坏配置，另核对每段伤害是否符合预期。`Common/src/main/java/fuzs/mutantmonsters/world/item/HulkHammerItem.java:66` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantZombie.java:832` `Common/src/main/java/fuzs/mutantmonsters/world/level/SeismicWave.java:109` `Common/src/main/java/fuzs/mutantmonsters/init/ModRegistry.java:89` `Common/src/main/java/fuzs/mutantmonsters/handler/PlayerEventsHandler.java:60`

## 突变雪傀儡能认主、剪头和冻地吗？

化学 X 可转换原版雪傀儡。普通右键在手中物品未处理交互且非雪球时可认领，无主者可认领，主人可解除。剪刀去掉南瓜灯并掉落对应物品。傀儡持久化主人和南瓜灯状态，远程攻击有抬手计时并投方块。降雪时可自愈，在地面且维度不炎热、允许生物破坏时才铺雪冻水。扩展护卫时可分别验证队伍敌我、夺主限制及雪与冰的方块规则。`Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantSnowGolem.java:187` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantSnowGolem.java:259` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantSnowGolem.java:357` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantSnowGolem.java:390` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantSnowGolem.java:441`

## 蜘蛛猪如何转化、驯服、织网和骑乘？

先给成年猪喂发酵蛛眼取得 600 tick 厄运，再趁效果仍在用化学 X。野生蜘蛛猪击杀玩家的小苦力怕可认其主人，受驯养事件约束。主人装鞍后可骑乘，用跳跃蓄冲，耗尽时等体力下降。战斗可在合适位置放蜘蛛网，保存网坐标与剩余时间，最多维护 12 个位置。标签内目标被它击杀时尝试转化且原掉落被拦截。扩展感染名单时应同时验证掉落、宠物归属和规则关闭后的织网行为。`Common/src/main/java/fuzs/mutantmonsters/handler/EntityEventsHandler.java:65` `Common/src/main/java/fuzs/mutantmonsters/world/effect/ChemicalXMobEffect.java:48` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/SpiderPig.java:183` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/SpiderPig.java:415` `Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/SpiderPig.java:458`

## 成就、标签和伤害类型怎样衔接？

根成就由击杀突变生物或被其击杀触发，子项覆盖突变药水入背包、转换、宠物驯养和带装备的击杀。穿齐骨甲用弩达成的成就匹配弹射物标签及箭的 `ShotFromCrossbow` NBT。伤害类型分别标记玩家波、僵尸波、碎骨、穿刺和末影灵魂爆炸。扩展成就可优先组合现有原版触发器，验证直接来源和最终归属，再决定是否加新的判定。`Common/src/main/java/fuzs/mutantmonsters/data/ModAdvancementProvider.java:47` `Common/src/main/java/fuzs/mutantmonsters/data/ModAdvancementProvider.java:93` `Common/src/main/java/fuzs/mutantmonsters/init/ModRegistry.java:110`

## 招式状态如何同步，动画何时复位？

服务端设 `AnimatedEntity` 的动作与计时，向附近玩家发动作索引，生成补充数据同时包含索引和当前 tick，供中途开始跟踪的玩家重建姿势。客户端 `Animator` 每次绘制清空变换缓存，基于 tick、部分刻和阶段持续时间做正弦插值，也支持保持姿势。骷髅模型每次 `setupAnim` 先恢复基准姿势，再混合走路、头向及招式。动作表顺序牵涉包解码，扩展时应固定双方索引，并测试中途跟踪与招式结束。`Common/src/main/java/fuzs/mutantmonsters/world/entity/AnimatedEntity.java:27` `Common/src/main/java/fuzs/mutantmonsters/network/S2CAnimationMessage.java:42` `Common/src/main/java/fuzs/mutantmonsters/client/animation/Animator.java:81` `Common/src/main/java/fuzs/mutantmonsters/client/model/MutantSkeletonModel.java:132`

## 模型、UV 与发光叠层如何分工？

归档贴图像素统计中，突变苦力怕为 128×64，主色亮绿 `#8bea6e`、`#39e506`。骷髅 128×128，以骨灰 `#adabad`、`#a5a5a5` 为主。末影人 128×64，底图主色 `#000000`、`#141414`，眼层主色 `#c01ce6`。苦力怕用 Java 盒 UV，盆骨 10×14×8 从 `(0,0)` 展开，头部 10×12×10 用 `(0,22)`，左右腿切片镜像。骨层级为盆骨、身躯、颈、头，前后腿各有分节。末影人渲染器分眼睛、灵魂与持块层，瞬移动作还在目的地绘制副像。做新怪时可先锁定分节与 UV，再分配局部发光及半透明材质。`Common/src/main/java/fuzs/mutantmonsters/client/model/MutantCreeperModel.java:41` `Common/src/main/java/fuzs/mutantmonsters/client/model/MutantSkeletonModel.java:84` `Common/src/main/java/fuzs/mutantmonsters/client/renderer/entity/MutantEndermanRenderer.java:29`

## 双加载器有哪些差异，附属从哪里接入？

两端均依赖 Puzzles Lib，Fabric 另声明 Fabric API 和 Forge Config API Port。NeoForge 入口为僵尸和骷髅加游速属性。驯养、点燃、粒子位置和乘骑姿态走平台抽象，其中 Fabric 点燃钩子为空实现，NeoForge 转交方块钩子。清单未列专用附属。本页建议附属优先经转换配置、群系标签、方块免疫标签和战利品接入，平台钩子两端各验，重点检查专服隔离及驯养被取消时的结果。`gradle.properties:34` `NeoForge/src/main/java/fuzs/mutantmonsters/neoforge/MutantMonstersNeoForge.java:39` `Fabric/src/main/java/fuzs/mutantmonsters/fabric/services/FabricAbstractions.java:20` `NeoForge/src/main/java/fuzs/mutantmonsters/neoforge/services/NeoForgeAbstractions.java:20`

## 可以借鉴哪些机制做新玩法？

原创设想是「偏振骨卫」在发光预警结束后沿地面发波，成功格挡会崩出可回收骨片。可把动画和服务端伤害分别对齐到定向、释放、恢复三个 tick 界点，骨片沿部位战利品表回收。待验证用例包括两名玩家在招式中途进入跟踪、穿盾和举盾的伤害差异、关地形破坏后波仍可读、骨片在实体掉落关闭时没有物品。上游可对照的设计起点是僵尸波的定向与创建、骷髅骨件的拾取判定。`Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantZombie.java:832` `Common/src/main/java/fuzs/mutantmonsters/world/entity/MutantSkeletonBodyPart.java:143`

未逐条阅读各语言翻译、音频和全部护甲贴图、完整模型姿态分支及每项 Mixin 注入，Puzzles Lib 等外部依赖未展开。未核对发行包与提交逐文件一致性，也未运行客户端或专服测试。代码许可在清单标注 `AGPL-3.0-only`，归档构建元数据为 `AGPL-3.0-or-later`，素材及第三方例外仍需独立审查。`gradle.properties:14`
