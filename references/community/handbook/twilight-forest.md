# The Twilight Forest / 暮色森林

本文只讲 Minecraft Java 1.21.1、NeoForge：清单发布 4.8.3260，源码 `heads/1.21.1`，提交 `98924520632df2033ba7682b8f0d833bd47283d1`。归档的 `src/main/resources/META-INF/neoforge.mods.toml:20` 要求 NeoForge 21.1.209 起、MC 精确为 1.21.1；同项目没有其他加载器或 26.4 的清单记录，不能将别版攻略、API 或配方视作本版证据。引用为归档内路径及行号。基于静态归档核对，未运行游戏。

索引收录 1,619 个代码文件；以方块（117）、实体模型（62）、物品（61）、实体渲染器（57）、注册包（50）为大宗，另有 AI、结构分片、地物和网络。资源有 3,107 个模型、1,153 个纹理、45 份动画、1,053 个配方、523 个方块状态、393 个标签及 1,716 个其他数据文件。入口在 `src/main/java/twilightforest/TwilightForestMod.java:43`，按 NeoForge 总线注册；动态世界数据另走数据包注册，而非全写死在构造器。

## 怎样开门和回主世界？

在有实底的同种池水中投带激活标签的掉落物，池面至少四格，草土岸上摆自然植物。服务端扫附近归属玩家的物品，核对允许的维度及配置的进度；递归检查闭合、底面与大小上限，成功消耗一个催化物并闪电换门，不合格不扣物。出入门按维度比例换算、夹在世界边界内，并找旧门或造新门；目标维度不存在就不传。扩展自定义催化物先改标签，再测换人捡投与非法岸线。`src/main/java/twilightforest/events/ProgressionEvents.java:221`、`src/main/java/twilightforest/block/TFPortalBlock.java:88`、`src/main/java/twilightforest/block/TFPortalBlock.java:152`、`src/main/java/twilightforest/block/TFPortalBlock.java:283`。

## 地图上的地形与地牢如何生成？

进入维度触发区块生成；维度数据以噪声区块生成器接专用生物群系源，群系源把三维采样及列主群系交给群系地形数据。地标不止首领房，还包括树篱迷宫、大小空心山、任务林地、营地、空心树、浮空遗迹等；结构、结构集、群系标签、模板和生成分片各管不同一环。扩展地标应在同种子新存档核对位置及出生表，不把向旧区块补生视作当然。`src/main/java/twilightforest/init/TFDimensionData.java:109`、`src/main/java/twilightforest/world/components/biomesources/TFBiomeProvider.java:42`、`src/main/java/twilightforest/init/TFStructures.java:14`。

## 被饥饿、黑暗或冻伤时，该去哪？

先闯娜迦庭院、再上巫妖塔；完成巫妖阶段后分走沼泽、黑暗森林与雪林三线。区域限制按生物群系的数据包条目选取执行器、提示图标与目标结构；服务端每 20 tick 检查一次惩罚，约每 100 tick 同步附近结构的锁定显示。直接破坏、放置或交互命中受保护分片还会被拦截，可给粒子和提示怪；创造、旁观与关闭规则不能用来验证生存门槛，假玩家也跳过结构保护。扩展时把生物群系惩罚、结构权限和提示分开测。`src/main/java/twilightforest/events/ProgressionEvents.java:132`、`src/main/java/twilightforest/events/ProgressionEvents.java:188`、`src/generated/resources/data/twilightforest/twilight/restrictions/swamp.json:2`。

## 娜迦庭院：怎样认出冲锋和眩晕？

进庭院交战，留出横向闪避空间，看到眩晕再靠近。实体按生命值缩短多部件身体，服务端动作标志同步到渲染器，后者优先取眩晕贴图，其次冲锋贴图；换皮不代表命中箱也变了。成果由进度条件判断，不以掉落消失或客户端特效当作通关。新增分段首领宜把受击部件、可见部件与多人参战进度各自验证。`src/main/java/twilightforest/entity/boss/Naga.java:187`、`src/main/java/twilightforest/client/renderer/entity/NagaRenderer.java:40`、`src/generated/resources/data/twilightforest/advancement/progress_naga.json:74`。

