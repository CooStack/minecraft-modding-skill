# Moog’s Voyager Structures

**概览。** 主线是 Minecraft Java **1.21.1**、MVS **5.2.1**，默认开发分支 `1.21-datapack` 的标签 `5.2.1-1.21`，固定提交 `ddbbcd88e0c0f855c782c67da5db173e00984822`。按现有 Fabric、NeoForge 资源壳说明安装，另交代 Quilt、Forge 冲突与 26.4；所有结论来自归档静态检查，未运行游戏。SQLite 索引共 939 文件、0 符号、272 条证据；无 Java/Kotlin 包或注册入口（Gradle 的 `com.finndog` 是构建组）。直接核对 ZIP：`mvs` 有 130 个结构定义、116 个分布集合、172 个拼图池、16 个处理器列表、28 个世界生成标签、39 张战利品表、368 份版本化 NBT、7 个基础进度和 15 份进度覆盖；定义与模板变体不能相加当作独立可探访建筑。分支和发布范围见 `.github/moogs-publish.yml:36`、`gradle.properties:7`。

## 怎样安装，为什么客户端不一定要装？

用于服务端装载，单人世界则装到承载存档的本地实例。Fabric 描述文件没有入口类，要求资源加载模块和 `moogs_structures >=4.1.0`；NeoForge 有 `javafml` 壳，声明同一必需依赖；Quilt 有独立描述，资源模块可由 Fabric 同名能力替代。仓库还有 Forge `lowcodefml` 描述，清单的发行条目也列 Forge，但 README 直说 1.20.4 以后弃用 Forge，不能据通用 JAR 或描述文件承诺 1.21.1 Forge 可运行；Quilt 也只证实归档描述存在。缺库时不能指望注册 JSON 自定义类型。整合包先核对加载器对应的发行文件和库版本，再打开新世界。`src/main/resources/fabric.mod.json:25`、`src/main/resources/META-INF/neoforge.mods.toml:9`、`src/main/resources/quilt.mod.json:38`、`src/main/resources/META-INF/mods.toml:2`、`README.md:9`。

## 为什么在出生地附近找不到建筑？

探索新生成区块；有权限可用 `/locate structure mvs:barn` 调试。全部集合用库的 `advanced_random_spread`，各自的盐值、间距、分离值和离世界坐标原点距离先筛候选，再由结构及地形条件判定，不等同于玩家出生点半径或固定刷新频率。谷仓的 `spacing=31`、`separation=26`、最小原点距离 150；大教堂分别为 105、98、1000。不要指望已生成地形补刷；自制包应先调集合、保留可用的间距约束，跨同一种子多个区域比较。`src/main/resources/data/mvs/worldgen/structure_set/barn.json:8`、`src/main/resources/data/mvs/worldgen/structure_set/cathedral.json:8`。

## 哪些建筑可以共用分布，哪些群系会挡住它们？

普通井、小铜井、树种井等 14 个条目在 `other_wells` 内都权重 1；红粉橙蓝市集摊位另共用一个集合。这是同一个候选分布内的权重，不是各变体都必出现；候选还要过各自群系检查。`#mvs:is_overworld` 将原版标签和非必需的 `#c:is_overworld` 合并，海洋同理，不能推断任意群系模组自动适配。扩展时把新增变体加入原集合，再按群系标签正反各测一次，避免为每种配色复制整套分布。`src/main/resources/data/mvs/worldgen/structure_set/other_wells.json:2`、`src/main/resources/data/mvs/worldgen/structure_set/stalls.json:2`、`src/main/resources/data/mvs/tags/worldgen/biome/is_overworld.json:2`。

## 房屋、农庄和路边小景是怎样落地的？

在主世界可遇谷仓、车、营地、废墟、灯柱、树、石块和小路等；例如谷仓从 `WORLD_SURFACE_WG` 投影起点，检查液体与局部高差，液体占地上限配置为 0.25，半径参数 1、高差 3；通过后用 `beard_thin` 及刚性谷仓模板。小路池则有忽略模板空气的内联处理规则；`follow_floor` 列表将跟随地板与忽略空气分开表达。增加装饰优先选与地形匹配的投影和适配范围，别靠调密度掩盖水岸或坡面筛选。`src/main/resources/data/mvs/worldgen/structure/barn.json:3`、`src/main/resources/data/mvs/worldgen/template_pool/nature/paths.json:13`、`src/main/resources/data/mvs/worldgen/processor_list/follow_floor.json:2`。

