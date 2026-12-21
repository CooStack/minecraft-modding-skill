# Frostiful

## 概览与版本

本文以 Minecraft Java 1.21.1、Frostiful `2.4.0+1.21.1`、提交 `c1f857d9d95a8c1db69f7ffc8aca6a917eddefaa` 为准。发行清单列 Fabric、Quilt，主归档的 Fabric 元数据声明 Java 21、Thermoo ≥4.4，并分出通用、专用服务端、客户端和 Cardinal Components（CCA）入口。索引含 233 个源码文件、两个 Mixin 配置、197 项数据、113 项配方、120 项标签、247 个模型、25 个方块状态、138 张纹理。主要路径按生存与气候、方块、实体、物品、注册与客户端拆分。下文引用均为归档内相对路径及行号。`src/main/resources/fabric.mod.json:40`

## 气候如何降低体温？

寒冷群系按标签选 Thermoo 环境，基础值可随季节变化，例如寒冷气候春秋 −5、夏季 5、冬季 −15，缺季节回退春季。天空光达到资源阈值 13 时另有 +10 K 偏移。服务端玩家回调读取采样温度，超过配置阈值时不扣体温，否则换算为 Thermoo 温度点，湿润时放大负值。生效还受频率、体温比例下限、配置和被动冻结游戏规则限制。扩展新群系时先配环境及排除标签，在阈值两侧分别记录环境采样值和玩家体温变化。`src/main/resources/data/frostiful/thermoo/environment_provider/set_temperature/cold_climate.json:2` `src/main/resources/data/frostiful/thermoo/environment_provider/modifier/sun_light.json:2` `src/main/java/com/github/thedeathlycow/frostiful/survival/ServerPlayerEnvironmentTickListeners.java:26`

## 怎样回暖，为什么会发抖和耗饥饿？

站到足够亮的方块光里，方块光强超过配置最低值的部分按级加温，并促使积雪组件消融。踩热地板标签里的方块也能取暖，鞋带寒冷类附魔时跳过这项加温。主动变化另计着火、细雪、在水下获得潮涌能量、寒颤。玩家寒颤回暖会消耗饥饿，低于或等于配置的食物阈值便停止，受益于寒冷的实体及胸甲槽穿寒霜披风者免于这项加温。两套回调均跳过旁观者和正体温实体。自制火炉可先通过方块光或热地板标签接入。`src/main/java/com/github/thedeathlycow/frostiful/survival/PassiveTemperatureEffects.java:42` `src/main/java/com/github/thedeathlycow/frostiful/survival/ActiveTemperatureEffects.java:20`

## 淋湿、积雪和陷入细雪

淋雨、碰水或站在水炼药锅里会积湿，没入水中或气泡柱按最大湿量加算，方块光和着火提供干燥量。Thermoo 持有湿度，Frostiful 的独立实体组件保存积雪并管理可选的湿润环境抗寒惩罚，忽略冷水的实体免于该修正。露天、降水和高度图都是积雪判定条件。细雪可走性由足部装备标签参与判断。新增潜水服宜分别验证湿度、冷水免疫与细雪通行，三个结果可以各自变化。`src/main/java/com/github/thedeathlycow/frostiful/survival/SoakingEffects.java:23` `src/main/java/com/github/thedeathlycow/frostiful/entity/component/SnowAccumulationComponent.java:42` `src/main/java/com/github/thedeathlycow/frostiful/mixins/block/PowderSnowWalkableMixin.java:38`

## 营火添柴、暖食和冻结药水