## 巫妖塔：普通攻击为什么打不穿盾？

第一阶段回击飞来的巫妖弹，弹体按攻击者视线改向，命中产生专用伤害；必须是可破盾的伤害标签且数值大于 2，普通伤害不会扣盾。盾层是同步实体数据，也写入存档；AI 接着进入召唤仆从、最终近战阶段。设计同类遭遇，可将可反击弹体与破盾标签解耦，并测试分身、多人反击、存退重进。`src/main/java/twilightforest/entity/projectile/LichBolt.java:58`、`src/main/java/twilightforest/entity/boss/Lich.java:178`、`src/main/java/twilightforest/entity/boss/Lich.java:229`、`src/main/java/twilightforest/entity/boss/Lich.java:370`。

## 沼泽线：迷宫浓汤和九头蛇如何接上？

巫妖进度解锁迷宫；迷宫结构数据有独立的分组刷怪名单，迷宫阶段用吃掉米诺陶浓汤触发，光带在身上不等于吃过。随后进入火焰沼泽挑战九头蛇；瞄准张开的嘴，开口值超过 0.5 时对应头部伤害走全额，其他部位有护甲折算，直接打本体通常无效。头部各有累计伤害和攻击状态，不宜用单个受击判定代替。扩展时测试吃汤触发与张嘴阈值。`src/generated/resources/data/twilightforest/worldgen/structure/labyrinth.json:2`、`src/generated/resources/data/twilightforest/advancement/progress_labyrinth.json:23`、`src/main/java/twilightforest/entity/boss/Hydra.java:608`。

## 黑森林线：怎样开骑士要塞？

把符合方块标签的战利品放在未激活的基座上；服务器检查进度或创造权限，成功移除附近要塞护盾并触发专用成就与统计。入内要完成幻影骑士战，不能把击倒一个骑士视为全组通关；骑士 AI 切换阵形与冲锋状态，阵形序号独立写入存档。扩展门闩可复用标签和成就条件，避免绑定单一战利品；测试两人一有资格一无资格及观战者。`src/main/java/twilightforest/block/TrophyPedestalBlock.java:89`、`src/main/java/twilightforest/block/TrophyPedestalBlock.java:123`、`src/main/java/twilightforest/entity/boss/KnightPhantom.java:463`、`src/generated/resources/data/twilightforest/advancement/progress_knights.json:5`。

## 黑暗塔顶：恶魂陷阱为何不启动？

在陷阱附近处理至少三只小恶魂，再给陷阱红石信号。未激活的方块实体扫描濒死小恶魂，去重记数；粒子、烟和声调预告充能，方块只在已充能时响应信号。激活清掉本轮计数，再由服务器吸引附近恶魂；暮色恶魂发狂期普通伤害只剩十分之一。做同类机关可开放不同充能来源，但保留休眠和激活分态；测异地击杀、提前通电与反复上升沿。`src/main/java/twilightforest/block/GhastTrapBlock.java:60`、`src/main/java/twilightforest/block/entity/GhastTrapBlockEntity.java:42`、`src/main/java/twilightforest/block/entity/GhastTrapBlockEntity.java:92`、`src/main/java/twilightforest/entity/boss/UrGhast.java:161`。

## 雪地线：雪怪和冰雪女王何时露出破绽？

雪怪首领起初会挡投射物，要先触发狂暴条件；狂暴目标按所配的 180 tick 计数，通常每 10 tick 有随机落块、每 20 tick 有针对目标的落块及冰弹，结束进入疲劳态。完成雪怪进度后去冰川极光宫殿。女王依次召唤、下砸、射线：召唤额度耗尽且仆从全清才下砸；足够成功下砸才切射线，在射线阶段承受足量伤害才回召唤。扩展这类战斗别让无法抵达的仆从把阶段卡死。`src/main/java/twilightforest/entity/boss/AlphaYeti.java:59`、`src/main/java/twilightforest/entity/boss/AlphaYeti.java:165`、`src/main/java/twilightforest/entity/ai/goal/YetiRampageGoal.java:63`、`src/main/java/twilightforest/entity/boss/SnowQueen.java:263`。

