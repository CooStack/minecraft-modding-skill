# Roguelike Dungeons（随机地牢）

本文以 Greymerk 原版 Minecraft **1.21.1 / Fabric** 为准：清单记录发行 `2.1.0-1.21.1-fabric`，源码 `heads/1.21.1`、提交 `0b4c53ce3a4dbd37004c6261f297cde14d093c65`；构建基线为 Yarn `1.21.1+build.1`、Fabric API `0.102.0+1.21.1`（`gradle.properties:7`）。先统计 SQLite 的文件、声明和证据表，再对照 ZIP 源码；索引含 332 个代码文件（含 15 个测试、2 个客户端样板）、17 个战利品表、2 个 PNG。主体分为地牢布局、世界编辑、楼层设置及主题、事件与存档、怪物和战利品。它不是同名重铸版；以下是静态观察，不是客户端实测。标注路径均以归档根为基准。

## 到哪里找入口，怎样开关自然生成？

探索新地形时，可在村庄周边找带塔楼的入口，不是每个村都保证有一座。Fabric 入口注册规则、服务器事件、命令与配置；自然生成实际由 `ChunkGenerator.generateFeatures` 的 HEAD Mixin 调用。默认启用的游戏规则 `roguelikeDungeonsGenerate` 控制这一入口，配置 `frequency` 限幅至 0～1，只影响符合选址条件的区块，不是全地图地牢密度。排查时先核对世界规则和区块是否新生成，再查概率。见 `src/main/java/com/greymerk/roguelike/mixin/ChunkFeatureMixin.java:30`、`src/main/java/com/greymerk/roguelike/gamerules/RoguelikeRules.java:10`。

## 村庄、试炼密室与地表如何影响选址？

候选区块在半开 20×20 区块窗内按遍历顺序取首个村庄候选；与它的区块曼哈顿距离必须恰为 6，还要通过以村庄坐标播种的方向投影。这里查的是结构集 `shouldGenerate`，不是确认已有村庄方块。随后要求主世界型维度、合适地面，并扫描附近试炼密室候选（距离参数 300，碰撞检查参数 50）；未通过就退出。整合包改写结构集时，优先对照候选坐标与真实结构，不宜只数已生成村庄。见 `src/main/java/com/greymerk/roguelike/dungeon/DungeonPlacement.java:17`、`src/main/java/com/greymerk/roguelike/dungeon/Dungeon.java:69`、`src/main/java/com/greymerk/roguelike/editor/WorldInfo.java:102`。

## 如何手动生成、调参和重载？

权限等级 2 的操作者可用 `/roguelike dungeon here`；命令取执行实体坐标并强制生成，绕过自然选址，不能把它当作防覆盖的安全方式，且代码在异常捕获前就访问实体。建议只在可丢弃地图复现。`/roguelike config reload` 重读 `config/roguelike-dungeons.json`，不会重排已落地的房间。配置还管 `debug`、`mob_drops`、`below_sea_level`、`rooms_per_level` 和 `roguelike_loot`；缺字段沿用当前值，异常打日志，重载不是清空全局状态。见 `src/main/java/com/greymerk/roguelike/commands/RoguelikeCommand.java:16`、`src/main/java/com/greymerk/roguelike/commands/RoguelikeCommandDungeon.java:28`、`src/main/java/com/greymerk/roguelike/commands/RoguelikeCommandConfig.java:18`、`src/main/java/com/greymerk/roguelike/config/ConfigSettings.java:60`。

## 从塔楼到深层，楼层高度怎么定？

初次生成先找地表，入口高度按地表向下对齐到十格后再减十；橡木入口与塔楼立即落方块，塔内螺旋楼梯接到入口，其余房间先仅布局。楼层每降十格建一层；末层按世界底部对齐后加二十，`below_sea_level` 默认开启，海平面阈值以上以楼梯向下过渡。高原与低地并不必然有相同楼层数；新维度移植时应测极端高度及空楼层边界。见 `src/main/java/com/greymerk/roguelike/dungeon/Dungeon.java:90`、`src/main/java/com/greymerk/roguelike/dungeon/tower/RogueTower.java:119`、`src/main/java/com/greymerk/roguelike/dungeon/layout/LayoutManager.java:70`、`src/main/java/com/greymerk/roguelike/editor/WorldInfo.java:118`。

## 为什么每层房间种类和数量不同？

默认深度序列从橡木、云杉、深色橡木进入石材、风化石、苔石和深板岩瓦；`Accordion` 按可用层数伸缩，越界取首尾。每层设置负责主题、难度、房间池；例如橡木层先列厨房和音乐室，卧室列在尾部。池里还有加权随机项、概率附加项与楼梯，布局将配置目标限制为 1～1000；单次名单已达目标会提前返回，候选也可能摆不下，所以配置数既不是保证数也不是硬上限。扩展先测小房间数是否仍有下行通路。见 `src/main/java/com/greymerk/roguelike/settings/dungeon/DungeonSettingsDefault.java:20`、`src/main/java/com/greymerk/roguelike/dungeon/room/RoomProvider.java:51`、`src/main/java/com/greymerk/roguelike/settings/level/LevelSettingsOak.java:18`。