手持可燃原木对点燃的营火使用。服务器扣一根原木，给营火附近合格的生物施加暖心，并记统计和触发成就。创造玩家只扣副本，旁观者及已有更强或足够长效果者跳过。暖食以 `warm_foods` 标签接入同一效果，提示随物品显示。粗制药水加冻焰棒制冻结药水，红石延长到 360 秒，萤石粉提供 90 秒的 II 级版本。暖心、冻伤通过注册的属性修正表达。做暖食附属时配标签并测试实际食用效果，不必为每种食物单写回调。`src/main/java/com/github/thedeathlycow/frostiful/block/CampfireUseEventListener.java:43` `src/main/java/com/github/thedeathlycow/frostiful/compat/FoodIntegration.java:26` `src/main/java/com/github/thedeathlycow/frostiful/registry/FPotions.java:19`

## 寒风如何吹动玩家和熄灯？

区块 Tick 尝试生成，受自然维度、每秒上限、温度、群系黑名单、空中配置和随机条件控制。配置提供关闭、移动实体及点状风三档。移动风默认寿命 80–140 tick，点风在服务端一次处理区域内方块和生物，再向附近玩家发包生成视觉。两者都可推动生物，冻结风的降温函数限定玩家。熄灯还要求配置允许、`mobGriefing` 开启和目标未冻结，通过数据注册表先尝试熄火、再冻结火把。扩展灯具时分别验证直立和壁挂朝向，及两种风策略。`src/main/java/com/github/thedeathlycow/frostiful/survival/wind/WindManager.java:38` `src/main/java/com/github/thedeathlycow/frostiful/survival/wind/PointWindSpawnStrategy.java:24` `src/main/java/com/github/thedeathlycow/frostiful/entity/FreezingWindEntity.java:28` `src/main/resources/data/frostiful/frostiful/block_transformer/blow_out_from_wind.json:2`

## 阳光地衣是热源还是陷阱？

冷、凉、暖、热四种方块表示蓄热级别。白天有天光时随机升级，零天光时随机降级。触碰有热量的地衣可伤害目标、给寒冷实体加温并在过暖时归零。已有正体温的目标碰热档会被点燃。放电后变回冷档，创造、旁观、火免疫实体不触发。冷热地衣之间也不能直接以同类多面放置规则互换。扩展时可沿用现有地衣状态阶梯，并验证多面的朝向在放电后保留。`src/main/java/com/github/thedeathlycow/frostiful/block/SunLichenBlock.java:54`

## 冰凌会在哪里长出，怎样安全拆除？

世界生成有冰凌簇，天气生长另走区块入口，要求配置开启、降水、群系够冷且局部方块光低于上限。冰凌由方向、尖端厚度等方块属性决定形状，悬挂冰凌随机尝试生长或变得不稳，延迟后生成下落方块。允许交互且速度大于 0.6 的弹射物能击碎冰凌。落在朝上尖端并实际受到伤害的生物还会降温。制作冰洞机关时可用支撑移除和光照阈值两组用例验证，分别观察地刺与下坠伤害。`src/main/java/com/github/thedeathlycow/frostiful/server/world/IcicleWeatherGenerator.java:23` `src/main/java/com/github/thedeathlycow/frostiful/block/IcicleBlock.java:116` `src/main/java/com/github/thedeathlycow/frostiful/block/IcicleBlock.java:229`

## 脆冰、压实雪、雪砖与冰制建筑材料

踩踏脆冰会在服务器安排 5–10 tick 后裂一次。裂纹推进到上限之后破碎，水上放置而标为冻结的那类会恢复成水。重型实体在配置和 `mobGriefing` 允许时踩压原版雪，保留层数并变成压实雪。压实雪自身最多叠 16 层，随机融化只检查薄层，外形与碰撞高度各自计算。扩展雪砖或冰板时从注册与模型检查取物、支撑和碰撞，滑动资格另查原版冰标签。`src/main/java/com/github/thedeathlycow/frostiful/block/BrittleIce.java:24` `src/main/java/com/github/thedeathlycow/frostiful/mixins/block/SnowPackingMixin.java:28` `src/main/java/com/github/thedeathlycow/frostiful/block/PackedSnowBlock.java:71`

## 刷毛、嬉闹掉毛与毛皮护甲

