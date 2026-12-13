# 工业自动化：1.21.1 与 26.4 对照

提交及发行信息取自 `../manifest.json`，路径相对各提交的源码根目录。行号与资源哈希取自本地 ZIP，哈希仅列 SHA-256 前 12 位。分支快照不等同于发行包；以下只作静态研究，不推定运行兼容或资源授权。

## techreborn

Fabric｜1.21.1 `2a5cd9573e0e9f81c93b49e3683e90a68804eb6f`；26.4 `6c8932be879323b08aebef45b39c689c968f825d`。

回收机如何判断有料？`src/main/java/techreborn/recipe/RecyclerRecipeCrafter.java` 旧版 48–71 行每次更新先清零计时，找到首个非空槽即通过输入检查。新版 49–82 行先复核在用配方，失效才重置；首个非空栈还须通过 `canRecycle`，并非逐槽过滤。两版 `src/main/resources/assets/techreborn/textures/block/machines/tier1_machines/recycler_front_on.png.mcmeta` 同为 `13dc5c1a9543`。

原创思路：让退料口显示被拒原因，采用独立灯号，避免玩家把拒料误判为断电。代码标注 MIT；动画及贴图另核来源。

## anvilcraft

NeoForge｜1.21.1 `fec2f2000b826b5d53a68440addee3460994ba79`；26.4 `32111936ddebf5cf24136c21834f408444af019f`（发布分支，清单列 beta）。

**加载范围冲突。** 旧版 `gradle/libs.versions.toml:2` 指定 1.21.1，但 `gradle.properties:20` 的 `[1.21,1.21.1)` 排除上界。`gradle/scripts/resources.gradle:13–15,29–32` 将范围传给 `src/main/resources/META-INF/neoforge.mods.toml:65–71` 的必需依赖。新版 `gradle.properties:20` 为 `[26.4,26.5)`。需解包核对 1.6.0 正式包的最终范围及发布构建参数，并确认新版 beta 对应提交，再比较天体锻造砧配方与底座模型。代码 LGPL-3.0-only；非代码资产默认保留权利。

## polyfactory

Fabric｜1.21.1 `75db0d9d7636cf4e3aac977877e417ef91026bd6`（也列 Quilt，本次不取）；26.4 `c67c52b1bc634505aa025210df813bbf5f6511db`。

`src/main/java/eu/pb4/polyfactory/models/ConveyorModels.java` 旧版 103–107 行向 Polymer 申请模型，将编号写入物品栈的 `CUSTOM_MODEL_DATA`；新版 72–84 行按路径取得 `LazyItemStack`。两版均保留第 0 格，其余按数组长度减序号倒排。普通带模型有改动，但 `src/main/resources/assets/polyfactory/models/block/sticky_conveyor.json` 两版哈希同为 `a86eddec2288`。

原创思路：为堵转单设静止斜纹，让玩家不看速度表也能分清堵塞与停机。代码标注 LGPL-3.0-only；模型和第三方素材另核许可。

## integrated-dynamics

NeoForge｜1.21.1 `5d40bfa5a14f2e69caa9554503609a733c506bab`；标称 26.4 `25ac1806c336008374aa1d99140969f2e322e078`（冲突，停用）。

**缺少可信的 26.4 源码。** 旧版 `gradle.properties:7` 为 1.21.1；`master-26.4` 快照同一行却为 26.3。不能据分支名或 beta 名称推断变量卡行为、模型变化或共用关系。应由 `26.4-1.33.4-2480` 的发布构建记录反查提交，核对构建覆盖参数与包内 Minecraft 依赖范围，再对照 `src/main/java/org/cyclops/integrateddynamics/item/ItemVariable.java:34–59`（旧版）及 `src/main/resources/assets/integrateddynamics/models/item/variable.json`。仓库说明代码与图像采用 MIT；具体素材仍需单独核对来源和署名。
