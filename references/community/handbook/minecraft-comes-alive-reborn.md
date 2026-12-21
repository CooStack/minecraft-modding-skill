# Minecraft Comes Alive Reborn（虚拟人生重生）

本手册以 Minecraft Java 1.21.1、发行 `7.8.2+1.21.1` 的 Fabric／NeoForge 共用源码为准，提交 `9df834dcf8320213cd060ef014531d7b1492bcf6`；缓存 ZIP 的 SHA-256 与清单一致。`gradle.properties:2` 的静态字段是 `7.8.0-beta.1`，但 `build.gradle:32` 以 HEAD 的 Git 标签定版，取不到标签才回退到静态字段。清单无该项目 26.4 快照或 1.21.1 Forge 条目。缓存索引含 847 个代码、1323 张纹理、280 个模型、419 个配方和 3 条动画类资源；大包包括世界数据（94）、客户端 GUI（61）、Brain 任务（58）。本文仅做静态核查，行号均相对归档根目录。

## 双加载器在哪接入游戏？

进入世界后，Fabric 在初始化时直接注册物品、方块、实体、属性、记忆、感知器等，并在维度 tick 驱动村庄；NeoForge 在注册和维度 tick 事件中接同一批共用实现。客户端另行绑定渲染、粒子和资源重载。扩展时把内容定义放共用层、保留各端适配；安装时按各端发行清单核对必装项，开发环境的运行依赖另查构建配置。`fabric/src/main/java/net/conczin/mca/fabric/MCAFabric.java:81`、`neoforge/src/main/java/net/conczin/mca/neoforge/CommonNeoForge.java:73`、`neoforge/src/main/java/net/conczin/mca/neoforge/ClientNeoForge.java:34`。

## 为什么有些原版村民不会被替换？

原版村民进入服务器世界后加入实体转换队列，由服务端在维度 tick 推进替换。已有 MCA 实体排除，维度、生成原因、实体类型、模组白名单和村民标签可阻止替换；治疗中的僵尸村民及配置保留比例另有判断。整合自定义村民宜先覆盖既有存档载入、自然生成和治疗三个入口，仅转换通过筛选的子类。`common/src/main/java/net/conczin/mca/server/SpawnQueue.java:61`、`common/src/main/java/net/conczin/mca/server/SpawnQueue.java:103`。

## 怎样谈话、送礼、交易和看背包？

空手与成年村民交互，界面选闲聊、送礼、交易或背包；实体的 `interactAt` 走交互处理器，普通 `mobInteract` 另有商人交易路径。睡觉、恐慌、正在交易或交互物品黑名单会影响普通交互；按钮请求在服务端检查目标存活且距玩家不超过 25 格。送礼以物品或标签匹配赠礼规则，评分依赖接受者，重复礼物有饱和记录（NBT）；每个村民的 Brain 按玩家分别记录好感。可加数据包礼物，并验证同类礼物重复时的反馈。`common/src/main/java/net/conczin/mca/entity/VillagerEntityMCA.java:570`、`common/src/main/java/net/conczin/mca/network/c2s/InteractionVillagerMessage.java:27`、`common/src/main/java/net/conczin/mca/entity/interaction/VillagerCommandHandler.java:154`、`common/src/main/java/net/conczin/mca/entity/interaction/gifts/GiftType.java:113`。

## 戒指、离婚和家谱分别改什么？

对村民使用戒指走关系验证：儿童、亲属、已有伴侣或他人订婚、好感不足、吸引条件不符均可拒绝；婚戒成功同时写玩家与村民关系，红娘戒另有两名村民分支。离婚确认核对双向伴侣和离婚文书；领养更换家谱父母。手持家谱使用可查看，家谱 UUID 图保存在主世界 SavedData，坏档不被空记录覆盖。建议用同一对象组合测试订婚、结婚、领养和离婚后的双向一致性。`common/src/main/java/net/conczin/mca/item/RelationshipItem.java:17`、`common/src/main/java/net/conczin/mca/item/WeddingRingItem.java:21`、`common/src/main/java/net/conczin/mca/entity/interaction/VillagerCommandHandler.java:166`、`common/src/main/java/net/conczin/mca/server/world/data/FamilyTree.java:38`。

