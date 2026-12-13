# 1.21.1 社区手册独立复核

## 功能发现（按影响）

1. **版本归因会改变结论。** 手册中的同一路径可能同时存在于主版、移植版或 26.4。下表的“共用”不得直接算作 1.21.1 引用；即使路径只在主版命中，也只说明可定位，不证明该段叙述成立。研究卡有独立 SHA，不能反过来替正文消歧。建议给每条证据绑定项目、提交、路径和行段。
2. **有可验证的专题，但未涵盖所有自定义机制。** 以下三项为定向静态抽查，不是 44 项正确率。路径均为表内对应提交的 ZIP 去根目录后路径，Java 路径从 `src/main/java/` 起；手册行号从 `references/community/handbook/` 起。

|项目|抽查陈述与结论|正文未解释的独立机制及补查入口|
|---|---|---|
|Mekanism|`mekanism.md:23` 的筛选优先、自动弹出兜底与 `mekanism/common/tile/TileEntityLogisticalSorter.java:127–145` 一致，条件是此前没送出且 autoEject 开启。|纸箱搬运不是普通拆方块：`mekanism/common/item/block/ItemBlockCardboardBox.java:68–114` 涉及方块实体限制、访问检查和抑制掉落替换；拆箱另见 `mekanism/common/block/BlockCardboardBox.java:41–75`。应说明失败时原方块与内容如何处理。|
|AE2|`ae2.md:11` 的工具先取本地再从网补、配方充能有概率，与 `appeng/blockentity/misc/ChargerBlockEntity.java:56–57,162–190` 一致。阈值 1599，随机值大于 0.8 才进入转换，并非达到阈值立即成功。|熵操纵器的世界交互：`appeng/items/tools/powered/EntropyManipulatorItem.java:154–198,221–275,298–304` 区分耗能、原地熔炼和方块／流体结果，不能从充能器或水中转化推导。|
|Create|`create.md:21` 的带上加工及 `studies.json` 中 create 卡的失速放行、模拟后再实际处理，与 `com/simibubi/create/content/kinetics/press/BeltPressingCallbacks.java:22–50` 一致；正在运行时入带先 HOLD，中点才实际尝试。|剪贴板跨机器复制设置：`com/simibubi/create/content/equipment/clipboard/ClipboardValueSettingsHandler.java:120–151,241–257` 区分行为和方块实体的可复制接口、左右键；同目录 `ClipboardBlockEntity.java:40–63,99–117` 另管编辑状态和地址提示。|

## 技能合规与检索边界

`scripts/mc_ideas.py:10–17,20–25,41–44` 的 1.21.1 检索读取研究卡，匹配卡文本时排除 sources；另一版本读对照页。此入口不是手册全文检索，也不能证明每个子系统已审查。建议分开标记索引存在、正文解释、源码复核和运行验证。未引用不等于未读；未解释不等于上游功能缺失，也不单独认定违规。没有执行上游代码或启动客户端，未修改运行技能。

## 全量文件计数

以 `references/community/manifest.json` 的 1.21.1 主项目与 `studies.json` 的 id、sha 同时匹配。逐提交取 `research/community-cache/<sha>.sqlite` 的 files.path 与同名 ZIP 去顶层后的实际文件交集，限制 manifest.scope。代码为 code，资源为 animation、data、model、recipe、state、tag、texture；不含 other、构建、许可和 mixin 配置。每类依次列分母、手册独有路径、手册共用路径、卡片路径。手册仅匹配反引号内冒号前完整路径，与同项目其他清单提交的 SQLite 路径比对；卡片只取 sources。均按文件去重，卡片与手册可能重叠，不相加。未识别简写、纯类名和目录，不检查全体行号或语义；独有与共用之和仅是路径匹配上界，不是阅读率。索引页与跨项目专题页不计。

|项目与主 SHA 前缀|代码总|独有|共用|卡|资源总|独有|共用|卡|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|create ac0c444d|2016|53|0|5|9512|2|0|3|
|ae2 ef54477d|1493|48|0|2|2634|3|0|4|
|mekanism a00109e4|2455|51|0|3|8032|3|0|2|
|techreborn 2a5cd957|523|2|41|6|2449|1|2|5|
|anvilcraft fec2f200|2709|3|33|5|8276|0|3|5|
|polyfactory 75db0d9d|420|4|38|4|543|0|1|4|
|enderio 4c482da6|1235|44|0|2|6008|3|0|6|
|modern-industrialization 8f085cc9|817|24|0|6|6658|4|0|4|
|integrated-dynamics 5d40bfa5|961|0|34|4|1326|1|5|6|
|pneumaticcraft-repressurized 74ae220c|1534|41|0|4|2346|0|0|2|
|immersive-aircraft 7690eb78|199|46|0|3|140|5|0|2|
|energized-power 513ab170|766|0|43|4|3075|0|7|4|
|additional-enchanted-miner 5bd754d7|309|0|48|5|368|0|2|1|
|spectrum 290af943|1770|6|38|3|15144|0|3|4|
|malum 1b42436a|1210|40|0|4|7868|3|0|3|
|occultism ed24ee03|761|37|0|2|4411|2|0|4|
|vampirism 8ebbdd62|1094|48|0|3|3162|2|0|3|
|bending 37b36592|673|46|0|5|1|0|0|1|
|frostiful c1f857d9|233|11|34|4|840|0|9|1|
|theurgy f41c0659|511|36|0|5|2771|3|0|3|
|toil-and-trouble 03b3e7ed|41|0|16|2|111|0|7|5|
|twilight-forest 98924520|1619|36|0|6|7990|8|0|1|
|aether 0febf5a1|826|0|46|4|3382|0|9|5|
|cobblemon b79dbcca|3030|38|0|2|23702|2|0|4|
|roguelikedungeons 0b4c53ce|332|0|36|9|19|0|1|2|
|eternal-starlight e5e69ccb|1193|41|0|5|9456|2|0|3|
|enderscape 759383d4|422|15|28|4|2965|0|3|7|
|deeperdarker 0b46b30a|171|1|29|5|2020|1|1|6|
|mutant-monsters 15e00d5b|131|44|0|4|145|0|0|1|
|moogs-voyager-structures ddbbcd88|0|0|0|0|893|0|40|9|
|better-archeology 11c6e42d|107|46|0|6|678|9|0|3|
|yungs-better-dungeons 6333a5fc|79|19|0|2|311|13|0|3|
|carpet e8ea8494|414|1|44|6|3|0|0|1|
|immersiveportals c655bc80|492|53|0|7|20|3|0|4|
|farmers-delight dd8b9b0b|246|2|56|5|1860|1|4|9|
|epic-fight 48910370|939|38|0|7|1069|3|0|4|
|flowing-fluids 303ca997|112|0|40|3|42|0|0|0|
|neo-origins 4363c0b8|1004|1|35|2|1418|0|7|4|
|minecraft-comes-alive-reborn 9df834dc|847|47|0|4|2421|2|0|5|
|exposure 6b757575|470|35|0|4|432|5|0|9|
|combat-roll 42f01cd6|68|27|0|9|13|5|0|2|
|enhancedvisuals 82b2cd72|85|1|25|9|111|0|0|1|
|playerrevive 94c79013|25|0|12|6|2|0|2|1|
|embers-and-icicles f95ec7c6|97|0|47|3|993|0|4|11|
|合计|34439|985|723|193|145620|86|110|167|