## 岔路、走廊与跨层房间如何拼接？

楼层用六格步长的单元记录占用、候选位置与墙边。布局先尝试用走廊连接不同分支，再从候选位置试朝向并检查占用；找不到候选可提前停止，放不下的房间略过。跨层房按偏移把单元分配到各层，应额外测试下层重叠：`roomFits` 只对本层占用做检查。房间实例各管几何和内容，例如酿造室用螺旋梯连起主厅及低六格的地下室。新房型建议先声明单元、墙边、朝向和包围盒，再测四向旋转。见 `src/main/java/com/greymerk/roguelike/dungeon/layout/LayoutManager.java:121`、`src/main/java/com/greymerk/roguelike/dungeon/layout/LayoutManager.java:197`、`src/main/java/com/greymerk/roguelike/dungeon/cell/CellManager.java:86`、`src/main/java/com/greymerk/roguelike/dungeon/room/BrewingRoom.java:38`。

## 门洞、壁龛和墙饰是怎样挑选的？

玩家看到的通路不是由房间贴图决定。布局完成后，单元根据相邻单元和墙边判定门、壁龛或墙；房间落地时逐个执行，门生成拱门，其他由楼层权重选片段。深板岩瓦层可出现陶罐墙、刷怪墙、箱墙和墓穴壁龛；缺壁龛池则回退墙片段，空墙池则用空墙。改装时优先增补片段权重，避免把可通行门边与装饰位混用。见 `src/main/java/com/greymerk/roguelike/dungeon/layout/LayoutManager.java:103`、`src/main/java/com/greymerk/roguelike/dungeon/room/AbstractRoom.java:135`、`src/main/java/com/greymerk/roguelike/settings/level/LevelSettingsTiledDeepslate.java:32`。

## 为什么靠近后房间才出现，重启会丢吗？

加载区块会置检查标记；世界刻开始时扫描未完成房间，房间中心周围 3×3 区块均已加载且为 `FULL` 才入选。排序从低 Y 到高 Y，依次施工、过滤、标记完成；每维度 `PersistentState` 保存待施工地牢，记录房间名、设置名、坐标、朝向、出口和完成标记，全完工后从队列移除，不是永久地牢名录。跨维度共用静态检查标记，解码又直接取结果；扩展应测试切维、重启和旧存档损坏，而非承诺无损恢复。见 `src/main/java/com/greymerk/roguelike/events/WorldTickGenerateRooms.java:13`、`src/main/java/com/greymerk/roguelike/editor/WorldEditor.java:96`、`src/main/java/com/greymerk/roguelike/state/RoguelikeState.java:64`、`src/main/java/com/greymerk/roguelike/dungeon/room/Room.java:56`。

## 拆建算法怎样保护方块，又为什么会留下缺口？

房间、塔楼和片段用 `BoundingBox`、空心盒、实心盒、线等按坐标遍历，再经方块工厂生成楼梯朝向、墙材或混色花纹。`WorldEditor` 的随机数由世界种子与坐标导出，写入同时叠加忽略方块实体的规则；谓词不满足就跳过，不会回滚整个房间。做新形状建议测空腔、轮转、地形交界及已有容器，不要假设保护普通建筑方块。见 `src/main/java/com/greymerk/roguelike/editor/shapes/RectHollow.java:38`、`src/main/java/com/greymerk/roguelike/editor/WorldEditor.java:56`。

## 陷阱、幽匿及破败效果何时生成？

房间施工后，楼层按自己的过滤器清单处理包围盒；类型涵盖藤蔓、包覆、线框、蛛网、泥、陶罐、幽匿、爆炸机关与锁链，并非每层全开。爆炸过滤器抽中位置后，还要求空气、承托整面、下方埋点被围住且无方块实体；合格也只有一半写入 TNT，不能把每块压力板都当作实弹。幽匿过滤器有随机入口和有限递归，可放入允许召唤的尖啸体。原创改动应测过滤后门道是否仍通、关键容器是否保留。见 `src/main/java/com/greymerk/roguelike/filter/Filter.java:6`、`src/main/java/com/greymerk/roguelike/filter/ExplosiveTrapFilter.java:16`、`src/main/java/com/greymerk/roguelike/filter/SculkFilter.java:20`。

## 刷怪笼如何决定敌人和装备？

靠近刷怪笼后的出怪由原版机制驱动；房间和片段生成时把 `SpawnData`、`SpawnPotentials` 写入刷怪笼 NBT，方块实体缺失或不是刷怪笼则返回。带挖掘疲劳标记的僵尸或骷髅加载时移除效果，以其等级映射五档难度，再走对应装备配置；不是任何地牢怪、也不是任何自然出现的怪都走该链。`mob_drops` 调整模组装入槽位的掉落概率（8.5% 或 0），不等于关闭全部怪物掉落。加新怪前测状态效果误判、重载二次装备和难度端点。见 `src/main/java/com/greymerk/roguelike/editor/blocks/spawners/Spawnable.java:27`、`src/main/java/com/greymerk/roguelike/events/EntityLoadEvent.java:25`、`src/main/java/com/greymerk/roguelike/monster/MetaEntity.java:28`。