## 怎样让一个结构有不同的拼图部件？

新区域触发的顺序可从集合追到结构定义、起始池、元素，再到 NBT；后续池由模板内拼图口的 `name`、`target`、`pool` 接续，不是只在 JSON 里列出部件就会使用。谷仓版本元素在 1.21.1 指向 `mvs:1_21_0/houses/barn`，投影为 `rigid`，池的后备为 `minecraft:empty`。池权重只作用于候选；接头不匹配、撞占地或深度不足，都不能保证拼出预设结果。自制模板先验证方向和接头配对，再改权重及后备池。`src/main/resources/data/mvs/worldgen/template_pool/houses/barn/start_pool.json:3`、`src/main/resources/data/mvs/worldgen/template_pool/houses/barn/start_pool.json:8`。

## 蜂群、村民和牲畜怎样一起生成？

在桦林找蜂房，或者在谷仓和塔里找村民。抽样解码 1.21.1 用的 NBT：蜂房有三个 `mvs:mobs/bee` 拼图接收口，蜜蜂模板自身含一只 `minecraft:bee`；谷仓有 `mvs:mobs/villager` 接收口。农场动物池把牛、猪、羊列作同权选择。这是生成时把原版实体随模板放下，不是每次靠近补生；后续活动由原版处理，接口或占地错误可让拼接缺失。附属模板可把不同实体池挂到独立接头，分别查数量和生成后存活。`src/main/resources/data/mvs/worldgen/structure/bee_dome.json:3`、`src/main/resources/data/mvs/worldgen/template_pool/mobs/bee.json:8`、`src/main/resources/data/mvs/worldgen/template_pool/mobs/farm_animal.json:4`。

## 铁轨为什么有弯道、坡道和水上木桩？

找到铁路起点后可沿线探索；铁路结构深度参数 4、离中心上限 64，并给终点池边界豁免。轨道池直段有 8/16 格与灯具变体，直段用 `terrain_matching`，转弯刚性放置，后备接 `track_end`。直道处理器配置坡轨调整、地表重力偏移 −1 和最长 48 格向下木柱；柱子和轨道形状不是玩家接近后再刷出来。自制道岔先分池，并在陡坡、浅水和深水核对是否断线、是否能封端。`src/main/resources/data/mvs/worldgen/structure/railway.json:4`、`src/main/resources/data/mvs/worldgen/template_pool/other/railway/track.json:3`、`src/main/resources/data/mvs/worldgen/processor_list/railway_track.json:4`。

## 大教堂的长廊与地下区域怎么扩展？

远离原点搜寻或跟随教堂地图，进入后探索房间。入口 `cathedral/temp` 在 1.21.1 用旧版基座 NBT；解码基座可见通往 `cathedral/start/base_2` 的拼图口。走廊池有不同权重的刚性段并接教堂处理器，后备空池；结构配置 `size=17`、离中心上限 35，根级地形整形为上挖下埋，部分走廊禁用自己的增强整形。处理器还移除标记牌、把蓝羊毛换成泥土；怪物覆盖用完整包围盒。加新房间先用相同接头核对碰撞、封口和地面穿帮，不能用 `size` 推算固定房间数。`src/main/resources/data/mvs/worldgen/structure/cathedral.json:4`、`src/main/resources/data/mvs/worldgen/template_pool/cathedral/temp.json:8`、`src/main/resources/data/mvs/worldgen/template_pool/cathedral/start_corridors.json:4`、`src/main/resources/data/mvs/worldgen/processor_list/cathedral.json:4`。

## 抢掠者塔、矿坑和海塔的敌人有什么区别？

海塔适合潜水探索：起点投影到海床，允许液体，海洋群系并有 Y=0–41 约束，结构件包围盒的怪物覆盖列出守卫者（组 2–6）。另一路是池挂 `mvs:ocean_tower` 处理器改写模板刷怪笼，溺尸/守卫者权重 6/8，并设玩家距离 16、延迟 200–800 tick 等字段。营地矿坑下层用骷髅刷怪笼处理表，抢掠者也有自己的处理表和原版实体池。比较难度时分开测自然刷怪、模板实体和刷怪笼；单改 `spawn_overrides` 不会改笼。`src/main/resources/data/mvs/worldgen/structure/ocean_tower.json:5`、`src/main/resources/data/mvs/worldgen/template_pool/ocean_tower_start_pool.json:13`、`src/main/resources/data/mvs/worldgen/processor_list/ocean_tower.json:4`、`src/main/resources/data/mvs/worldgen/template_pool/other_decoration/mine_with_campsite/side_pool.json:13`、`src/main/resources/data/mvs/worldgen/processor_list/spawners/pillager.json:4`。