## 三线汇合后怎样到终焉城堡？

九头蛇、暮色恶魂、雪皇后进度是三个单独必选组；齐全才解锁高地。高地寻巨人与洞窟，巨人镐对巨型方块有专门加速，对巨型黑曜石另有倍率；玩家采掘附件保存巨型转换状态。得到灰烬烧灯推进荆棘地及终焉高原；不要把终焉城堡里有刷怪器当作已可通关，最终首领刷怪器在此提交直接返回失败。扩展终局时单测三线缺一、取得灯但未推进、以及刷怪器实际生成。`src/generated/resources/data/twilightforest/advancement/progress_merge.json:86`、`src/main/java/twilightforest/item/GiantPickItem.java:43`、`src/generated/resources/data/twilightforest/advancement/progress_troll.json:8`、`src/main/java/twilightforest/block/entity/spawner/FinalBossSpawnerBlockEntity.java:20`。

## 探索用魔法地图，找矿用哪张？

使用空地图后再拿在手上探索。魔法地图对齐大地标网格，对群系取样并画结构标识；迷宫地图按制图高度和维度保存，矿石版再走矿色分支，换维度不能用原图更新当地内容。两者分开的保存数据和网络包，客户端显示不是地图的权威存储。扩展先加群系、结构图标或矿物颜色映射，测试交界制图、跨维度、复制与双客户端同步。`src/main/java/twilightforest/item/MagicMapItem.java:79`、`src/main/java/twilightforest/item/MazeMapItem.java:77`、`src/main/java/twilightforest/item/MazeMapItem.java:172`、`src/main/java/twilightforest/events/RegistrationEvents.java:240`。

## 任务羊缺什么颜色，重复喂会扣物吗？

在任务林地对任务羊提交未收集颜色的羊毛，也有觅食目标；服务端按任务上下文的物品谓词接收，成功才消耗一个并播放颜色反馈。颜色用位掩码、奖励用布尔值存实体；凑齐十六色取上下文战利品表，只奖一次。已收颜色不会通过接收判定。扩展任务可换谓词和奖励表；不要让重叠谓词把颜色归属变得难以预测，测掉地拾食与手喂同时发生、重载不重奖。`src/main/java/twilightforest/entity/passive/QuestRam.java:118`、`src/main/java/twilightforest/entity/passive/QuestRam.java:147`、`src/main/java/twilightforest/entity/passive/QuestRam.java:180`。

## 拆解台能还原任意合成吗？

把成品放入拆解输入，菜单针对候选配方重建拆解矩阵，也可在重组区换料。配置可按配方 ID 或命名空间过滤并反转名单，问题材料另行判定；拆解与重组分别计费，取件时仍检查等级，不能信客户端预览。给有副产物、耐久、组件或多配方的物品写专门拆解配方前，先测无限材料循环、满背包和快捷搬运。`src/main/java/twilightforest/inventory/UncraftingMenu.java:126`、`src/main/java/twilightforest/inventory/UncraftingMenu.java:275`、`src/main/java/twilightforest/inventory/UncraftingMenu.java:472`。

## 晾干架和工具转换，哪里加规则？

右键空晾干架只放一个物品，取出时背包放不下就掉地；方块实体缓存查询单输入配方，只在命中时推进并按配方时长换输出，物品与状态由方块实体保存。碎岩号角映射方块，变形粉与不祥之火映射实体类型，属于 NeoForge 数据映射，与普通工作台配方不同。扩展时分清目的位置和转换对象，测试配方重载、替换架上物品及不匹配输入。`src/main/java/twilightforest/block/DryingRackBlock.java:90`、`src/main/java/twilightforest/block/entity/DryingRackBlockEntity.java:48`、`src/main/java/twilightforest/init/TFDataMaps.java:16`。

