# Vampirism / 吸血鬼生存

本手册对应 Minecraft **1.21.1 / NeoForge**。清单发行记录为 `1.21-1.10.13`，源码取 `heads/version/1.21/latest` 的 `8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947`，不把分支快照当作发行包逐字复刻。归档的构建基线写 `1.21`，部署列出 `1.21.1, 1.21`（`gradle.properties:7`、`gradle/deploy.gradle:101`）；本地清单没有该项目的 Fabric、独立 Forge 或 26.4 条目，不能据此断言项目从未支持它们。以下为源码与资源的静态核查，未运行上游代码或启动游戏。

## 从哪里查内容注册与配置？

进存档前，模组构造器把注册、网络、迁移和事件分别挂到 NeoForge 的模组总线和游戏总线。索引分出 37 个 `core` 文件、25 个 `network` 文件；资源类别有 822 模型、693 纹理、576 配方条目（包含生成输出，不等于独立玩家内容数）。物品、方块、实体、菜单、技能和世界生成注册集中在 `core`；生存平衡还有独立服务端配置。扩展先定内容 ID、侧别和存档迁移，不把渲染类型放进共用初始化。`src/main/java/de/teamlapen/vampirism/VampirismMod.java:104` `src/main/java/de/teamlapen/vampirism/core/RegistryManager.java:34` `src/main/java/de/teamlapen/vampirism/config/VampirismConfig.java:101`

## 如何感染、入会与退回人类？

中 Sanguinare 后，效果到剩余 2 tick 才由服务端对活着的玩家触发阵营转换；寻路生物走扩展生物转换而不是玩家入会。用大蒜注射器右击医疗椅能加入猎人，已在不兼容阵营不能直接切换；猎人在椅上用感染注射器打开退会菜单，吸血鬼则空手右击教堂祭坛打开退会界面。治愈未完成的感染与退出已加入的阵营不是一回事；可治愈性和感染开关受配置限制。新增入会物品应调用阵营判定，而非直接写玩家等级。`src/main/java/de/teamlapen/vampirism/effects/SanguinareEffect.java:53` `src/main/java/de/teamlapen/vampirism/blocks/MedChairBlock.java:95` `src/main/java/de/teamlapen/vampirism/blocks/AltarCleansingBlock.java:69`

## 吸血如何成为玩家自己的血量？

对准生物或可吸取方块按 V（默认键）发起进食，客户端只送目标，服务端用当前世界查实体或方块，并核对触及距离。生物入口还拒绝未入会、旁观者、蝙蝠状态；咬到猎人生物会中毒，普通有效目标才进入持续吸食，并同步受害者 ID。血量、饱和度和消耗归玩家的 `BloodStats`，不等于方块储罐内流体。拓展猎物时分别测能否咬、能否持续进食和血量结算，不能只看准星提示。`src/main/java/de/teamlapen/vampirism/client/core/ModKeys.java:55` `src/main/java/de/teamlapen/vampirism/server/ServerPayloadHandler.java:187` `src/main/java/de/teamlapen/vampirism/entity/player/vampire/VampirePlayer.java:226` `src/main/java/de/teamlapen/vampirism/entity/player/vampire/BloodStats.java:84`

## 阳光、大蒜与防护怎样叠加？

白天离开遮蔽时，吸血鬼玩家周期判断日晒；日晒累积后，伤害、虚弱、反胃各有门槛，部分可配置，不能用单次亮度采样模拟。防晒信标每 80 tick 处理一次；大蒜则由世界附件按区块维护发射源和强度。日晒规则在数据包同步事件中发给客户端，实际伤害仍相应地由服务端处理。设计护身饰物宜复用阈值或防护判定，并测黄昏、区块边界与装备移除。`src/main/java/de/teamlapen/vampirism/entity/player/vampire/VampirePlayer.java:1295` `src/main/java/de/teamlapen/vampirism/world/LevelGarlic.java:33` `src/main/java/de/teamlapen/vampirism/blockentity/SunscreenBeaconBlockEntity.java:28` `src/main/java/de/teamlapen/vampirism/VampirismMod.java:192`

## 吸血鬼如何完成两类升级仪式？