## 箱子为什么有不同奖池？数据包能改哪一层？

箱种和难度随房间或片段传入，放置失败或找不到可掉落容器实体就不装奖。`Treasure` 把类型映射到 `roguelike:chests/...`；护甲、武器、食物、工具、方块、矿石、补给各有两档，`HARD` 起取 2；新手、酿造、音乐各一张表。容器绑定按坐标播种的表；打开搜刮时看到的奖励还可能受代码填充影响。整合包可先替换同名数据包表，不必修改房间；调试要对照有无额外填充。见 `src/main/java/com/greymerk/roguelike/treasure/Treasure.java:47`、`src/main/java/com/greymerk/roguelike/treasure/chest/TreasureChest.java:56`、`src/main/resources/data/roguelike/loot_table/chests/starter.json:1`。

## 程序化装备、药水和额外补给从哪来？

`roguelike_loot` 开启时，放箱后还执行 Java 奖励规则，按箱型和难度选择提供器，再尝试写入乱序空槽；满槽不会强塞。新手箱规则各尝试两份武器、食物、工具和补给，普通箱按用途混入不同物品。提供器含装备、书、药水和护甲纹饰，名字、说明和稀有度可写进物品组件；改 JSON 不会自动改这部分。扩展时用开关对照首次开箱、满槽及存档重读，不预设两套奖池简单相加。见 `src/main/java/com/greymerk/roguelike/treasure/loot/rules/RoguelikeLootRules.java:16`、`src/main/java/com/greymerk/roguelike/treasure/Inventory.java:26`、`src/main/java/com/greymerk/roguelike/treasure/loot/Loot.java:61`。

## 材质、几何、UV 和动画来自哪里？

玩家看到的体积来自世界中的原版方块：塔楼用盒体墙、柱和楼梯塑形，不是一个带 UV 的塔模型；楼层主题重配地面、墙、柱、楼梯等。归档中两个 PNG 均实测 128×128：元数据指向 `icon.png`，非透明像素高频色有浅蓝 `#83AEFF`、淡蓝 `#BCD5FF`、灰蓝 `#A9B1C1`；`assets/modid/icon.png` 仅黑白。未见自定义模型、UV、纹理动画元数据、渲染注册或动画控制器；原版方块和生物的视觉时序不由本模组定义，施工按前述服务器刻顺序。视觉扩展可先换主题，避免把图标误当方块贴图。见 `src/main/resources/fabric.mod.json:16`、`src/main/java/com/greymerk/roguelike/dungeon/tower/RogueTower.java:32`、`src/main/java/com/greymerk/roguelike/theme/themes/ThemeOak.java:21`。

## 整合包兼容与 26.4 有什么边界？

清单和两份归档都只证实 Fabric；没有 Forge、NeoForge 或专用附属兼容入口的证据。1.21.1 的客户端入口为空，`another-mod` 仅为元数据占位；优先通过数据包、配置、规则及结构集兼容测试扩展。归档根 `LICENSE:1` 是 GPLv3，发行清单为 `GPL-3.0-only`，但 `src/main/resources/fabric.mod.json:15` 写 CC0，两处不一致，不能据此认定贴图可复用。

**隔离的 26.4 线索**：`heads/master` 提交 `5a972ad2d2be1ac80e9b87b4fb987512b4e11bc4`，清单发行 `fabric-2.1.4+mc26.4`，源码 `gradle.properties:15` 却为 `2.1.3`，不是同一制品的证明。在该归档中，`src/main/resources/roguelike.mixins.json:5` 的混入列表为空，改由 `src/main/java/com/greymerk/roguelike/events/ChunkDungeonGenerate.java:19` 登记候选、再在世界刻处理布局；状态迁到 `SavedData`（`src/main/java/com/greymerk/roguelike/state/RoguelikeState.java:24`），还新增铜主题、落叶过滤等。不要沿用 1.21.1 的注入目标或假设存档格式互通。

## 如何验证一个原创房间玩法？

建议尝试“水库双路”：用普通长廊作安全路线，以临水侧道连到可选奖励；以相同种子记录入口到楼梯的连通图、单元占用和四向门边，断言可选路线受阻仍能下楼。可用 `debug` 导出的布局 JSON 比对，再准备跨区块重启、邻近试炼密室、箱子开关、满槽和过滤器覆盖用例。静态检查可从既有 `CellManagerTest` 与 `FloorTest` 扩展；生成表现须在隔离存档另行验证。见 `src/main/java/com/greymerk/roguelike/dungeon/layout/LayoutManager.java:96`、`src/main/java/com/greymerk/roguelike/dungeon/room/Room.java:31`、`src/test/com/greymerk/roguelike/dungeon/cell/CellManagerTest.java:1`。

**未逐项审阅**：各房型装饰坐标、全部片段和怪物档案、每种消耗品与附魔／纹饰的权重、历史发行制品及第三方附属；未运行上游代码，未验证客户端显示、种子间分布及多维度实机行为。