## 旅行装备、二段跳和保命符由谁结算？

给旅行装备装配词条并穿戴，移动、受击、落地等事件检查生效词条；二段跳由客户端发请求，服务端重新验证并处理滥用。生命护符在死亡事件尝试消耗并取消死亡，保管护符把拟保留物写入玩家持久数据，不等于全局保留物品。扩展词条宜将物品组件、动态词条定义和玩家临时附件分清；测试连发、脱下装备、死亡与重生，避免重复发还。`src/main/java/twilightforest/events/TravellersGearEvents.java:175`、`src/main/java/twilightforest/network/PerformDoubleJumpPacket.java:27`、`src/main/java/twilightforest/events/CharmEvents.java:63`、`src/main/java/twilightforest/events/CharmEvents.java:162`。

## 美术怎么对齐贴图、网格和动画？

娜迦默认头贴图为 64×32，非透明像素常见苔绿 `#377018` 与深绿 `#1B3A0C`；默认头是 16³ 盒，盒式 UV 左上 `(0,0)`。Jappa 资源包分支采用 128×64 画布、32³ 盒，另有 `(84,0)` 的薄片；换包时要换对应 UV，不能只把贴图放大。娜迦动画主要依靠实体状态选择皮肤，不是模型关键帧；门户屏障另有 16×512 洋红条带（高频色 `#AD085A`），元数据每帧 2 tick 并插值，即 32 帧循环。测试资源重载前后的皮肤与几何配对。`src/main/java/twilightforest/client/model/entity/NagaModel.java:34`、`src/main/java/twilightforest/client/renderer/entity/NagaRenderer.java:40`、`src/main/resources/assets/twilightforest/textures/block/portal_barrier.png.mcmeta:2`。

## 魔法画为什么会随视角变化？

把魔法画放在可挂表面；物品组件指定变体，实体必须通过存活检查。动态注册表的变体定义控制层、视差、透明度与全亮选项，客户端按小面片计算各层 UV 并从图集采样。挂不上不等于缺图；两端需有一致的变体，资源包则要提供匹配的图集素材。可原创一幅以玩家移动揭示线索的画，测试斜视、转向及弱光下的普通层与全亮层。`src/main/java/twilightforest/item/MagicPaintingItem.java:32`、`src/main/java/twilightforest/events/RegistrationEvents.java:207`、`src/main/java/twilightforest/client/renderer/entity/MagicPaintingRenderer.java:83`。

## 附属兼容和服端扩展从哪里接？

JEI、EMI、REI 提供配方浏览入口，Jade 可看晾干架与任务羊，TOP 有任务羊信息；Curios 加载时才接饰品保管、能力和渲染，Cosmetic Armor Reworked 只在检测到时挂接保留逻辑。动态限制、画、词条等走数据包注册；地图和锁区为发客户端的包，动作请求有独立的发服务端入口。兼容入口不是必装依赖，展示也不应替服务器判定。原创测试：给双人联机加一条可重载的支线门槛，用画/提示指出下一步，验证无配方查看器也能玩、重连已开锁仍正确、权限不同只放行应放行者。`src/main/java/twilightforest/TwilightForestMod.java:94`、`src/main/java/twilightforest/compat/jade/JadeCompat.java:1`、`src/main/java/twilightforest/events/RegistrationEvents.java:202`、`src/main/java/twilightforest/events/RegistrationEvents.java:235`。

## 未逐项核验的范围

世界生成只读入口和代表结构；未遍读结构分片、NBT 模板、旧版别名迁移细则、各生物刷怪与变种、所有战利品和配方表、客户端粒子/声音/着色器细节、各兼容插件的版本组合及 ASM 运行路径。没有 26.4 或其他加载器的本项目归档证据，也未实际开服验证；上文测试均为建议。注册别名与结构分片入口可从 `src/main/java/twilightforest/TwilightForestMod.java:87` 补读。