先按目标等级查升级要求。灵感祭坛看血罐容量，缺血或等级不符不启动，服务端倒数至 1 tick 扣血并提升阵营等级；最后阶段还能回血、回满血食。注魔祭坛检查夜间、柱阵强度和祭品，最长按 450 tick 流程控制，粒子与遮罩只是表现，参与者无效不能当成功结算。祭坛方块实体拥有仪式进度，玩家附件拥有等级；新增仪式先定义扣费时点，并测试断线、死亡及区块重载。`src/main/java/de/teamlapen/vampirism/blockentity/AltarInspirationBlockEntity.java:131` `src/main/java/de/teamlapen/vampirism/blockentity/AltarInfusionBlockEntity.java:85` `src/main/java/de/teamlapen/vampirism/blockentity/AltarInfusionBlockEntity.java:257`

## 猎人何时用工作台，何时找教官？

猎人升级要求按阶段分表：猎人训练台和训练师不是同一个入口。对教官主手普通交互时，先尝试治感染，再按下一等级决定是否打开训练菜单；教官有当前学员、忙时不会再打开。由训练菜单实际验证物品并提交下一等级，教官不保存玩家的阵营等级。扩展等级宜同时补升级门槛、菜单反馈和新一档没有匹配要求的情况。`src/main/java/de/teamlapen/vampirism/entity/player/hunter/HunterLeveling.java:31` `src/main/java/de/teamlapen/vampirism/entity/hunter/HunterTrainerEntity.java:127` `src/main/java/de/teamlapen/vampirism/inventory/HunterTrainerMenu.java:98`

## 技能点、技能树与遗忘如何运作？

玩家打开技能界面点节点；客户端请求技能树或解锁，服务端根据当前阵营树核对节点锁、前置与剩余点数。数据包重载器读树定义；已买技能、解锁树和精炼数据是玩家侧 `SkillHandler` 所有，遗忘效果负责重置技能。不要把一个节点的显示状态当作已获能力；加树时保留稳定的节点 ID，测缺前置和移除技能所用的数据包。`src/main/java/de/teamlapen/vampirism/data/reloadlistener/SkillTreeReloadListener.java:34` `src/main/java/de/teamlapen/vampirism/entity/player/skills/SkillHandler.java:79` `src/main/java/de/teamlapen/vampirism/effects/OblivionEffect.java:39`

## 主动技能、变蝠与视觉如何触发？

默认 R 是动作入口，Alt+1～3 有快捷绑定，N 切换视觉。动作包传动作 ID 与可选目标，服务端动作处理器判定已解锁、权限和冷却，按 tick 更新持续效果，动作计时有独立保存和同步。变蝠有效时不能吸血；血视与夜视是视觉通道，不等同于直接获得任意主动技能。拓展瞬发或持续动作时分清启动、终止、重新载入和目标失效。`src/main/java/de/teamlapen/vampirism/client/core/ModKeys.java:56` `src/main/java/de/teamlapen/vampirism/entity/player/actions/ActionHandler.java:312` `src/main/java/de/teamlapen/vampirism/entity/player/actions/ActionHandler.java:409`

## 精炼、武器油、弹药和装备限制放在哪里？

精炼物品装备后进入技能处理器的精炼槽逻辑，可失效或移除；武器上油、储血与弹药则有独立物品栈组件，注册时指定持久化、网络编码。猎人十字弩提供可用弹药、最低等级和专属阵营接口；玩家使用物品还走通用事件判定。新增一种箭或油应把数据留在物品栈，不把已装填弹药或已涂油误做角色全局状态，并测切换武器、存读和组栈。`src/main/java/de/teamlapen/vampirism/entity/player/skills/SkillHandler.java:177` `src/main/java/de/teamlapen/vampirism/core/ModDataComponents.java:19` `src/main/java/de/teamlapen/vampirism/items/crossbow/VampirismCrossbowItem.java:93` `src/main/java/de/teamlapen/vampirism/entity/player/ModPlayerEventHandler.java:474`

## 血罐、血液换算和生物转化如何接入？