## 怎样从生育走到孩子入住摇篮？

村民菜单的生育有好感、不育、冷却和背包空间门槛；村民自行繁衍还有人口阈值。婴儿物品用数据组件保存父母、年龄和子实体 NBT；右键未命名的婴儿先命名，年龄够且服务端放置成功才消耗。摇篮既能装物品，也能让已生成幼儿作为乘客，满背包拒绝取回物品。扩展遗传或育儿时应分开测试物品、乘客和家谱，并覆盖安全放置失败。`common/src/main/java/net/conczin/mca/entity/interaction/VillagerCommandHandler.java:172`、`common/src/main/java/net/conczin/mca/entity/ai/Pregnancy.java:71`、`common/src/main/java/net/conczin/mca/item/BabyItem.java:197`、`common/src/main/java/net/conczin/mca/entity/CribEntity.java:131`。

## 蓝图怎样认出房间、楼层和用途？

右键蓝图开村庄界面；上报建筑后，服务端 `VillageManager` 把坐标交给 `RoomWorkflow` 分析，所选楼层扫描有尺寸和半径上限，楼梯连通、层间切分、室内 POI 分别解析。在界面标出建筑后，到维度管理器保存的村庄和建筑状态中核对扫描结果。扩展建筑类型优先数据包 `building_types`，用同一平面的一楼、二楼和敞门变体检查识别结果。`common/src/main/java/net/conczin/mca/item/BlueprintItem.java:19`、`common/src/main/java/net/conczin/mca/server/world/data/VillageManager.java:402`、`common/src/main/java/net/conczin/mca/server/world/data/SelectedFloorScanner.java:51`。

## 指定住处、跟随与回家为什么会失败？

从村民交互选择设家、回家、原地待命或跟随。`Residency` 尝试分配床位并反馈临时居民、床位不符或无家；Brain 为待命、跟随、休息、逃跑装载不同任务。导航先走普通搜索，部分持久意图可走扩展搜索，搜索失败后逐次延长重试间隔。加家具或门时宜核查 POI 再测寻路，可用满床、跨层楼梯和封门对照。`common/src/main/java/net/conczin/mca/entity/ai/Residency.java:370`、`common/src/main/java/net/conczin/mca/entity/ai/Residency.java:535`、`common/src/main/java/net/conczin/mca/entity/ai/brain/VillagerTasksMCA.java:132`、`common/src/main/java/net/conczin/mca/entity/ai/navigation/MCAGroundPathNavigation.java:406`。

## 怎样分派钓鱼、伐木、收割和狩猎？

菜单的差事命令进 `VillagerCommandHandler`，由 Brain 分配给村民；钓鱼在手上和背包都没竿时直接提示。执行器可借用背包中的工具原件，实际物品由村民库存或主导手持有。扩展差事宜沿 `Chore` 与 Brain 活动挂接，并测试切换战斗或重新分派时工具、原手持物品和掉落产物不重不丢。`common/src/main/java/net/conczin/mca/entity/interaction/VillagerCommandHandler.java:80`、`common/src/main/java/net/conczin/mca/entity/ai/brain/VillagerBrain.java:297`、`common/src/main/java/net/conczin/mca/entity/ai/brain/tasks/chore/AbstractChoreTask.java:127`。

## 仓库税收、旅店访客和职业从何而来？

修成可识别的仓库、旅店后，村庄按周期运行经济和人口组件。税季必须有仓库；税率与人口影响产出，税物先入有界村庄缓冲再尝试入容器。旅店出生点须可运行实体 tick，访客受流浪商人、邪教徒、冒险者开关及停留期限制；后两者有共用职业交易表。扩展税物时先试无效价格和满仓，再试移走容器后补缴。`common/src/main/java/net/conczin/mca/server/world/data/Village.java:728`、`common/src/main/java/net/conczin/mca/server/world/data/villageComponents/VillageTaxesManager.java:83`、`common/src/main/java/net/conczin/mca/server/world/data/villageComponents/VillageInnManager.java:54`、`common/src/main/java/net/conczin/mca/registry/TradeOffersMCA.java:22`。