## 空岛、晶体和下界地标怎样找？

小浮岛和大型浮岛都在主世界投影地表并设 `start_height.absolute=60`，这是配置输入，不能当作固定世界 Y。小岛池把模板标记连到 `blue_to_water`；大型浮岛用房屋模板，1.21.1 的 NBT 含卧室、厨房、书房和晶洞缓存四类箱表，并有村民接头。晶体入口是 `mvs:crystal/temp` 且排液；下界恶魔用独立的下界拼图类型、`HIGHEST_LAND` 搜地和下界标签，不能只按名字把所有 warped 建筑归到下界。原创空岛可先按有无房间分池，再比较高山、海面上方及低地是否可见、可达。`src/main/resources/data/mvs/worldgen/structure/large_floating_island.json:3`、`src/main/resources/data/mvs/worldgen/template_pool/nature/floating_islands.json:13`、`src/main/resources/data/mvs/worldgen/template_pool/houses/large_floating_island/start_pool.json:8`、`src/main/resources/data/mvs/worldgen/structure/crystal.json:3`、`src/main/resources/data/mvs/worldgen/structure/nether_devil.json:2`。

## 开箱如何触发奖励，挖地又为何有矿？

开带 `LootTable` 的原版容器才结算箱表。1.21.1 谷仓模板同时引用住宅普通、非普通、稀有、书箱和通用表，换表只影响绑定该 ID 的容器；海塔宝藏首池抽 1–2 次，鹦鹉螺壳条目权重 6，旧式数目函数给 2–5 个。另一条独立机制是放置时改方块：鸭子起始池挂 `stone_to_diamond`，符合条件的模板石头有 0.25 转成钻石矿；海塔处理器可把钻石块变海晶石。做新奖励前分清箱表抽取数、条目权重、条件和方块替换，别把概率当作每座建筑的保底。`src/main/resources/data/mvs/worldgen/template_pool/houses/barn/start_pool.json:11`、`src/main/resources/data/mvs/loot_table/ocean_tower/treasure.json:2`、`src/main/resources/data/mvs/worldgen/processor_list/stone_to_diamond.json:7`、`src/main/resources/data/mvs/worldgen/processor_list/ocean_tower.json:23`。

## 如何沿制图塔地图去找更罕见的结构？

先翻住宅书箱找制图塔地图；塔的地图箱必有空白地图，还可能导向大教堂、晶体、丛林塔、红塔或浮岛。旧版战利品函数用 `minecraft:exploration_map` 从地图目的标签查结构，例如 `mvs:on_cathedral_maps` 指向 `mvs:cathedral`，并设 `skip_existing_chunks: false`。箱子出空白地图不等于目标定位成功；概率没抽中、标签失效或附近无可搜索目标都要区分。拓展路线可用新箱表和目的标签做双向线索，不要把未生成的目标当作任务必达。`src/main/resources/data/mvs/loot_table/houses_books.json:99`、`src/main/resources/data/mvs/loot_table/cartographer_tower.json:164`、`src/main/resources/data/mvs/loot_table/cartographer_tower.json:453`、`src/main/resources/data/mvs/tags/worldgen/structure/on_cathedral_maps.json:3`。

## 到达地标为何会弹进度？

根进度为发现任意收录结构；鸭子、教堂、海塔、浮岛、制图塔另有节点。1.21.1 应看旧覆盖：鸭子的 `minecraft:location` 查玩家是否在对应结构范围，而非目视建筑、击杀或开箱。制图塔后接地标挑战，教堂、晶体、丛林塔、红塔、海塔、大蘑菇、下界恶魔是七个独立必需条件，奖励 100 经验。另有旧背景路径覆盖，标题与描述提供英文回退；自制巡游进度应核对结构 ID 和对应版本谓词，不要以仅看到建筑判定。`src/main/resources/ov_old/data/mvs/advancement/duck.json:20`、`src/main/resources/data/mvs/advancement/landmarks.json:134`、`src/main/resources/ov_bg_old/data/mvs/advancement/root.json:14`。