刷子可用在已长成、带可刷标签、尚未处于刷毛冷却的动物上，前提是原有交互未消费动作。服务端按物种标签从北极熊、狼、豹猫的毛皮战利品表取货，写入并同步上次刷毛时间，合格的中立怪也可能被激怒。嬉闹 AI 有独立的同类目标、计时和掉毛，避免对已刷的目标再次从此途径掉毛。绒毛进入毛衬、毛皮甲与衬毛锁链甲链路。新动物需同时配置可刷和毛皮类型标签，并验证刷毛后重进世界的刷毛状态。`src/main/java/com/github/thedeathlycow/frostiful/entity/component/BrushableComponent.java:51` `src/main/java/com/github/thedeathlycow/frostiful/entity/ai/goal/PlayFightGoal.java:104` `src/main/java/com/github/thedeathlycow/frostiful/registry/FItemGroups.java:32`

## 冰鞋怎样加速和刹车？

锻造台用冰鞋模板、毛皮靴和铁剑制作。足部有冰鞋、站姿或潜行、影响移动的下方方块属于冰标签时，实体启用冰滑。冲刺和潜行分别改变摩擦，移动中潜行会播放刹车音效并在客户端溅冰屑，穿鞋在非冰地面步行会较慢。滑行位以字节打包同步且不写 NBT。附属冰道宜核对所属标签并连测冲刺入冰、放开移动、刹车离冰、换鞋四个边界。`src/main/resources/data/frostiful/recipe/smithing/ice_skates_upgrade.json:2` `src/main/java/com/github/thedeathlycow/frostiful/mixins/entity/ice_skating/LivingEntityMovementMixin.java:102` `src/main/java/com/github/thedeathlycow/frostiful/entity/component/LivingEntityComponents.java:25`

## 冻缚、破冰与弹射物

霜杖右键蓄力超过 10 tick 后放开，服务器发出法术，玩家消耗耐久并获得冷却，耐久只剩 1 时无法蓄力。命中区域尝试冻结，已冻缚、免疫标签、同盟或 Thermoo 判为不可冻结的目标会被拒绝。冻缚计时保存在目标组件并同步，移动挂钩据此限制位移。有效且未格挡的伤害可破冰，特定伤害标签豁免，着火也可破冰。冰川箭命中生物后主动降温，可用箭与冰凌合成。雪球和投掷冰凌有独立弹射物。扩展霜杖法术可沿用实体组件，先测队友、格挡和破冰伤害顺序。`src/main/java/com/github/thedeathlycow/frostiful/item/FrostWandItem.java:110` `src/main/java/com/github/thedeathlycow/frostiful/entity/component/FrostWandRootComponent.java:49` `src/main/java/com/github/thedeathlycow/frostiful/entity/component/FrostWandRootComponent.java:159` `src/main/java/com/github/thedeathlycow/frostiful/entity/GlacialArrowEntity.java:60`

## 寒霜披风何时变强？

用惰性披风、毛衬、冰凌和冰川之心合成，产物带绑定诅咒。胸甲槽可用，Fabric 版在装有 Trinkets 时额外查饰品。即使被动冻结关闭，环境回调也可在仍满足频率及上限时允许披风佩戴者被动降温。披风效果由 Thermoo 数据驱动，体温比例到 −0.75 获抗性，到 −0.99 获急迫，回到零及以上每 20 tick 可承受 4 点融化伤害，并受挖掘疲劳及虚弱。附属披风应同时核对佩戴谓词、属性和客户端覆盖层。`src/main/resources/data/frostiful/recipe/shaped/frostology_cloak.json:8` `src/main/java/com/github/thedeathlycow/frostiful/item/cloak/AbstractFrostologyCloakItem.java:31` `src/main/resources/data/frostiful/thermoo/temperature_effect/player/frostology_cloak.json:8`

## 冻原巡逻、袭击与城堡探索