## 村庄怎样养成卫兵与弓手？

村中心已加载且更新冷却满足时，周期检查人口与配置的防卫比例；卫兵缺额可把现有非卫兵转为近战卫兵或弓手。装备有按等级及主导手的选择，Brain 切换防卫、恐慌与日常活动。核对职业时查村民的转换结果。扩展守卫装备建议验证玩家自配与系统发放的归属，再测试栏杆后的射线及友军遮挡。`common/src/main/java/net/conczin/mca/server/world/data/villageComponents/VillageGuardsManager.java:45`、`common/src/main/java/net/conczin/mca/entity/ai/brain/VillagerTasksMCA.java:138`。

## 怎样处理墓碑、悼念与复活？

墓碑右键可进入编辑，墓碑方块实体负责遗体、铭文和复活状态；空墓不满足复活条件。镰刀或生命法杖作用于有遗体的墓；两者共走启动逻辑，生命法杖传入治疗标志且成功才扣耐久。村庄定期选安全墓位做悼念，选址失败时分开检查墓碑是否存在和墓位是否安全。扩展墓碑变种须核查墓碑标签、BlockEntity 与掉落数据，并测试原地复活中重复点击。`common/src/main/java/net/conczin/mca/block/TombstoneBlock.java:383`、`common/src/main/java/net/conczin/mca/item/ScytheItem.java:41`、`common/src/main/java/net/conczin/mca/item/StaffOfLifeItem.java:19`、`common/src/main/java/net/conczin/mca/server/world/data/Village.java:759`。

## 死神仪式有哪些可观察阶段？

夜间以绿宝石块为中心，水平三格的方向上准备至少三座黑曜石火柱，柱高看配置；邻区未加载或禁用死神则不启动。成功将中央和柱火改为地狱火，维度村庄存档保存进行中的位置和倒计时；仪式中每 20 tick 出现闪电，归零尝试生成死神，取消则恢复幸存柱火。建议验证中途停服重开与拆柱取消的效果。`common/src/main/java/net/conczin/mca/server/ReaperSpawner.java:106`、`common/src/main/java/net/conczin/mca/server/ReaperSpawner.java:179`、`common/src/main/java/net/conczin/mca/server/ReaperSpawner.java:289`。

## 家人哨、追踪器和民籍册有何区别？

手持哨打开家人清单；服务端必须核实仍持哨、UUID 属于可召家庭、目标当前维度已加载且活着，才唤醒、解除骑乘并挪到玩家旁。追踪器只显示独立的 UUID → `GlobalPos` 记录，不触发召唤或实时加载。民籍册则按维度／村庄读日志，读者版本变更会使旧分页失效。建议加跨维家庭场景验证三者不串数据。`common/src/main/java/net/conczin/mca/network/c2s/CallToPlayerMessage.java:27`、`common/src/main/java/net/conczin/mca/server/world/data/VillagerTrackerManager.java:31`、`common/src/main/java/net/conczin/mca/server/world/data/CivilRegistryManager.java:56`。

## 入世选址如何避免异步传送错人？

入世界面可选配置提供的目的地，服务端 `DestinyMessage` 校验允许传送，按玩家登记挂起请求，再异步寻找最近结构。回调消费请求，检查玩家仍在源维度、设置仍允许且找到了可用落点，才执行传送；若中途断线、换维或无安全位置，需核对服务端的传送结果。扩展选址列表建议同时测试古旧结构 ID 和无安全落点。`common/src/main/java/net/conczin/mca/network/c2s/DestinyMessage.java:83`、`common/src/main/java/net/conczin/mca/network/c2s/DestinyMessage.java:168`。