## 方块几何、纹理和动画来自哪里？

没有本模组专用方块/实体模型、UV、渲染器、骨骼动画或 `.png.mcmeta` 帧序列。唯一 PNG 为入口图标 `src/main/resources/assets/mvs/icon.png`，实测 256×256，非透明像素最常见颜色是深蓝 `#0F2B52`、蓝 `#3E72B3`、白 `#FFFFFF`。按 1.21.1 池指向的 NBT 实测：鸭为 9×7×8 的方块组合，含 34 个白色混凝土、11 根蜡烛和 2 个黄色混凝土；谷仓 15×10×18，主材是云杉台阶、橡木板、活板门。这里几何是方块网格，UV 与实体动作继承原版；刷怪延迟不是动画时序。做同风格附属，先设计原创方块剪影和角色行走空间，再决定是否另做需要 UV 的资源。`src/main/resources/fabric.mod.json:23`、`src/main/resources/data/mvs/worldgen/template_pool/other_decoration/duck/start_pool.json:8`、`src/main/resources/data/mvs/worldgen/template_pool/houses/barn/start_pool.json:11`。

## 配置包、结构库与其他内容包如何共存？

覆盖分布优先改 `structure_set`；修改模板、群系、箱表要分别覆盖实际被引用的同 ID 数据，并排查数据包优先顺序。源码 `buildDatapack` 只收 `pack.mcmeta`、`data/**`，转图标为 `pack.png`，规则未收源树的 `ov_*` 和语言文件；打包 ZIP 不是完整通用 JAR，也不会提供库的自定义类型。`replace_vanilla.json` 只登记展示名与 slug，不含具体替换映射，不能据此承诺替换原版结构；Mod Menu 父项同样只是归类。清单写 MIT，但归档 `COPYING.md` 把非 NBT 部分列为 LGPL-3.0，结构 NBT 明列保留所有权利；原创附属应用自己制作的模板，不提取再发布上游结构。`build.gradle:76`、`src/main/resources/data/mvs/moogs_structures/replace_vanilla.json:2`、`src/main/resources/fabric.mod.json:29`、`COPYING.md:5`、`COPYING.md:20`。

## 26.4 用哪一套模板与进度？

26.4 清单与 1.21.1 是同提交、同发行引用，不是独立移植代码；更新日志声明 5.2.1 支持 26.4，发布配置窗口也到 26.4。但仓库校验清单只列到 26.3，抽查谷仓范围只显式写到 26.3，另有默认的 `location`；超范围实际选哪个模板由结构库解释，不能把 1.21.1 结果直接搬过去。`pack.mcmeta` 有三套按格式应用的进度覆盖；战利品还并列旧 `exploration_map` 和新版 `filtered` 内部修改格式，不能随意删掉其一。移植时分档核对库、有效模板、箱表与进度资源。`CHANGELOG.md:5`、`.github/moogs-publish.yml:36`、`validator.json:3`、`src/main/resources/pack.mcmeta:9`、`src/main/resources/data/mvs/worldgen/template_pool/houses/barn/start_pool.json:9`、`src/main/resources/data/mvs/loot_table/cartographer_tower.json:190`。

## 怎样验证原创附属而不把偶然成功当成兼容？

建议做「矿坑线索 → 海边站台 → 空岛救援」原创路线：地图标签、铁轨后备池、岛上分房箱表各用新 ID；抽样同一种子的新区块，先对照存在与否，再改变群系、轨道坡度、末端堵塞与玩家到笼的距离，分别记录定位、连通、生成实体和第一次开箱结果。变更前后静态查池的 NBT/处理器与箱表/标签是否都解析；上游维护脚本有模板索引和批量改写能力，查阅即可，不在工作存档或上游目录运行。以上是测试设计，不是已通过报告。`scripts/structure_index.py:37`、`scripts/update_template_pools.py:53`、`scripts/fix_versioned_blocks.py:119`。

**未读与未验证。** 未逐一解码 368 个 NBT、穷举全部拼图路径和箱表概率，未展开 Moog’s Structure Lib 的注册/解码、跨模组资源包覆盖及发布流水线，也未核实实际发行包与任何加载器的运行表现；没有做区块生成、客户端画面和 26.4 运行验证。