寒冷群系袭击替换掠夺者和唤魔者，分别生成 Chillager 和 Frostologer。Chillager 还可通过寒区巡逻链出现，使用弹射武器时若无手持弹药便改用冰川箭，非和平难度中被雷击可转为 Frostologer。前哨和城堡都是通过群系标签筛选的地表拼图结构，城堡结构集避开村庄，并列入地图可定位目标标签。额外结构应核对结构集间距、拼图池及地图目标标签，测试群系边缘和多模组标签共存。`src/main/java/com/github/thedeathlycow/frostiful/server/world/ChillagerRaidSpawnerUtil.java:8` `src/main/java/com/github/thedeathlycow/frostiful/entity/ChillagerEntity.java:45` `src/main/resources/data/frostiful/worldgen/structure/chillager_outpost.json:2` `src/main/resources/data/frostiful/worldgen/structure_set/frostologer_castle.json:8`

## Frostologer 如何吸热和破坏热源？

首领目标包括霜杖施法、冰凌攻击、近战、躲铁傀儡。体温比例 ≤−0.9 时可启动吸热引导，每 tick 自身加温，并使周围其他生物主动降温。引导完成后只有开启 `mobGriefing` 才扫描发光方块。服务器从动态注册表读取暴雪转换器，缺条目时跳过，受保护标签返回原态。热地面、岩浆、火把等有分支，无匹配可落到破坏方块，含水方块可能改成冰。新增暖炉时可用保护标签或专属转换分支，再验证关闭方块破坏规则时引导仍会降温。`src/main/java/com/github/thedeathlycow/frostiful/entity/frostologer/FrostologerEntity.java:206` `src/main/java/com/github/thedeathlycow/frostiful/entity/frostologer/FrostologerEntity.java:561` `src/main/java/com/github/thedeathlycow/frostiful/entity/frostologer/FrostologerEntity.java:137` `src/main/resources/data/frostiful/frostiful/block_transformer/frostologer_blizzard_freeze.json:2`

## Biter 怎么咬击，模型如何配合？

Biter 会跟随主人的攻击目标，也会主动寻敌。咬处于冻缚的生物时可施加 15 秒冻伤，等级随机且有配置上限。攻击广播令客户端启动 `AnimationState`，实体攻击计数持续 10 tick，视觉咬合使用独立的 0.225 秒线性关键帧。模型每帧重置骨骼，再叠加双臂反向行走摆动。上下颚由零厚度面围成，轮廓宽 12，下颚首片 UV 偏移为 (54,28)。0.1125 秒时头向前跃，上、下颚分别转 −75° 和 27.5°，随后回位。实测实体 PNG 为 128×128，主色 `#BCD4FF`、`#B0CAF9`。自制变种可保持动作事件语义，并重新制作对应 UV 的纹理。`src/main/java/com/github/thedeathlycow/frostiful/entity/BiterEntity.java:76` `src/main/java/com/github/thedeathlycow/frostiful/entity/BiterEntity.java:135` `src/client/java/com/github/thedeathlycow/frostiful/client/model/BiterEntityModel.java:49` `src/client/java/com/github/thedeathlycow/frostiful/client/anim/BiterAnimations.java:12`

## HUD、模型和粒子怎样传达寒冷？

客户端注册霜杖模型重载、粒子工厂、实体渲染、点风接收器和冻结心条。霜层读取温度比例，低于配置体感阈值后的强度线性增长，披风可按设置禁用这一覆盖层。冻缚、发抖、湿水滴及冰鞋效果各有渲染入口。霜杖物品栏走专用平面模型，手持走 Java 模型。3D 杖柄为 2×28×2 盒体，UV 偏移 (0,0)，交叉冰片共用 (8,8) 并沿 Y 轴转 ±45°。实测 3D PNG 为 64×64，主色 `#0E2B5B`、`#153B78`，平面 PNG 为 16×16。首领基础 PNG 为 64×64，主色 `#31266A`、`#673C9E`。归档未见 `.bbmodel` 或独立动画 JSON。改视觉时用独立贴图，分别验证 GUI、手持、戴披风三种显示。`src/client/java/com/github/thedeathlycow/frostiful/FrostifulClient.java:28` `src/client/java/com/github/thedeathlycow/frostiful/client/gui/FrostOverlayRenderer.java:27` `src/client/java/com/github/thedeathlycow/frostiful/client/render/FrostWandItemRenderer.java:48` `src/client/java/com/github/thedeathlycow/frostiful/client/model/FrostWandItemModel.java:36`