## 改发型和换衣服为何不能直接提交实体 NBT？

梳子和针线提供局部外观编辑，完整编辑器及自定义皮肤走另一权限范围。服务端按发送者、工具、目标、距离和编辑类型批准白名单 patch，再合并到现有数据；发型和衣物分别有限定字段。客户端读皮肤、衣装、分层头发，在线图库有磁盘缓存、空皮肤和失败重试。可用命名空间资源包扩装，别依赖在线服务始终可用。`common/src/main/java/net/conczin/mca/network/c2s/VillagerEditorSyncRequest.java:241`、`common/src/main/java/net/conczin/mca/client/gui/immersive_library/SkinCache.java:45`、`example/skins/data/your_namespace/skins/clothing/neutral.json:2`。

## 纹理和 UV 怎样与体型、动作对齐？

按非透明像素频次抽样：`assets/mca` 下男性基础皮肤 `skins/skin/male/0.png` 为 64×64、浅肉色 `#E8D2B9`；弓手职业纹理 64×64、深绿 `#386338`；`textures/item/baby_boy.png` 为 16×64、深蓝紫 `#322F6C`，四帧每帧 20 tick。弓手 `.mcmeta` 是帽层标记，非动画。叠层复制玩家模型姿态：胸部盒 6×3×3，UV 起点 (18,21)，罩层 Y 加 16；摇篮 19×2×25 底板的 UV 从 (0,0) 起，围栏是零厚度面，模型 `setupAnim` 为空。村民幼体、惊慌和僵尸手臂按渲染时间更新，死神按攻击状态套姿势。换装建议对照正常/瘦臂、骑乘/未骑乘和盔甲叠层。`common/src/main/resources/assets/mca/textures/item/baby_boy.png.mcmeta:3`、`common/src/main/java/net/conczin/mca/client/model/MCAModelGeometry.java:74`、`common/src/main/java/net/conczin/mca/client/model/CribEntityModel.java:26`、`common/src/main/java/net/conczin/mca/client/model/VillagerPlayerModel.java:106`、`common/src/main/java/net/conczin/mca/client/model/GrimReaperEntityModel.java:96`。

## 数据包对白和外部聊天、语音怎么区分？

普通菜单对白走重载的 JSON，格式不当会记录警告并跳过。配置外部聊天后，服务端按村民选择并缓存聊天策略，独立于菜单对白异步生成回复。客户端独立处理语音，可用语音包或配置的 TTS 后端，太幼小的村民不说话。扩展先做离线对白，并用断网与缺语言的情况验证无外部结果也不阻塞交互；第三方发送数据需另行审查。`common/src/main/java/net/conczin/mca/resources/Dialogues.java:52`、`common/src/main/java/net/conczin/mca/entity/ai/chatAI/ChatAI.java:51`、`common/src/main/java/net/conczin/mca/client/tts/SpeechManager.java:182`。

## 存档迁移、可选兼容和回归如何核对？

迁移实体 MCA NBT 时读取 `MCADataVersion`，本归档为 5，遇到未来版本保留；家谱和玩家资料另存于 SavedData，客户端仅缓存显示数据。可选 Mixin 有 Open Together 双栅栏门、JourneyMap 客户端渲染目标检测；兼容性需按目标版本验证。原创组合用例：楼上新增卧室并设家，拿哨叫回戴盔甲的家人，在改建中跨维重登，分别核对床位、家谱、位置追踪与外观是否串档；另做附属模组缺席对照。`common/src/main/java/net/conczin/mca/datafix/McaDataFixers.java:47`、`common/src/main/java/net/conczin/mca/server/world/data/PlayerSaveData.java:107`、`common/src/main/java/net/conczin/mca/mixin/OptionalModMixinPlugin.java:17`。

**未逐项核读或验证：** 全部配方、进度、礼物／对白表、语言和皮肤变种，所有导航节点与职业分支、补充兼容清单、外部图库及语音接口、已发布 JAR 对照与实机 GameTest；没有运行上游代码或客户端。