血罐保存流体，液位和纯／不纯提示交给模型数据；物品含血量、实体含血量、流体换算、实体转换均注册为同步数据映射。无正血量条目不视为可换算物品；转换实体不是填血罐，而是从生物附件进入 `makeVampire`。扩展模组的食物或生物宜先试对应数据映射，再做行为适配；测试同一种生物的剩余血量、感染与变种结果。`src/main/java/de/teamlapen/vampirism/blockentity/BloodContainerBlockEntity.java:47` `src/main/java/de/teamlapen/vampirism/world/BloodConversionRegistry.java:36` `src/main/java/de/teamlapen/vampirism/core/ModDataMaps.java:24` `src/main/java/de/teamlapen/vampirism/entity/ExtendedCreature.java:176`

## 武器台、炼金台、炼金锅分别做什么？

武器台按合成格查专用配方，可反馈缺熔岩或技能，普通工作台不能替代。炼金台方块实体维护槽位和计时，匹配配方且有燃料时启动 600 tick 酿造，更换原料会打断原批次；炼金锅另有所有权、菜单和自动化面向的槽位规则。扩展同类制作系统时应该让手动点击、漏斗搬运共享服务端校验，不从 JEI 展示倒推能否生产。`src/main/java/de/teamlapen/vampirism/inventory/WeaponTableMenu.java:160` `src/main/java/de/teamlapen/vampirism/blockentity/AlchemyTableBlockEntity.java:156` `src/main/java/de/teamlapen/vampirism/blockentity/AlchemicalCauldronBlockEntity.java:144`

## 如何争夺村庄，战后谁接管？

在村内以阵营身份与图腾交互。服务端核对当前控制方、是否已经开战、床／工作站／村民等 POI 条件和图腾是否冲突；事件可否决开战。图腾方块实体保存占领方及过程状态，按阶段更新参战实体与首领条；获胜会转换对应居民、发胜利增益并通知玩家。兼容村庄模组先补 POI、检查边界，再考虑自定义战斗单位。`src/main/java/de/teamlapen/vampirism/blockentity/TotemBlockEntity.java:849` `src/main/java/de/teamlapen/vampirism/blockentity/TotemBlockEntity.java:906` `src/main/java/de/teamlapen/vampirism/core/ModVillage.java:33`

## 如何接任务并升为领主？

与任务发布者交互打开板面后，接受、放弃、完成走同一任务动作包；服务端为阵营玩家按任务板 UUID 和任务实例查询进度，交付时核对并扣要求，再发奖励。领主等级奖励只有当前正好是目标的前一级才生效；任务的等级、领主等级、父任务解锁条件分别注册。新增任务易于数据化，但应测刷新、错板提交、重复领奖及换阵营后旧实例的可见性。`src/main/java/de/teamlapen/vampirism/entity/player/TaskManager.java:91` `src/main/java/de/teamlapen/vampirism/core/ModTasks.java:40` `src/main/java/de/teamlapen/vampirism/entity/player/tasks/reward/LordLevelReward.java:41`

## 仆从为何换维度仍归同一领主？

领主通过仆从界面选择工作或升级属性；选择请求发给服务端，不是客户端直接给实体换 AI。仆从控制器按领主 UUID 管理，全服读主世界的 `SavedData`，不是每个维度各保存一份。阵营附件提供可拥有数量，管理器有清理控制器入口；加仆从任务应保留领主校验，测试跨维度与领主资格变化，以及任务被锁定时不误覆盖。`src/main/java/de/teamlapen/vampirism/server/ServerPayloadHandler.java:103` `src/main/java/de/teamlapen/vampirism/world/MinionWorldData.java:36` `src/main/java/de/teamlapen/vampirism/entity/factions/FactionPlayerHandler.java:174`

## 哪里会生成吸血鬼森林和阵营建筑？

探索时可遇吸血鬼森林、猎人营地及分生物群系的前哨，也有墓穴、吸血鬼小屋和祭坛。群系注册、注入主世界、结构类型和结构数据是不同环节；有 TerraBlender 注入时跳过备用的主世界预设改写，配置也能关闭备用注入。服务端启动另加村庄结构。加建筑应分别核查模板、结构集合、群系或生成条件，并用新旧区块做对照，不假定旧地形补生。`src/main/java/de/teamlapen/vampirism/world/biome/OverworldModifications.java:56` `src/main/java/de/teamlapen/vampirism/core/ModStructures.java:62` `src/main/java/de/teamlapen/vampirism/VampirismMod.java:183`