## 服务器数据包、进度、附魔和扩展入口

主入口集中注册方块、物品、实体、游戏规则、粒子、战利品条件、特征、进度条件和 Thermoo 事件，CCA 分别向活物或动物挂滑行标志、冻缚、刷毛和积雪组件。动态方块转换器的数据与类型注册分离。区域温暖、冻缚及饰品佩戴可参与条件，霜杖命中可触发自定义进度。原版流浪者额外冰川箭战利品只注入内置表，覆写表需自行补入。吸热类附魔按 Codec 配置方向、计算量和效率，并检查来源能否冻结。新增内容可用标签、配方、战利品和进度组合，再按用途加入创意栏。调试根系、风和旗帜命令位于开发环境门内。`src/main/java/com/github/thedeathlycow/frostiful/Frostiful.java:41` `src/main/java/com/github/thedeathlycow/frostiful/registry/FComponents.java:38` `src/main/java/com/github/thedeathlycow/frostiful/registry/FrostifulRegistries.java:11` `src/main/java/com/github/thedeathlycow/frostiful/entity/loot/StrayLootTableModifier.java:19` `src/main/java/com/github/thedeathlycow/frostiful/item/enchantment/HeatDrainEnchantmentEffect.java:44`

## 附属兼容和 NeoForge Beta 的区别

共装 Scorchful 时 Frostiful 跳过本模组湿度回调。Fabric 中 Mod Menu 提供 AutoConfig 设置屏，Trinkets 处理披风，Colorful Hearts 有专用入口，Overflowing Bars 参与心条覆盖判定。气候数据通过 Thermoo 的季节类型提供回退，其他季节模组环境的实际效果待组合验证。NeoForge Beta `2.4.0+1.21.1-neoforge` 是独立快照 `bba89c9ef66c2fcdcd1de9948937d24342586547`，客户端源码移到主源码树，组件改为 NeoForge 附件，披风资源改为 Accessories 槽。写跨加载器附属时应分别验证同步与饰品 API。清单没有本项目 26.4 快照。NeoForge 附件引用取自其独立归档。`src/main/resources/fabric.mod.json:50` `src/main/java/com/github/thedeathlycow/frostiful/compat/FrostifulIntegrations.java:9` `src/main/java/com/github/thedeathlycow/frostiful/survival/SoakingEffects.java:14` `src/main/java/com/github/thedeathlycow/frostiful/registry/FrostifulEntityAttachments.java:20`

## 可复验的原创玩法与未读部分

可设计一座冰湖驿站，路线分露天冰道、脆冰近路、地衣热室和营火补给点。分别测试湿身入冰、侧风熄火、霜杖保护队友、关闭 `mobGriefing` 的首领引导、重连后的冻缚倒计时，并交叉比较服务器状态、客户端提示与成就事件。归档内已有方块光、冻缚、冰凌弹射物、细雪和首领破坏热源的 GameTest 可作为用例设计参照。本文基于静态阅读。尚未逐件核对全部资源包、模板 NBT、配方和战利品权重、装备数值、音效、全部纹理的来源与许可，以及 Quilt 和 NeoForge 的客户端、联机和存档互换。`src/testmod/java/com/github/thedeathlycow/frostiful/test/effects/BlockLightTemperatureTests.java:1` `src/testmod/java/com/github/thedeathlycow/frostiful/test/frostologer/FrostologerDestroyHeatSourcesTests.java:1`