## Mother 树为何不能像普通方块直接拆？

探索到 Mother 结构后，战斗由核心方块实体更新而非普通生物血条；结构完整性、破坏许可、弱点命中、参与者集合和结束回调均有独立入口。不要把任何一个部件的变更直接当作全队击杀；附属可接独立的挑战奖励，测试两人并行处理弱点、离开范围和保存后续战。`src/main/java/de/teamlapen/vampirism/core/ModStructures.java:65` `src/main/java/de/teamlapen/vampirism/blockentity/MotherBlockEntity.java:150` `src/main/java/de/teamlapen/vampirism/blockentity/MotherBlockEntity.java:214` `src/main/java/de/teamlapen/vampirism/blockentity/MotherBlockEntity.java:323`

## 棺材怎么睡、怎样绘制和开盖？

棺材是有头尾、横竖、占用、开合属性的双格方块；第二格不能被替换时不能放置，使用通过床睡眠流程判定。客户端头部 tick 将 `lidPos` 每 tick 加减 0.02，夹到 0～1，完整行程名义约 50 tick；切换时播放盖响。实际渲染取烘焙底座和盖，横放绕负 Y 最大 35°、竖放绕 Z 最大 80°，并做平移。底板几何从 `[0,0,0]` 到 `[16,1,32]`，顶面 UV 为 `[2,4,0,0]`；红款 `coffin_red` 是 128×128，按非透明像素计数主色为木棕 `#4F3218`。另测静止血液图 16×512、主色暗红 `#640619`，32 张 16×16 帧、每帧 2 tick。重绘应先按实际烘焙模型的 UV 对齐，不能用同名 Java 模型替代渲染器调用证据。`src/main/java/de/teamlapen/vampirism/blocks/CoffinBlock.java:121` `src/main/java/de/teamlapen/vampirism/blockentity/CoffinBlockEntity.java:82` `src/main/java/de/teamlapen/vampirism/client/renderer/blockentity/CoffinBESR.java:86` `src/main/resources/assets/vampirism/models/block/coffin_bottom.json:10` `src/main/resources/assets/vampirism/textures/block/blood_still.png.mcmeta:3`

## 多人界面怎样同步，附属从哪里接？

客户端菜单、动作、吸血都发意图，网络注册显式区分出站和入站；阵营、吸血鬼／猎人状态与生物扩展用 NeoForge 附件，世界缓存和玩家状态分开。可选接入已见 JEI 配方类别、GuideBook 指南、TerraBlender 群系注入、PlayerRevive 检测；缺集成时不能依赖其类或界面作为玩法前提。建议用公开 API、Codec 和事件先做版本钉死的最小附属，并测只装本体的专用服务器。清单标注 LGPL-3.0-only，贴图、模型及第三方资产未单独审权。`src/main/java/de/teamlapen/vampirism/network/ModPacketDispatcher.java:20` `src/main/java/de/teamlapen/vampirism/core/ModAttachments.java:23` `src/main/java/de/teamlapen/vampirism/modcompat/jei/VampirismJEIPlugin.java:89` `src/main/java/de/teamlapen/vampirism/modcompat/PlayerReviveHelper.java:23`

## 可以怎样设计原创玩法并验收？

建议做「黎明换防」：猎人提前用补给加固村庄，吸血鬼在日出前从侧路撤离；用图腾开战事件控制准入，用任务奖励发战后补给，另存附属任务状态，不劫持原本的阵营等级或图腾存档。拟测：无阵营／同阵营误触无效、夜转昼只触发一次、两队争抢不重复结算、服务端重启及断线不复制耗材、缺可选模组仍能玩。先查事件是否足够，不能把文档中的想法说成上游已有内容。`src/main/java/de/teamlapen/vampirism/blockentity/TotemBlockEntity.java:895` `src/main/java/de/teamlapen/vampirism/entity/player/TaskManager.java:126`

**未逐项核查：**全量掉落、交易、成就、配方、战斗 AI 目标优先级、每份模型与音效、命令与迁移、全部第三方附属与资产许可；未做多人联机、数据包热重载实测或客户端视觉验证。`src/main/java/de/teamlapen/vampirism/VampirismMod.java:140` 仅证实本分支注册了相关重载器。
